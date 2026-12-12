import sys
W='Zero One Two Three Four Five Six Seven Eight Nine Ten Eleven Twelve Thirteen Fourteen Fifteen Sixteen Seventeen Eighteen Nineteen Twenty'.split()
def word(n):
    if n<=20: return W[n]
    t,u=divmod(n,10); T={2:'Twenty',3:'Thirty'}[t]
    return T if u==0 else T+'-'+W[u]
EPI=sys.argv[1]=='epilogue'
n=36 if EPI else int(sys.argv[1]); pov='Camille' if n%2 else 'Henri'
for k in ('draft','cont','state'):
    t=open('/tmp/wk/%s_prompt.txt'%k).read()
    t=(t.replace('chapters/ch{NN}.md','chapters/epilogue.md').replace('packets/ch{NN}.md','packets/epilogue.md').replace('state/ch{NN}-state.md','state/epilogue-state.md').replace('# Chapter {WORD}','# Epilogue').replace('Chapter {N}','the Epilogue').replace('Ch.{N}','the Epilogue') if EPI else t)
    t=t.replace('{NN}','%02d'%n).replace('{PP}','%02d'%(n-1)).replace('{N}',str(n)).replace('{WORD}',word(n)).replace('{POV}',pov)
    open('/tmp/wk/prompts/%s%s.txt'%(k,'epilogue' if EPI else '%02d'%n),'w').write(t)
