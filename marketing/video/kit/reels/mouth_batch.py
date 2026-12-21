"""Landmarks de lábio por quadro (Vision do macOS). Roda no venv ~/agents/_shared/.venv_vision.
uso: mouth_batch.py <pasta_de_jpgs> <saida.json> <largura> <altura>"""
import sys,glob,os,json,Vision
from Foundation import NSURL
src=sys.argv[1]; out=sys.argv[2]; W,H=int(sys.argv[3]),int(sys.argv[4])
res=[]
for f in sorted(glob.glob(src+"/*.jpg")):
    h=Vision.VNImageRequestHandler.alloc().initWithURL_options_(NSURL.fileURLWithPath_(f),{})
    req=Vision.VNDetectFaceLandmarksRequest.alloc().init()
    ok,err=h.performRequests_error_([req],None)
    r=req.results() if ok else []
    if not r: res.append(None); continue
    o=max(r,key=lambda x:x.boundingBox().size.width)
    bb=o.boundingBox(); lm=o.landmarks()
    if lm is None: res.append(None); continue
    reg=lm.innerLips(); n=reg.pointCount(); pts=reg.pointsInImageOfSize_((W,H))
    ys=[pts[i][1] for i in range(n)]; xs=[pts[i][0] for i in range(n)]
    outer=lm.outerLips(); m=outer.pointCount(); p2=outer.pointsInImageOfSize_((W,H))
    oy=[p2[i][1] for i in range(m)]
    res.append([float(max(ys)-min(ys)),float(max(xs)-min(xs)),float(max(oy)-min(oy)),float(bb.size.height*H),float(bb.origin.x),float(bb.origin.y)])
json.dump(res,open(out,"w"))
print("ok",len(res),sum(1 for x in res if x is None),"sem rosto")
