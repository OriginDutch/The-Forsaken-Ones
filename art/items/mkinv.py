import base64,json
D='/home/claude/v3/art/items/'
NAMES={'wand_bent':'Bent wand','rod_knuckle':'Knucklebone rod','staff_ossuary':'Ossuary staff','lantern_cracked':'Cracked lantern','lantern_grave':'Grave lantern','reliquary':'Reliquary',
'hood_sack':'Sackcloth hood','cowl_iron':'Iron cowl','helm_sexton':"Sexton's helm",'rags_burial':'Burial rags','shroud_ringed':'Ringed shroud','plate_crypt':'Crypt plate',
'wraps_bandage':'Bandage wraps','gloves_digger':"Digger's gloves",'gauntlets_bone':'Bone gauntlets','boots_mud':'Mud boots','boots_mourner':"Mourner's boots",'greaves_iron':'Iron greaves',
'belt_rope':'Rope','belt_coffin':'Coffin strap','belt_keys':'Chain of keys','amu_tooth':'Tooth on a string','amu_saint':'Tin saint','amu_pearl':'Black pearl',
'ring_wire':'Wire ring','ring_coffin':'Coffin ring','ring_bishop':"Bishop's ring",'u_rosary':'The Red Rosary','u_mitts':"Chainpriest's Mitts",'u_heel':'Emberheel',
'u_crown':'Crown of the Uncounted','u_wick':'Nine-Wick Candelabra','u_shroud':'The Runaway Shroud','cur_wax':'Grave wax','cur_hex':'Hex coin','cur_tear':"Saint's tear"}
SZ={'wand_bent':(1,3),'rod_knuckle':(1,3),'staff_ossuary':(2,3),'u_wick':(2,3)}
for k in NAMES:
    if k in SZ: continue
    p=k.split('_')[0]
    SZ[k]={'lantern':(2,2),'reliquary':(2,2),'hood':(2,2),'cowl':(2,2),'helm':(2,2),'rags':(2,3),'shroud':(2,3),'plate':(2,3),'wraps':(2,2),'gloves':(2,2),'gauntlets':(2,2),
           'boots':(2,2),'greaves':(2,2),'belt':(2,1),'amu':(1,1),'ring':(1,1),'cur':(1,1)}.get(p)
SZ.update({'u_rosary':(1,1),'u_mitts':(2,2),'u_heel':(2,2),'u_crown':(2,2),'u_shroud':(2,3)})
RARE_NAMES={'staff_ossuary':'Grim Spine','helm_sexton':'Hollow Toll','plate_crypt':'Dread Carapace','ring_bishop':'Vigil Loop','wand_bent':'Rot Whisper','amu_pearl':'Drowned Eye','cowl_iron':'Mourning Visor','belt_coffin':'Gloom Cinch'}
MAGIC_PRE={'lantern_grave':"Glowing {} of the Wake",'boots_mourner':"Hasted {}",'ring_coffin':"{} of Ash",'shroud_ringed':"Warded {}",'rod_knuckle':"Cruel {}",'gauntlets_bone':"{} of the Lynx",'greaves_iron':"Sturdy {}",'amu_tooth':"{} of Hunger"}
def b64(k): return 'data:image/png;base64,'+base64.b64encode(open(D+k+'.png','rb').read()).decode()
def rar(k):
    if k.startswith('u_'): return 'unique'
    if k.startswith('cur_'): return 'currency'
    if k in RARE_NAMES: return 'rare'
    if k in MAGIC_PRE: return 'magic'
    return 'normal'
def title(k):
    r=rar(k); b=NAMES[k]
    if r=='rare': return [RARE_NAMES[k],b]
    if r=='magic': return [MAGIC_PRE[k].format(b)]
    return [b]
EQUIP={'weapon':'staff_ossuary','offhand':'lantern_grave','head':'helm_sexton','chest':'plate_crypt','gloves':'u_mitts','boots':'boots_mourner','belt':'belt_keys','amulet':'u_rosary','ring1':'ring_bishop','ring2':'ring_coffin'}
# doll slots in cell units (x,y,w,h)
SLOT={'weapon':(0,.8,2,4),'ring1':(2.15,3.2,1,1),'head':(3.3,0,2,2),'amulet':(5.45,1,1,1),'chest':(3.3,2.15,2,3),'ring2':(5.45,3.2,1,1),'offhand':(6.6,.8,2,4),
      'gloves':(0,5.3,2,2),'belt':(3.3,5.3,2,1),'boots':(6.6,5.3,2,2)}
BAG=[('u_wick',1,1),('rags_burial',3,1),('shroud_ringed',5,1),('wand_bent',7,1),('rod_knuckle',8,1),('u_crown',9,1),('hood_sack',11,1),('cowl_iron',9,3),('gauntlets_bone',11,3),
     ('belt_rope',1,4),('belt_coffin',1,5),('boots_mud',3,4),('greaves_iron',5,4),('amu_tooth',7,4),('amu_pearl',8,4),('ring_wire',7,5),('cur_hex',8,5),('cur_wax',9,5),('cur_tear',10,5),('amu_saint',11,5)]
used=set(EQUIP.values())|{b[0] for b in BAG}
IMG={k:b64(k) for k in used}
TT={  # hand-written examples; everything else gets a short generic tooltip from JS
'plate_crypt':{'r':'rare','t':['Dread Carapace','Crypt Plate'],'base':['Armour: <b>412</b>','Energy Shield: <b>38</b>'],'req':'Requires Level 44, 96 Str, 41 Int','imp':['+12% to Minion Life'],
  'mods':['+74 to maximum Life','+31% to Cold Resistance','+18% to Chaos Resistance','38% increased Armour','Minions have +9% to all Resistances']},
'u_crown':{'r':'unique','t':['Crown of the Uncounted','Ossuary Circlet'],'base':['Energy Shield: <b>96</b>'],'req':'Requires Level 58, 102 Int','imp':[],
  'mods':['+1 to maximum number of Raised Skeletons per 10 enemies slain recently','Minions deal 1% increased Damage per Finger Bone','+48 to maximum Energy Shield','Your Skeletons cannot be counted'],
  'flav':'Thirteen fingers, and none of them mine.<br>The fourteenth will be yours.'},
}
data={'img':IMG,'names':NAMES,'sz':SZ,'rar':{k:rar(k) for k in NAMES},'title':{k:title(k) for k in NAMES},'tt':TT}
html=open(D+'inv_template.html').read()
html=html.replace('/*DATA*/',json.dumps(data)).replace('/*EQUIP*/',json.dumps(EQUIP)).replace('/*SLOT*/',json.dumps(SLOT)).replace('/*BAG*/',json.dumps(BAG))
open(D+'inventory.html','w').write(html); print(len(html)//1024,'KB')
