import sys,yaml,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
n=sys.argv[1]; R='/home/user/romance-studio'; f='/tmp/wk/packets/ch%s-gloss.yaml'%n
if not os.path.exists(f): print('no new glossary entries'); sys.exit()
new=yaml.safe_load(open(f)) or {}
p=R+'/studio/glossary.yaml'; s=open(p).read(); g=yaml.safe_load(s)
def block(d):
    out=''
    for k,c in d.items():
        if k in (g.get('craft_terms') or {}) or k in (g.get('foreign_phrases') or {}): continue
        out+="  %s:\n    match: %s\n    label: %s\n    book: %s\n    gloss: %s\n"%(k,yaml.safe_dump(c['match']).strip().removesuffix('\n...'),yaml.safe_dump(c.get('label',k)).strip().removesuffix('\n...'),os.environ.get('BOOK','watchmakers-wager'),yaml.safe_dump(c['gloss'],width=10**6).strip().removesuffix('\n...'))
    return out
ct=block(new.get('craft_terms') or {}); fp=block(new.get('foreign_phrases') or {})
if ct: s=s.replace('\nforeign_phrases:','\n'+ct+'\nforeign_phrases:',1)
if fp: s=s.replace('\n# Words the foreign-phrase check','\n'+fp+'\n# Words the foreign-phrase check',1)
yaml.safe_load(s); open(p,'w').write(s); print('merged:',list((new.get('craft_terms') or {}))+list((new.get('foreign_phrases') or {})))
