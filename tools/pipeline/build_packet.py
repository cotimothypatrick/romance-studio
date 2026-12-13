#!/usr/bin/env python3
"""Assemble the drafting packet for chapter N (only the files the Project Instructions allow)."""
import re, sys, os
import sys as _s; _s.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from books import R,B,CFG,BOOK
EPI=sys.argv[1]=='epilogue'
n=36 if EPI else int(sys.argv[1])   # epilogue follows the last chapter (35)
def rd(p): return open(p,encoding='utf-8').read().strip()
outline=rd(B+'/03-outline.md')
blocks=re.split(r'(?=```yaml\nchapter: )',outline)
key='epilogue' if EPI else str(n)
blk=[b for b in blocks if re.match(r'```yaml\nchapter: %s\n'%key,b)][0].strip()
def beats(n):
    import glob
    for f in sorted(glob.glob(B+'/beats/part*.md')):
        t=open(f).read(); m=re.search(r'^## Ch\.%s\b.*?(?=^## |\Z)'%('epilogue' if EPI else n),t,re.M|re.S)
        if m: return m.group(0).strip()
    return '(none: draft from the outline block)'
def gloss(text):
    import yaml
    g=yaml.safe_load(open(R+'/studio/glossary.yaml'))
    keys=[];ent=[]
    for sec in ('craft_terms','foreign_phrases'):
        for k,c in (g.get(sec) or {}).items():
            if c.get('book') and c['book']!=BOOK: continue
            keys.append(c.get('label',k))
            if re.search(c['match'],text,re.I): ent.append('- %s: %s'%(c.get('label',k),c['gloss']))
    return 'Already registered (do not re-add): '+', '.join(keys)+'\n\nRelevant definitions:\n'+('\n'.join(ent) or '(none matched)')
canon=rd(R+'/universe/canon.yaml')
i=canon.index(CFG['canon_marker'])
j=canon.find('\n# ----',i+len(CFG['canon_marker']))
j=canon.find('\n# ----',j+5) if j!=-1 and canon[j:j+400].count('# Studio-wide')==0 else j
book_canon=canon[:canon.index('# Universe 1')]+canon[canon.rfind('# ---',0,i):(j if j!=-1 else len(canon))]
bible=canon[canon.index('universes:'):]
import re as _re
bible=_re.search(r'  nyc_prescott:.*?(?=\n# ----)',canon,_re.S)
bible=bible.group(0) if bible and BOOK=='first-mover' else ''
if bible: book_canon+='\n\n# Universe bible (characters and places)\nuniverses:\n'+bible
log=rd(B+'/04-chapter-log.md'); log=log[:log.index('## locked_chapters')].strip()
parts=[
 ('STYLE GUIDE (drafting summary)', rd(R+'/studio/style-guide-short.md')),
 ('CRAFT GUARDRAILS', rd(R+'/studio/craft-guardrails.md')),
 ('GLOSSARY (entries likely in this chapter + all registered keys)', gloss(blk+'\n'+beats(n))),
 ('VOICE CARD: '+CFG['cards'][0].upper(), rd(B+'/voice-cards/%s.md'%CFG['cards'][0])),
 ('VOICE CARD: '+CFG['cards'][1].upper(), rd(B+'/voice-cards/%s.md'%CFG['cards'][1])),
 ('HEAT SETTING (reader profile excerpt)', 'Level '+CFG['heat']+' for this book: open-door, a little longer and warmer than Level 2. On-page: consent-charged dialogue, kissing, undressing in motion, hands and skin in the POV voice. Fade cleanly BEFORE explicit anatomy or mechanical play-by-play. ~400-700 words of on-page intimacy max per scene. Only chapters tagged intimate_scene in the outline get an on-page scene; other chapters use only the touch beats the chapter log plans.'),
 ('THIS CHAPTER\'S OUTLINE BLOCK', blk),
 ('SCENE BEATS FOR THIS CHAPTER (follow these; they refine the outline block)', beats(n)),
 ('STATE AFTER PREVIOUS CHAPTER', rd(B+'/state/ch%02d-state.md'%(n-1)) if n>1 else '(none: this is the first chapter of the book)'),
 ('CANON (universe/canon.yaml, this book + name registry)', book_canon),
 ('CHAPTER LOG CAPS (used beats, props, credentials)', log),
]
# XML-tagged sections: Claude separates instructions from story data more reliably this way.
out='\n\n'.join('<section name="%s">\n%s\n</section>'%(h,t) for h,t in parts)
os.makedirs('/tmp/wk/packets',exist_ok=True)
open('/tmp/wk/packets/%s.md'%('epilogue' if EPI else 'ch%02d'%n),'w').write(out)
print(len(out.split()),'words')
