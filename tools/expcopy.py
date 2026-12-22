# Makes the experiment copy ("Forsaken Ones experiment") from dist/exp.html (EXP=1 build): its own save slot, its own title, no cloud save.
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
s=open(ROOT+'dist/exp.html').read()
s=s.replace('exile3.save','exile3.exp')
assert s.count('<title>Untitled exile game 3D</title>')==1;s=s.replace('<title>Untitled exile game 3D</title>','<title>Forsaken Ones experiment</title>')
i=s.find("claude.use('db')");assert i>0;s=s[:i]+"claude.use('nodb')"+s[i+16:]
os.makedirs('/home/claude/ex',exist_ok=True);open('/home/claude/ex/index.html','w').write(s);print('experiment',len(s)//1024,'KB')
