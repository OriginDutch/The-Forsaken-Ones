# hero + game shots of monsters already in the game, from out/<name>.json. usage: python3 mobs_render.py <name> <clip> <t>
import sys
NAME,CLIP,T=sys.argv[1],sys.argv[2],float(sys.argv[3]); sys.argv=[sys.argv[0],NAME]
exec(open('/home/claude/v3/kit.py').read())
exec(open('/home/claude/v3/art/foes/common.py').read())
HAZE.update({'ghoul':(.9,.85,.7),'archer':(.5,.6,.85),'leaper':(.85,.15,.08),'ghoul_champion':(1,.72,.25),'lurker':(.15,.9,.6),'ghoul_drowned':(.2,.75,.8),'ghoul_frost':(.55,.8,1),'ghoul_ash':(1,.4,.1)})
j=json.load(open(f'/home/claude/v3/out/{NAME}.json')); dt=[('p','<i2',3),('bone','u1'),('mat','u1'),('n','i1',3),('ao','u1'),('da','i1',3),('cl','u1'),('db','i1',3),('o','u1')]
A=np.frombuffer(base64.b64decode(j['v']),dt); I=np.frombuffer(base64.b64decode(j['i']),np.uint16).reshape(-1,3); p=A['p']/32767*j['scale']
an=np.frombuffer(base64.b64decode(j['anim']),np.float32).reshape(-1,len(j['bones'])*12+16); s0,n,loop=j['clips'][CLIP]; row=an[s0+min(n-1,int(T*n if loop else T*(n-1)))]; nb=len(j['bones'])
w=row[nb*12:]; cl=A['cl'].astype(int); p=p+(A['da']/127*j['wave'])*w[2*cl][:,None]+(A['db']/127*j['wave'])*w[2*cl+1][:,None]
B=row[:nb*12].reshape(nb,3,4); Q=B[A['bone']]; P=np.einsum('nij,nj->ni',Q[:,:,:3],p)+Q[:,:,3]
me=bpy.data.meshes.new(NAME); me.from_pydata(P.tolist(),[],I.tolist()); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
for k in NAMES: me.materials.append(MATS[k])
me.polygons.foreach_set('material_index',A['mat'][I[:,0]].astype(int).tolist()); o=bpy.data.objects.new(NAME,me); col.objects.link(o)
o.parent=J['R']
H=float(P[:,2].max()); Rr=float(np.abs(P[:,:2]).max())
gl=[(tuple(P[i]+np.array((0,-.06,0))),.6,(1,.2,.05)) for i in np.where(A['mat']==NAMES.index('EYE'))[0][::40]][:2]
hero_shot(NAME,max(H,1.6),gl,samples=32)
game_shot(NAME,max(H,1.6),Rr)
