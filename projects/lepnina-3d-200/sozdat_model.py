"""Приближённый рельеф по фото: яркость не является измерением глубины."""
import cv2
import numpy as np
from scipy.ndimage import gaussian_filter
import trimesh
from pathlib import Path

source=Path('/tmp/arena-coding-uploads/84e52ee7-0bca-4b44-8821-46ca11639887.jpg')
out=Path(__file__).resolve().parent
im=cv2.imread(str(source)); assert im is not None
hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); h,s,v=cv2.split(hsv)
mask=((s<110)&(v>75)&(h>12)&(h<55)).astype('uint8')*255
mask=cv2.morphologyEx(mask,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
cs,hier=cv2.findContours(mask,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_SIMPLE); hier=hier[0]
i=max((i for i in range(len(cs)) if hier[i][3]<0),key=lambda i:cv2.contourArea(cs[i])); x,y,w,h=cv2.boundingRect(cs[i]); print('bbox',x,y,w,h)
solid=np.zeros(mask.shape,np.uint8);cv2.drawContours(solid,cs,i,255,-1)
# Four visually apparent openings, not shadow cracks in the central damaged area.
for j,c in enumerate(cs):
 if hier[j][3]!=i:continue
 bx,by,bw,bh=cv2.boundingRect(c); area=cv2.contourArea(c)
 if area>3500 or (area>900 and 1000<by<1050 and 60<bw<95):cv2.drawContours(solid,cs,j,0,-1)
# Preserve original camera proportions; perspective and height are estimates.
W=500; H=round((h-1)/(w-1)*W); dx=200/W
roi=solid[y:y+h,x:x+w]; binary=cv2.resize(roi,(W,H),interpolation=cv2.INTER_AREA)>127
# Close sub-pixel separations, while keeping large openings.
binary=cv2.morphologyEx(binary.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)).astype(bool)
# Photo-derived detail with low-frequency shading removed, plus a rounded base.
gray=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)[y:y+h,x:x+w]
gray=cv2.resize(gray,(W,H),interpolation=cv2.INTER_AREA).astype(float)/255
base=gaussian_filter(gray,0.9); local=base-gaussian_filter(base,13)
dist=cv2.distanceTransform(binary.astype('uint8'),cv2.DIST_L2,5)
# Shadow patterns are only suggestive of relief, not measurements.
height=4+8*np.minimum(dist/16,1)+np.clip(local*26,-4,5)
height=gaussian_filter(height,0.8)
# Visual structural ridges, traced by hand in photo pixel coordinates.
canvas=np.zeros(im.shape[:2],np.uint8)
def stroke(points,width=14):cv2.polylines(canvas,[np.array(points,np.int32)],False,255,width,cv2.LINE_AA)
# Paired inner scrolls and extended curved ribs.
stroke([(670,900),(658,876),(628,859),(600,872),(590,900),(595,923),(610,936),(629,933),(638,918),(630,905),(617,905)],18)
stroke([(750,900),(762,876),(792,859),(820,872),(830,900),(825,923),(810,936),(791,933),(782,918),(790,905),(803,905)],18)
stroke([(666,915),(665,961),(642,1005),(598,1038),(530,1064),(450,1085),(365,1091)],15)
stroke([(754,915),(755,961),(778,1005),(822,1038),(890,1064),(970,1085),(1055,1091)],15)
stroke([(655,948),(626,992),(570,1018),(500,1035),(421,1043)],9)
stroke([(765,948),(794,992),(850,1018),(920,1035),(999,1043)],9)
# Shell ridges top and bottom.
for end in [(664,570),(683,558),(704,552),(724,552),(744,558),(765,575)]:stroke([(714,655),end],8)
for end in [(655,1105),(680,1124),(709,1135),(737,1124),(762,1104)]:stroke([(710,1066),end],9)
ridges=cv2.resize(canvas[y:y+h,x:x+w],(W,H),interpolation=cv2.INTER_AREA).astype(float)/255
height+=gaussian_filter(ridges,2.0)*3.8
# Keep a flat printable back and make highest relief approx. 30 mm.
height=np.maximum(height,3);height=3+(height-3)*27/max(0.01,float(height[binary].max()-3))
# Create top and bottom surfaces per occupied cell, with shared grid vertices.
H,W=binary.shape; ids={}; vertices=[]
def vertex(ix,iy,top):
 key=(ix,iy,top)
 if key not in ids:
  yy=min(max(iy,0),H-1);xx=min(max(ix,0),W-1)
  # average nearby occupied pixels for continuous height on boundaries
  ys=slice(max(0,iy-1),min(H,iy+1));xs=slice(max(0,ix-1),min(W,ix+1)); b=binary[ys,xs]; a=height[ys,xs]
  z=float(a[b].mean()) if top and b.any() else (3.0 if top else 0.0)
  ids[key]=len(vertices);vertices.append((ix*dx,(H-iy)*dx,z))
 return ids[key]
faces=[]
for yy,xx in np.argwhere(binary):
 a,b,c,d=vertex(xx,yy,1),vertex(xx+1,yy,1),vertex(xx+1,yy+1,1),vertex(xx,yy+1,1)
 A,B,C,D=vertex(xx,yy,0),vertex(xx+1,yy,0),vertex(xx+1,yy+1,0),vertex(xx,yy+1,0)
 # Grid y increases downward, hence reversed normals on top.
 faces.extend([(a,c,b),(a,d,c),(A,B,C),(A,C,D)])
 for edge,neighbor in [((a,b,A,B),(yy-1,xx)),((b,c,B,C),(yy,xx+1)),((c,d,C,D),(yy+1,xx)),((d,a,D,A),(yy,xx-1))]:
  ny,nx=neighbor
  if ny<0 or ny>=H or nx<0 or nx>=W or not binary[ny,nx]:
   u,v,U,V=edge;faces.extend([(u,v,V),(u,V,U)])
mesh=trimesh.Trimesh(vertices=np.array(vertices),faces=np.array(faces),process=True)
trimesh.repair.fix_normals(mesh)
print('vertices/faces',len(mesh.vertices),len(mesh.faces),'watertight',mesh.is_watertight,'components',len(mesh.split(only_watertight=False)),'bounds',mesh.bounds)
mesh.export(out/'lepnina-200-eskiz.stl')
# DAE unit is meter: retain millimetre numeric values but declare unit in Collada asset.
import collada
c=collada.Collada(); c.assetInfo.unitname='millimeter'; c.assetInfo.unitmeter=0.001; c.assetInfo.upaxis='Z_UP'
verts=np.asarray(mesh.vertices,dtype=np.float32).ravel(); src=collada.source.FloatSource('verts',verts,('X','Y','Z'))
geo=collada.geometry.Geometry(c,'ornament','ornament',[src]); il=collada.source.InputList();il.addInput(0,'VERTEX','#verts')
tri=geo.createTriangleSet(np.asarray(mesh.faces,dtype=np.int32).ravel(),il,None);geo.primitives.append(tri);c.geometries.append(geo)
node=collada.scene.Node('ornament-node',children=[collada.scene.GeometryNode(geo,[])]); scene=collada.scene.Scene('scene',[node]);c.scenes.append(scene);c.scene=scene;c.write(str(out/'lepnina-200-eskiz.dae'))
# A diagnostic relief preview; not a photograph or a precise reconstruction.
z=gaussian_filter(height,1.2); gy,gx=np.gradient(z); shade=np.clip(185-9*gx-13*gy,50,245).astype(np.uint8); shade[~binary]=255
cv2.imwrite(str(out/'predprosmotr.png'),cv2.resize(shade,(1000,round(H*1000/W)),interpolation=cv2.INTER_CUBIC))
