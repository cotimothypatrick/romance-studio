#!/usr/bin/env python3
"""Assemble the drafting packet for chapter N (only the files the Project Instructions allow)."""
import re, sys, os
R='/home/user/romance-studio'; B=R+'/books/watchmakers-wager'
n=int(sys.argv[1])
def rd(p): return open(p,encoding='utf-8').read().strip()
outline=rd(B+'/03-outline.md')
blocks=re.split(r'(?=```yaml\nchapter: )',outline)
blk=[b for b in blocks if re.match(r'```yaml\nchapter: %d\n'%n,b)][0].strip()
def beats(n):
    import glob
    for f in sorted(glob.glob(B+'/beats/part*.md')):
        t=open(f).read(); m=re.search(r'^## Ch\.%d\b.*?(?=^## Ch\.|\Z)'%n,t,re.M|re.S)
        if m: return m.group(0).strip()
    return '(none: draft from the outline block)'
def gloss(text):
    import yaml
    g=yaml.safe_load(open(R+'/studio/glossary.yaml'))
    keys=[];ent=[]
    for sec in ('craft_terms','foreign_phrases'):
        for k,c in (g.get(sec) or {}).items():
            keys.append(c.get('label',k))
            if re.search(c['match'],text,re.I): ent.append('- %s: %s'%(c.get('label',k),c['gloss']))
    return 'Already registered (do not re-add): '+', '.join(keys)+'\n\nRelevant definitions:\n'+('\n'.join(ent) or '(none matched)')
canon=rd(R+'/universe/canon.yaml')
i=canon.index('# Book: The Watchmaker')
book_canon=canon[:canon.index('# Universe 1')]+canon[canon.rfind('# ---',0,i):]
log=rd(B+'/04-chapter-log.md'); log=log[:log.index('## locked_chapters')].strip()
parts=[
 ('STYLE GUIDE (drafting summary)', rd(R+'/studio/style-guide-short.md')),
 ('CRAFT GUARDRAILS', rd(R+'/studio/craft-guardrails.md')),
 ('GLOSSARY (entries likely in this chapter + all registered keys)', gloss(blk+'\n'+beats(n))),
 ('VOICE CARD: CAMILLE', rd(B+'/voice-cards/camille.md')),
 ('VOICE CARD: HENRI', rd(B+'/voice-cards/henri.md')),
 ('HEAT SETTING (reader profile excerpt)', 'Level 2.5 for this book: open-door, a little longer and warmer than Level 2. On-page: consent-charged dialogue, kissing, undressing in motion, hands and skin in the POV voice. Fade cleanly BEFORE explicit anatomy or mechanical play-by-play. ~400-700 words of on-page intimacy max per scene. Only chapters tagged intimate_scene in the outline get an on-page scene; other chapters use only the touch beats the chapter log plans.'),
 ('THIS CHAPTER\'S OUTLINE BLOCK', blk),
 ('SCENE BEATS FOR THIS CHAPTER (follow these; they refine the outline block)', beats(n)),
 ('STATE AFTER PREVIOUS CHAPTER', rd(B+'/state/ch%02d-state.md'%(n-1))),
 ('CANON (universe/canon.yaml, this book + name registry)', book_canon),
 ('CHAPTER LOG CAPS (used beats, props, credentials)', log),
]
out='\n\n'.join('=== %s ===\n%s'%(h,t) for h,t in parts)
os.makedirs('/tmp/wk/packets',exist_ok=True)
open('/tmp/wk/packets/ch%02d.md'%n,'w').write(out)
print(len(out.split()),'words')
