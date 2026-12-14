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
        if m:
            head='\n'.join(l for l in t.split('\n## Ch')[0].splitlines() if l.startswith(('**Avoid','**Reed','**Tells')))
            return (head+'\n\n' if head else '')+m.group(0).strip()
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
def banter_images(n):
    # Optional (books started from the Gemini kit have books/<slug>/06-banter-images.yaml): this chapter's
    # narrator's banter, the running jokes, and the palettes of the places named on the Bible: line of its beats.
    import yaml
    f=B+'/06-banter-images.yaml'
    if not os.path.exists(f): return None
    d=yaml.safe_load(open(f,encoding='utf-8')) or {}
    b=d.get('banter') or {}; pal=d.get('image_palette') or {}
    pov=CFG['odd'] if (n%2 and not EPI) else CFG['even']
    bt=beats(n); out=[]
    out.append('Running jokes (use at most one, only if the scene invites it; let it change as the leads close in):')
    out+=['- %s (first used %s)'%(j.get('joke'),j.get('first_use')) for j in b.get('running_jokes') or []]
    out.append('%s pet phrases: %s'%(pov,'; '.join((b.get('pet_phrases') or {}).get(pov,[]))))
    out.append('%s sample lines (seeds for tone, never copy verbatim):'%pov)
    out+=['- '+x for x in (b.get('lines') or {}).get(pov,[])]
    out.append('Image palettes for the places in this chapter (pick fresh details; never one object twice in a chapter):')
    hit=[k for k in pal if re.search(r'\b%s\b'%re.escape(k),bt) or k.replace('_',' ') in bt.lower()]
    for k in hit or ['(no place key matched the beats; use the bible entries)']:
        e=pal.get(k) or {}
        if e: out.append('- %s: %s. AVOID: %s'%(k,'; '.join(e.get('details') or []),e.get('avoid','')))
        else: out.append(k)
    return '\n'.join(out)
canon=rd(R+'/universe/canon.yaml')
i=canon.index(CFG['canon_marker'])
j=canon.find('\n# ----',i+len(CFG['canon_marker']))
j=canon.find('\n# ----',j+5) if j!=-1 and canon[j:j+400].count('# Studio-wide')==0 else j
book_canon=canon[:canon.index('# Universe 1')]+canon[canon.rfind('# ---',0,i):(j if j!=-1 else len(canon))]
import yaml as _y
_u=CFG.get('universe')
bible=''
if _u:
    _d=_y.safe_load(canon)['universes'][_u]
    _bt=beats(n); _m=re.search(r'\*\*Bible:\*\*(.*)',_bt)
    _keys=set(re.findall(r'[A-Za-z_]+',_m.group(1))) if _m else set()
    _sel={sec:{k:v for k,v in (_d.get(sec) or {}).items() if (not _keys or k in _keys)} for sec in ('characters','places')}
    bible=_y.safe_dump({'universes':{_u:_sel}},sort_keys=False,allow_unicode=True,width=200)
if bible: book_canon+='\n\n# Universe bible (characters and places on page this chapter)\n'+bible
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
def never_list():
    # New books (books/<slug>/bans.on): a compact never-list with 'Instead' lines, from studio/new-book/bans.yaml.
    if not os.path.exists(B+'/bans.on'): return None
    import yaml
    d=yaml.safe_load(open(R+'/studio/new-book/bans.yaml',encoding='utf-8'))
    return d['packet_never'].strip()+'\n(Checked after drafting by the lint; a hit fails the chapter. Banter and the place palette are your alternatives.)'
bi=banter_images(n)
if bi: parts.insert(-3,('BANTER BANK AND IMAGE PALETTE (optional seasoning from the outline stage; the beats and voice card win)',bi))
nv=never_list()
if nv: parts.insert(-3,('NEVER LIST (studio-wide bans, with what to do instead)',nv))
# XML-tagged sections: Claude separates instructions from story data more reliably this way.
out='\n\n'.join('<section name="%s">\n%s\n</section>'%(h,t) for h,t in parts)
os.makedirs('/tmp/wk/packets',exist_ok=True)
open('/tmp/wk/packets/%s.md'%('epilogue' if EPI else 'ch%02d'%n),'w').write(out)
print(len(out.split()),'words')
