import sys,os,cadquery as cq;sys.path.insert(0,'.');import models
os.makedirs('out',exist_ok=True)
for n in (sys.argv[1:] or list(models.ASSETS)):
    for p,(shape,mat) in models.ASSETS[n]().items():
        cq.exporters.export(shape,f"out/{n}__{p}__{mat}.stl",tolerance=0.2,angularTolerance=0.25)
    print('ok',n)
