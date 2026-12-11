#!/usr/bin/env python3
"""Optional: 310 Fragen aus dem öffentlichen GitHub-Datensatz als JSON speichern."""
import argparse
import json
import re
import sys
from pathlib import Path
from urllib.request import Request, urlopen

URL = 'https://raw.githubusercontent.com/YehorAltshuler/bamf-lid-dataset/main/data/published/questions.json'
HERE = Path(__file__).resolve().parent


def select(raw):
    if raw.get('schemaVersion') != 1 or not isinstance(raw.get('questions'), list):
        raise ValueError('Unbekanntes Datensatzformat (Schema 1 erwartet).')
    rows = [q for q in raw['questions'] if q.get('scope') == 'general' or q.get('stateCode') == 'NI']
    expected = {f'general-{n:03}': ('general', None, n) for n in range(1, 301)}
    expected.update({f'NI-{n:02}': ('state', 'NI', n) for n in range(1, 11)})
    seen = set()
    for q in rows:
        ident = q.get('id')
        if ident not in expected or ident in seen or (q.get('scope'), q.get('stateCode'), q.get('officialNumber')) != expected[ident]:
            raise ValueError(f'Ungültige oder doppelte Frage: {ident}')
        seen.add(ident)
        if not isinstance(q.get('question'), str) or not q['question'].strip():
            raise ValueError(f'{ident}: Fragetext fehlt')
        answers = q.get('answers')
        if not isinstance(answers, dict) or set(answers) != set('abcd') or any(not isinstance(a, str) or not a.strip() for a in answers.values()) or q.get('solution') not in answers:
            raise ValueError(f'{ident}: Ungültige Antworten oder Lösung')
        if not isinstance(q.get('images'), list) or any(not isinstance(x, dict) or not re.fullmatch(r'images/[A-Za-z0-9._-]+\.(png|jpe?g|webp|gif|svg)', x.get('path', ''), re.I) for x in q['images']):
            raise ValueError(f'{ident}: Ungültige Bildreferenz')
    if seen != set(expected):
        raise ValueError(f'Katalog unvollständig: {len(seen)}/310 Fragen')
    rows.sort(key=lambda q: (q['scope'] != 'general', q['officialNumber']))
    return dict(raw, questions=rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, help='Bereits heruntergeladene Original-JSON anstelle des Online-Downloads')
    parser.add_argument('--output', type=Path, default=HERE / 'fragen-ni.json', help='Zielpfad (Standard: fragen-ni.json)')
    args = parser.parse_args()
    if args.input:
        raw = json.loads(args.input.read_text(encoding='utf-8-sig'))
    else:
        with urlopen(Request(URL, headers={'User-Agent': 'Lernpfad-NI/1.0'}), timeout=30) as response:
            raw = json.load(response)
    result = select(raw)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'310 Fragen geprüft und gespeichert: {args.output}')
    print('In der Lernapp unter Einstellungen > GitHub-Fragenkatalog / JSON importieren auswählen.')
    print('Bilder werden weiterhin von GitHub geladen. Nutzungsrechte vor Weiterveröffentlichung klären.')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, TypeError, KeyError) as exc:
        print(f'Import fehlgeschlagen: {exc}', file=sys.stderr)
        sys.exit(1)
