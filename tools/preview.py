# Makes the test copy ("Cursed isle preview") from dist/index.html: its own save slot, its own title, no cloud save.
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
s=open(ROOT+'dist/index.html').read()
s=s.replace('exile3.save','exile3.isle')
assert s.count('<title>Untitled exile game 3D</title>')==1;s=s.replace('<title>Untitled exile game 3D</title>','<title>Cursed isle preview</title>')
i=s.find("claude.use('db')");assert i>0;s=s[:i]+"claude.use('nodb')"+s[i+16:]
os.makedirs('/home/claude/pv',exist_ok=True);open('/home/claude/pv/index.html','w').write(s);print('preview',len(s)//1024,'KB')
