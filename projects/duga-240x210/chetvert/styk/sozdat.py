from math import sin,cos,pi,hypot
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
D=Path(__file__).resolve().parent
a,b,w=2400.,2100.,150.;N=720;k=240
outer=[];inner=[]
for i in range(N+1):
 t=pi-i*pi/(2*N);x=a+a*cos(t);y=b-b*sin(t);nx=cos(t)/a;ny=-sin(t)/b;n=hypot(nx,ny)
 outer.append((x,y));inner.append((x-w*nx/n,y-w*ny/n))
# соединение по нормали с одним прямоугольным шипом 50 × 50 мм вдоль касательной
p=outer[k];q=inner[k];nx=(q[0]-p[0])/w;ny=(q[1]-p[1])/w
# tangent from lower left to upper right
tx,ty=-ny,nx
seam=[]
for d,along in [(0,0),(50,0),(50,50),(100,50),(100,0),(150,0)]:seam.append((p[0]+nx*d+tx*along,p[1]+ny*d+ty*along))
parts=[outer[:k+1]+seam[1:]+list(reversed(inner[:k])),outer[k:]+list(reversed(inner[k:]))+list(reversed(seam[:-1]))]
fmt=lambda p:f'{p[0]:.4f},{p[1]:.4f}'
for i,points in enumerate(parts,1):
 minx=min(x for x,y in points);miny=min(y for x,y in points);maxx=max(x for x,y in points);maxy=max(y for x,y in points)
 W=maxx-minx;H=maxy-miny
 print(f'Деталь {i}: {W:.1f} × {H:.1f} мм')
 assert (W<=2440 and H<=1220) or (H<=2440 and W<=1220)
 # a 5 mm margin surrounds the bounding box; not a machining allowance
 path='M '+' L '.join(fmt((x-minx+5,y-miny+5)) for x,y in points)+' Z'
 svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W+10:.3f}mm" height="{H+10:.3f}mm" viewBox="0 0 {W+10:.3f} {H+10:.3f}"><title>Дуга — деталь {i}, эскиз стыка</title><path d="{path}" fill="none" stroke="black" stroke-width="0.5"/></svg>'
 (D/f'detal-{i}.svg').write_text(svg,encoding='utf-8')
(D/'ВАЖНО.txt').write_text('''ЭСКИЗ СТЫКА, НЕ УПРАВЛЯЮЩАЯ ПРОГРАММА ДЛЯ ФРЕЗЫ\n\nДуга 2400 × 2100 мм, ширина полосы 150 мм. Два отдельных замкнутых SVG-контура в масштабе 1:1. Каждая деталь отдельно вписывается в лист 2440 × 1220 мм; совместную раскладку на один лист не выполняли. Разрез размещён на высоте около 1050 мм от нижней границы, а не на равной длине кривой, чтобы детали по отдельности подходили под габариты листа.\n\nЭскизный шип 50 × 50 мм в плоскости 18-мм фанеры; рассчитан без зазора и без компенсации инструмента. Внутренние углы не учитывают диаметр фрезы: перед раскроем нужны поднутрения или согласованное скругление, а также пробная посадка с технологическим зазором. Диаметр фрезы заказчиком не указан. Один плоский стык не гарантирует прочность или жёсткость; конструктору необходимо предусмотреть накладки/крепёж и устойчивое основание для конструкции глубиной 100 мм.\n''',encoding='utf-8')
with ZipFile(D/'duga-2-detali-eskiz.zip','w',ZIP_DEFLATED) as z:
 for n in ['detal-1.svg','detal-2.svg','ВАЖНО.txt']:z.write(D/n,n)
