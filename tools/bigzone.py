# E23-24 experiment: bigger zones. Only in the experiment build (EXP=1 python3 tools/build.py), never in the real game or the test copy.
# The zone grid grows from 62 to 88 cells, the room grid from 5x5 to 7x7, and each map size gets more rooms and side rooms.
def game(r, e_src=None):
    r("const C=60, N=62;","const C=60, N=88;")
    r("const open=new Uint8Array(N*N),L=5,G=12;","const open=new Uint8Array(N*N),L=7,G=12;")
    r("t=new Uint8Array(FN*FN),blk=new Uint8Array(FN*FN),L=5,G=12,","t=new Uint8Array(FN*FN),blk=new Uint8Array(FN*FN),L=7,G=12,")
    r("const SIZES=[{name:'Small',n:4,side:1,loot:0},{name:'Normal',n:5,side:2,loot:.1},{name:'Large',n:7,side:3,loot:.2}];",
      "const SIZES=[{name:'Small',n:6,side:2,loot:0},{name:'Normal',n:8,side:4,loot:.1},{name:'Large',n:11,side:6,loot:.2}];")
    # the arena and the hideout sit in the middle of the bigger grid
    r("function makeArena(){const open=new Uint8Array(N*N),c=(x0,y0,x1,y1)=>{for(let y=y0;y<=y1;y++)for(let x=x0;x<=x1;x++)open[y*N+x]=1};",
      "function makeArena(){const open=new Uint8Array(N*N),c=(x0,y0,x1,y1)=>{for(let y=y0;y<=y1;y++)for(let x=x0;x<=x1;x++)open[y*N+x]=1};")
    r("'3 short zones'","'3 zones'")
