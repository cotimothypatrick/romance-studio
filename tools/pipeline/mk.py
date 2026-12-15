import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from books import CFG,BOOK,B
W='Zero One Two Three Four Five Six Seven Eight Nine Ten Eleven Twelve Thirteen Fourteen Fifteen Sixteen Seventeen Eighteen Nineteen Twenty'.split()
def word(n):
    if n<=20: return W[n]
    t,u=divmod(n,10); T={2:'Twenty',3:'Thirty'}[t]
    return T if u==0 else T+'-'+W[u]
EPI=sys.argv[1]=='epilogue'
n=36 if EPI else int(sys.argv[1]); pov=CFG['odd'] if n%2 else CFG['even']
for k in ('draft','cont','state','skim'):
    t=open('/tmp/wk/%s_prompt.txt'%k).read()
    t=(t.replace('chapters/ch{NN}.md','chapters/epilogue.md').replace('packets/ch{NN}.md','packets/epilogue.md').replace('state/ch{NN}-state.md','state/epilogue-state.md').replace('# Chapter {WORD}','# Epilogue').replace('avoid_check.py {N}','avoid_check.py epilogue books/{SLUG}/chapters/epilogue.md').replace('skim/ch{NN}.txt','skim/epilogue.txt').replace('Chapter {N}','the Epilogue').replace('Ch.{N}','the Epilogue') if EPI else t)
    t=t.replace('{BANS}',' --bans' if os.path.exists(B+'/bans.on') else '').replace('{TITLE}',CFG['title']).replace('{SLUG}',BOOK).replace('{EXTRA}',CFG['extra']).replace('{GLOSSFOR}',CFG['gloss_for']).replace('{SKIM_STORY}',CFG.get('skim_story','')).replace('{TELLNOTE}',CFG['tellnote']).replace('{NN}','%02d'%n).replace('{PP}','%02d'%(n-1)).replace('{N}',str(n)).replace('{WORD}',word(n)).replace('{POV}',pov)
    open('/tmp/wk/prompts/%s%s.txt'%(k,'epilogue' if EPI else '%02d'%n),'w').write(t)
