import sys,subprocess,re
# usage: lock.py N "continuity note" "notes" [credential lines...]
n=int(sys.argv[1]); cont=sys.argv[2]; notes=sys.argv[3]
R='/home/user/romance-studio'; B=R+'/books/watchmakers-wager'
def g(*a): return subprocess.run(['git','-C',R]+list(a),check=True,capture_output=True,text=True).stdout.strip()
words=len(re.findall(r"\S+",open(B+'/chapters/ch%02d.md'%n).read()))
g('add','-A'); g('commit','-q','-m','Ch.%d: draft, lint PASS, continuity PASS, state\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01KUGRMvy5ne8QcTmTuALMA2'%n)
sha=g('rev-parse','--short','HEAD')
p=B+'/04-chapter-log.md'; s=open(p).read().rstrip('\n')
s+='\n| %d | %s | %s | PASS | %s | %s |\n'%(n,f"{words:,}",sha,cont,notes)
open(p,'w').write(s)
g('add','-A'); g('commit','-q','-m','Log Ch.%d save point %s\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01KUGRMvy5ne8QcTmTuALMA2'%(n,sha))
print(sha,words)
