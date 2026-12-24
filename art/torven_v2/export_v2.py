"""Export only the two robe assets. The original hero animation is unchanged."""
from knee_test import *
import hashlib
def main():
    OUT.mkdir(parents=True,exist_ok=True)
    # A longer coat than V1; choose a wide hem that clears the thigh.
    # This can be tuned without changing the existing rig.
    p=(.18,.205,.52,.10,16.,164.)
    report={'parameters':p,'metrics_note':'Exact BVH triangle-overlap checks on sampled packed animation frames; area is the sum of intersecting cloth-triangle areas, not penetration area. Tests below cover knees/shins/feet.'}
    for suf in ('','_low'):
        c,m,a,tri,anim,w,coll,alltri=knee_data(suf)
        b,f,t=replace(m,a,alltri,p,bool(suf))
        before,area_before=area_test(m,a,tri,anim,w,coll)
        after,area_after=area_test(m,b,t,anim,w,coll)
        item={'before':clip_stats(before,c['clips']),'after':clip_stats(after,c['clips']),'before_triangle_area_sum':float(sum(area_before)),'after_triangle_area_sum':float(sum(area_after)), 'before_triangles':len(alltri),'after_triangles':len(f),'peak_before_frame':int(np.argmax(area_before)),'run_peak_before_frame':32+int(np.argmax(area_before[32:64]))}
        report[suf or 'full']=item
        print(suf,item,flush=True)
        for k in ['v','i']:
            m[k]=base64.b64encode((b if k=='v' else f.astype('<u2')).tobytes()).decode()
        assert len(b)<65536 and f.max()<len(b)
        assert np.isin(b['bone'],np.arange(23)).all()
        dest=OUT/('robe_chest'+suf+'.json')
        dest.write_text(json.dumps(m,separators=(',',':')))
        # Check body/sleeves/trousers are bit-identical to the original prefix.
        assert np.array_equal(b[:np.sum(~np.isin(a['bone'],[19,20,21,22]))],a[~np.isin(a['bone'],[19,20,21,22])])
    (ROOT/'collision_report.json').write_text(json.dumps(report,indent=2))
if __name__=='__main__':main()
