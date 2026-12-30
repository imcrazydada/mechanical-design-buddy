"""Planar STEP to a review-only parallel strip in mm. Python, cadquery and ezdxf."""
import argparse,math,json,sys
from pathlib import Path

def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument("step",type=Path)
 p.add_argument("output",type=Path)
 for key in ("edge","web","gap"):
  p.add_argument("--"+key,required=True,type=float)
 p.add_argument("--lanes",type=int,choices=range(1,9),required=True)
 p.add_argument("--angle",type=int,choices=(0,90,180,270),default=0)
 p.add_argument("--count",type=int,default=7)
 a=p.parse_args()
 if not 2<=a.count<=50 or not all(math.isfinite(v) and v>0 for v in (a.edge,a.web,a.gap)):
  p.error("Use 2..50 pitches and positive finite edge/web/gap values in mm.")
 d=a.output
 if d.exists():p.error("Use a new output folder; no overwriting.")
 if a.step.suffix.lower() not in (".stp",".step") or not a.step.is_file():p.error("STEP file required")
 import cadquery as cq,ezdxf
 from ezdxf import zoom
 source=cq.importers.importStep(str(a.step)).solids().vals()
 if len(source)!=1 or not source[0].isValid():p.error("Need one valid flat solid.")
 s=source[0].rotate((0,0,0),(0,0,1),a.angle)
 b=s.BoundingBox()
 w,h,t=b.xlen,b.ylen,b.zlen
 if not 0<t<min(w,h):p.error("Align the thickness with Z.")
 faces=[f for f in s.Faces() if f.geomType()=='PLANE' and abs(f.Center().z-b.zmax)<1e-5 and f.normalAt().z>.999999]
 if len(faces)!=1:p.error("Need one planar top face.")
 f=faces[0];area=f.Area()
 if any(e.geomType() not in ('LINE','CIRCLE') for e in f.Edges()):p.error("Only lines and circular edges supported.")
 prism=cq.Solid.extrudeLinear(f.outerWire(),f.innerWires(),cq.Vector(0,0,-t))
 if abs(area*t-s.Volume())>1e-5*max(1,s.Volume()) or s.cut(prism).Volume()+prism.cut(s).Volume()>1e-5*max(1,s.Volume()):
  p.error("Bends, steps, countersinks or draft detected. Supply the flat blank.")
 pitch=w+a.web
 def case(n):
  width=n*h+(n-1)*a.gap+2*a.edge
  return dict(lanes=n,width_mm=round(width,6),pitch_mm=round(pitch,6),net_percent=round(100*n*area/(width*pitch),4))
 width=case(a.lanes)['width_mm']
 rows=[(i-(a.lanes-1)/2)*(h+a.gap) for i in range(a.lanes)]
 data=dict(source=a.step.name,angle=a.angle,thickness_mm=round(t,6),net_mm2=round(area,6),edge=a.edge,web=a.web,gap=a.gap,centers_y=rows,selected=case(a.lanes),comparison=[case(i) for i in sorted({1,2,a.lanes})],note="Steady-state outline layout only. No startup, tail or process scrap allowance.")
 parts=[f.translate(((j+.5)*pitch-(b.xmax+b.xmin)/2,y-(b.ymax+b.ymin)/2,-b.zmax)) for j in range(a.count) for y in rows]
 d.mkdir(parents=True)
 out=d/'strip.dxf'
 cq.exporters.exportDXF(cq.Compound.makeCompound(parts),str(out))
 doc=ezdxf.readfile(out)
 doc.units=4
 m=doc.modelspace()
 doc.layers.add('STOCK',color=3)
 doc.layers.add('BLANK',color=5)
 for e in m:e.dxf.layer='BLANK'
 L=pitch*a.count
 m.add_lwpolyline([(0,-width/2),(L,-width/2),(L,width/2),(0,width/2)],close=True,dxfattribs={'layer':'STOCK'})
 m.add_text(f"REVIEW  |  +X  |  {a.lanes} UP  P{pitch:g}  W{width:g}  T{t:g} mm",dxfattribs={'height':L/48,'insert':(0,width/2+L/30)})
 zoom.extents(m);doc.saveas(out)
 check=ezdxf.readfile(out)
 if check.audit().errors or len(check.modelspace().query('*[layer=="BLANK"]'))!=len(parts)*len(f.Edges()):raise ValueError('DXF audit failed')
 text=json.dumps(data,ensure_ascii=False,indent=2)
 (d/'layout.json').write_text(text,encoding='utf8')
 print(text)
if __name__=='__main__':main()
