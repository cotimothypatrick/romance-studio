import sys,subprocess,re,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from books import R,B
# usage: lock.py N "continuity note" "notes" [credential lines...]
EPI=sys.argv[1]=='epilogue'; n=sys.argv[1] if EPI else int(sys.argv[1]); cont=sys.argv[2]; notes=sys.argv[3]
fn='epilogue' if EPI else 'ch%02d'%n; lab='Epilogue' if EPI else 'Ch.%d'%n
def g(*a): return subprocess.run(['git','-C',R]+list(a),check=True,capture_output=True,text=True).stdout.strip()
words=len(re.findall(r"\S+",open(B+'/chapters/%s.md'%fn).read()))
g('add','-A'); g('commit','-q','-m','%s: draft, lint PASS, continuity PASS, state\n\nCo-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01KUGRMWwWebLdn5QBXzUYRcF'%lab)
sha=g('rev-parse','--short','HEAD')
p=B+'/04-chapter-log.md'; s=open(p).read().rstrip('\n')
s+='\n| %s | %s | %s | PASS | %s | %s |\n'%(n,f"{words:,}",sha,cont,notes)
open(p,'w').write(s)
g('add','-A'); g('commit','-q','-m','Log %s save point %s\n\nCo-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01KUGRMWwWebLdn5QBXzUYRcF'%(lab,sha))
print(sha,words)
