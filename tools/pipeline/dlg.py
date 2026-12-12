import re,sys
t=open(sys.argv[1]).read(); w=len(t.split()); q=sum(len(m.split()) for m in re.findall(r'"([^"]*)"',t))
print('words %d, dialogue %.0f%%'%(w,100*q/max(w,1)))
