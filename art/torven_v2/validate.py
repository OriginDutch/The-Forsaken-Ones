"""Structural checks on the actual WebGL model files; no game code is changed."""
from pathlib import Path
import base64, json, struct, math
root=Path(__file__).resolve().parents[2]/'assets/models'
expected_bones=['Root','Hips','Spine','Chest','Neck','Head','Shoulder.L','Elbow.L','Wrist.L','Hip.L','Knee.L','Ankle.L','Shoulder.R','Elbow.R','Wrist.R','Hip.R','Knee.R','Ankle.R','Cape top','Cloth front','Cloth back','Skirt.L','Skirt.R']
expected_clips={'idle':[0,32,True],'run':[32,32,True],'cast':[64,24,False],'throw':[88,30,False],'dash':[118,16,False],'hurt':[134,12,False],'death':[146,36,False]}
slots=['hero_core','robe_chest','robe_head','robe_belt','robe_gloves','robe_boots']
for suffix in ['', '_low']:
    total=0
    for name in slots:
        p=root/(name+suffix+'.json'); m=json.loads(p.read_text())
        assert m['bones']==expected_bones and m['scale']>0 and m['wave']>0
        v=base64.b64decode(m['v'],validate=True); i=base64.b64decode(m['i'],validate=True)
        assert len(v)%20==0 and len(i)%6==0
        nv=len(v)//20; indices=struct.unpack('<'+'H'*(len(i)//2),i)
        assert max(indices)<nv
        for offset in range(0,len(v),20):
            bone,mat=v[offset+6:offset+8]; channel=v[offset+15]
            assert bone<len(expected_bones) and mat<34 and channel<8,(p,offset,bone,mat,channel)
        tris=len(indices)//3; total+=tris
        if name=='hero_core':
            assert m['clips']==expected_clips
            a=base64.b64decode(m['anim'],validate=True)
            assert len(a)==182*(12*len(expected_bones)+16)*4
            assert all(math.isfinite(x[0]) for x in struct.iter_unpack('<f',a))
        else:
            assert 'anim' not in m
        print(f'{p.name:24} {nv:5} verts {tris:5} tris')
    print(f'{suffix or "full"}: {total:,} triangles (body + five clothing slots; weapon excluded)')
print('PASS: 12 files, 23 joints, 7 existing clips, valid vertex/index streams.')
