exec(open('/home/claude/art/archer.py').read())
def pts():
    return {n:J[n].matrix_world@Vector(v) for n,v in(('Wrist.L',(0,0,0)),('Elbow.R',(0,0,-.375)),('Elbow.L',(0,0,0)),('Shoulder.R',(0,0,-.31)),('Ankle.L',(0,0,0)),('Ankle.R',(0,0,0)),('Head',(0,0,.1)))}|{'nock':A_.location.copy()}
for k,N in(('shoot',200),('walk',200)):
    P=[]; 
    for i in range(N+1): pose(k,i/N,0); P.append(pts())
    v={n:[(P[i+1][n]-P[i][n]).length*N for i in range(N)] for n in P[0]}
    for n in v:
        acc=[abs(v[n][i+1]-v[n][i]) for i in range(N-1)]; j=max(range(N-1),key=lambda i:acc[i]); print(k,n,'top speed',round(max(v[n]),1),'biggest jerk',round(acc[j],1),'at',round(j/N,3))
    if k=='walk': print('loop gap',round(max((P[0][n]-P[N][n]).length for n in P[0]),4))
