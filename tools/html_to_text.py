import sys, re, html
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.out=[]; s.skip=0
    def handle_starttag(s,t,a):
        if t in ('script','style','noscript'): s.skip+=1
        if t in ('p','div','li','tr','br','h1','h2','h3','h4','td','th','table'): s.out.append('\n')
    def handle_endtag(s,t):
        if t in ('script','style','noscript') and s.skip: s.skip-=1
        if t in ('p','div','li','tr','h1','h2','h3','h4','td','th'): s.out.append('\n')
    def handle_data(s,d):
        if not s.skip: s.out.append(d)
raw=open(sys.argv[1],encoding='utf-8',errors='replace').read()
p=P(); p.feed(raw)
txt=html.unescape(''.join(p.out))
txt=re.sub(r'[ \t\xa0]+',' ',txt)
txt=re.sub(r'\n\s*\n+','\n',txt)
print(txt)
