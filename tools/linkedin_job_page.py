import sys, re, html
raw=open(sys.argv[1],encoding='utf-8',errors='replace').read()
def g(p, default=''):
    m=re.search(p, raw, re.S); return html.unescape(re.sub(r'<[^>]+>',' ',m.group(1))).strip() if m else default
title=g(r'<h1[^>]*class="[^"]*top-card-layout__title[^"]*"[^>]*>(.*?)</h1>')
company=g(r'class="[^"]*topcard__org-name-link[^"]*"[^>]*>(.*?)</a>')
loc=g(r'class="[^"]*topcard__flavor topcard__flavor--bullet[^"]*"[^>]*>(.*?)</span>')
posted=g(r'class="[^"]*posted-time-ago__text[^"]*"[^>]*>(.*?)</span>')
appl=g(r'class="[^"]*num-applicants__caption[^"]*"[^>]*>(.*?)</span>')
crit=re.findall(r'<h3[^>]*description__job-criteria-subheader[^>]*>(.*?)</h3>\s*<span[^>]*description__job-criteria-text[^>]*>(.*?)</span>', raw, re.S)
crit=[(html.unescape(re.sub(r'<[^>]+>','',a)).strip(), html.unescape(re.sub(r'<[^>]+>','',b)).strip()) for a,b in crit]
desc=g(r'class="[^"]*show-more-less-html__markup[^"]*"[^>]*>(.*?)</div>')
desc=re.sub(r'\s+',' ',desc)
print(f"TITLE: {title}\nCOMPANY: {company}\nLOCATION: {loc}\nPOSTED: {posted}\nAPPLICANTS: {appl}\nCRITERIA: {crit}\nDESC ({len(desc)} chars): {desc[:1800]}\n")
