#!/usr/bin/env python3
"""Importiert die 310 Fragen direkt aus der vom Nutzer angegebenen Website.
Benötigt Python 3, keine zusätzlichen Bibliotheken. Internet beim Import nötig.
"""
import base64, json, mimetypes, re, sys, webbrowser
from pathlib import Path
from html.parser import HTMLParser
from urllib.request import Request, urlopen
from urllib.parse import urljoin

ROOT='https://www.lebenindeutschlandtest.eu'
HERE=Path(__file__).resolve().parent
VOID={'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}
class Node:
    def __init__(self,tag='',attrs=()): self.tag=tag; self.attrs=dict(attrs); self.children=[]
    def text(self): return ''.join(x.text() if isinstance(x,Node) else x for x in self.children)
    def walk(self):
        for x in self.children:
            if isinstance(x,Node):
                yield x
                yield from x.walk()
class Parser(HTMLParser):
    def __init__(self): super().__init__(convert_charrefs=True); self.root=Node(); self.stack=[self.root]
    def handle_starttag(self,tag,attrs):
        n=Node(tag,attrs);self.stack[-1].children.append(n)
        if tag not in VOID:self.stack.append(n)
    def handle_startendtag(self,tag,attrs):self.stack[-1].children.append(Node(tag,attrs))
    def handle_endtag(self,tag):
        for i in range(len(self.stack)-1,0,-1):
            if self.stack[i].tag==tag:self.stack=self.stack[:i];break
    def handle_data(self,data):self.stack[-1].children.append(data)
def clean(s):return re.sub(r'\s+',' ',s).strip()
def fetch(url):
    with urlopen(Request(url,headers={'User-Agent':'Mozilla/5.0 (compatible; personal study app import)'}),timeout=35) as f:return f.read(),f.headers.get_content_type()
def html(url):
    p=Parser();p.feed(fetch(url)[0].decode('utf-8-sig'));return p.root
Q=re.compile(r'^Frage\s*(?:№|Nr\.?|#)?\s*(\d+)\s*:\s*(.+)$',re.I)
MARK=re.compile(r'^\s*([✓✔☑✗✘×–—−-])\s*')
def correct_key():
    root=html(ROOT+'/alle-fragen');key={}
    for n in root.walk():
        if n.tag!='li':continue
        t=clean(n.text());m=re.match(r'^Frage\s*(\d+)\s*:',t,re.I)
        if not m:continue
        if '✓' in t:
            ans=t.split('✓',1)[1];ans=re.split(r'Erklärung zu Frage\s*\d+',ans,1)[0];key[int(m[1])]=clean(ans)
        else:
            for x in n.walk():
                cls=x.attrs.get('class','').lower()
                if re.search(r'correct|richtig|right-answer|answer-right',cls):
                    ans=MARK.sub('',clean(x.text()));
                    if ans:key[int(m[1])]=ans;break
    return key

def parse(root,base,key):
    nodes=list(root.walk());heads=[]
    for i,n in enumerate(nodes):
        if n.tag not in ('h2','h3','h4'):continue
        m=Q.match(clean(n.text()))
        if m:heads.append((i,int(m[1]),m[2]))
    result=[]
    for j,(i,num,question) in enumerate(heads):
        end=heads[j+1][0] if j+1<len(heads) else len(nodes);part=nodes[i+1:end]
        # Die Antwortliste ist die erste Liste mit genau vier direkten Listenelementen.
        options=None
        for n in part:
            if n.tag not in ('ul','ol'):continue
            lis=[x for x in n.children if isinstance(x,Node) and x.tag=='li']
            if len(lis)==4:options=lis;break
        if not options:raise ValueError(f'Frage {num}: keine Liste mit vier Antworten gefunden')
        answers=[];marked=[]
        for k,n in enumerate(options):
            text=clean(n.text());m=MARK.match(text)
            if m and m[1] in '✓✔☑':marked.append(k)
            if not m:
                for x in [n,*n.walk()]:
                    attr=' '.join(x.attrs.get(a,'') or '' for a in ('class','title','aria-label','data-correct')).lower()
                    if re.search(r'(^|[\s_-])(correct|richtig|right|success)([\s_-]|$)',attr) and not re.search(r'incorrect|wrong|not-correct|false|incorrect-answer',attr):marked.append(k);break
            answers.append(MARK.sub('',text))
        marked=list(set(marked));expected=key.get(num)
        match=[k for k,a in enumerate(answers) if expected and clean(a)==clean(expected)]
        if len(match)==1:
            if len(marked)==1 and marked[0]!=match[0]:raise ValueError(f'Frage {num}: widersprüchliche Lösung')
            correct=match[0]
        elif len(marked)==1:correct=marked[0]
        else:raise ValueError(f'Frage {num}: richtige Antwort nicht eindeutig erkennbar')
        images=[]
        for n in part:
            if n.tag in ('ul','ol'):break
            if n.tag=='img':
                src=n.attrs.get('data-src') or n.attrs.get('src')
                if src:images.append(urljoin(base,src))
        result.append(dict(id=num,question=question,answers=answers,correct=correct,images=images))
    return result

def main():
    print('Originalkatalog wird importiert ...',flush=True)
    try:key=correct_key()
    except Exception:key={}
    result=[]
    for part in [f'{i}-{i+29}' for i in range(1,301,30)]+['ni']:
        url=ROOT+'/fragenkatalog/'+part
        rows=parse(html(url),url,key);expected=10 if part=='ni' else 30
        if len(rows)!=expected:raise ValueError(f'{part}: {len(rows)} statt {expected} Fragen gefunden')
        result.extend(rows);print(f'{part}: {len(rows)} Fragen importiert',flush=True)
    result.sort(key=lambda q:q['id'])
    expected=list(range(1,301))+list(range(381,391))
    if [q['id'] for q in result]!=expected:raise ValueError('Fragenliste unvollständig oder doppelte IDs')
    # Bilder direkt einbetten, damit die fertig erzeugte Website offline nutzbar ist.
    for q in result:
        images=[]
        for url in q['images']:
            if url.startswith('data:'):images.append(url);continue
            data,mime=fetch(url)
            if not mime.startswith('image/'):mime=mimetypes.guess_type(url)[0] or ''
            if not mime.startswith('image/'):raise ValueError(f'Frage {q["id"]}: Bild ungültig')
            images.append('data:'+mime+';base64,'+base64.b64encode(data).decode())
        q['images']=images
    raw={'source':'original','questions':result};payload=json.dumps(raw,ensure_ascii=False).replace('<','\\u003c')
    (HERE/'originalfragen.json').write_text(payload,encoding='utf-8')
    template=(HERE/'lernapp.html').read_text(encoding='utf-8');out=HERE/'lernapp-original.html'
    out.write_text(template.replace('<script id="embedded" type="application/json">null</script>','<script id="embedded" type="application/json">'+payload+'</script>'),encoding='utf-8')
    print('Fertig: '+str(out),flush=True);webbrowser.open(out.as_uri())
if __name__=='__main__':
    try:main()
    except Exception as e:print('Import abgebrochen: '+str(e),file=sys.stderr);sys.exit(1)
