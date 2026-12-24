"""Check packed robe collision at stored and quarter-step linearly interpolated animation frames."""
from knee_test import *
def main():
    report=json.loads((ROOT/'collision_report.json').read_text())
    for suf in ('','_low'):
        cm,ca,cf=read('hero_core'+suf); old,oa,of=read('robe_chest'+suf); new,na,nf=read('robe_chest'+suf,OUT); bm,ba,bf=read('robe_boots'+suf)
        # Reconstruct the two new panel triangle ranges from the original mesh index count.
        prefix=len(of[np.all(~np.isin(oa['bone'][of],[19,20,21,22]),axis=1)])
        panel=nf[prefix:]
        legs=[10,11,16,17]
        rt=of[np.all(np.isin(oa['bone'][of],legs),axis=1)]
        ct=cf[np.all(np.isin(ca['bone'][cf],legs),axis=1)]
        bt=bf[np.all(np.isin(ba['bone'][bf],legs),axis=1)]
        anim,w=get_anim(cm); result={}
        for name,(start,n,loop) in cm['clips'].items():
            counts=[]; ts=0
            for i in range(n):
                ni=(i+1)%n if loop else min(i+1,n-1)
                for f in [0,.25,.5,.75] if loop or i!=n-1 else [0]:
                    ma=anim[start+i]*(1-f)+anim[start+ni]*f; wa=w[start+i]*(1-f)+w[start+ni]*f
                    rv=calc(old,oa,ma,wa); cv=calc(cm,ca,ma,wa); bv=calc(bm,ba,ma,wa)
                    coll=bvh(np.concatenate([rv,cv,bv]),np.concatenate([rt,ct+len(rv),bt+len(rv)+len(cv)]))
                    cloth=bvh(calc(new,na,ma,wa),panel)
                    count=len(coll.overlap(cloth)); ts+=1
                    if count: counts.append([i,f,count])
            result[name]={'samples':ts,'intersecting_samples':len(counts),'events':counts}
        report[suf or 'full']['interpolated']=result
        print(suf,{name:(v['samples'],v['intersecting_samples']) for name,v in result.items()},flush=True)
    (ROOT/'collision_report.json').write_text(json.dumps(report,indent=2))
if __name__=='__main__':main()
