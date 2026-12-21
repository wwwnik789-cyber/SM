"""DXF для SketchUp: единый замкнутый контур, координаты в миллиметрах."""
from math import sin,cos,pi,hypot
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
D=Path(__file__).resolve().parent
a,b,w=2400.,2100.,150.
outer=[];inner=[]
for i in range(721):
 t=pi-i*pi/2/720
 x=a+a*cos(t);y=b*sin(t)
 nx=cos(t)/a;ny=sin(t)/b;norm=hypot(nx,ny)
 outer.append((x,y));inner.append((x-w*nx/norm,y-w*ny/norm))
points=outer+list(reversed(inner))
lines=['0','SECTION','2','HEADER','9','$ACADVER','1','AC1015','9','$INSUNITS','70','4','0','ENDSEC','0','SECTION','2','TABLES','0','ENDSEC','0','SECTION','2','ENTITIES','0','LWPOLYLINE','100','AcDbEntity','8','0','100','AcDbPolyline','90',str(len(points)),'70','1','38','0.0']
for x,y in points:lines.extend(['10',f'{x:.6f}','20',f'{y:.6f}'])
lines.extend(['0','ENDSEC','0','EOF'])
(D/'duga-celikom-sketchup.dxf').write_text('\n'.join(lines)+'\n',encoding='ascii')
(D/'ИНСТРУКЦИЯ-DXF.txt').write_text('''ДУГА ДЛЯ SKETCHUP\n\nФайл DXF: 1 замкнутая плоская полилиния, единицы — миллиметры, натуральный размер 1:1. Наружный габарит 2400 × 2100 мм, ширина полосы 150 мм. Это целая деталь без стыка, а не раскладка для резки. Кривая приближена короткими прямыми отрезками.\n\nВ SketchUp Pro: Файл → Импорт → DXF, в параметрах выбрать миллиметры. После импорта проверьте габариты. Если грань не появилась автоматически, откройте группу двойным щелчком, проверьте замыкание и проведите линию по существующему ребру. Затем вытяните грань на 18 мм для модели одного листа фанеры. Глубина готовой конструкции 100 мм требует отдельной конструкции. Файл не содержит припусков, соединений и компенсации фрезы.\n''',encoding='utf-8')
with ZipFile(D/'duga-celikom-sketchup-dxf.zip','w',ZIP_DEFLATED) as z:
 for name in ['duga-celikom-sketchup.dxf','ИНСТРУКЦИЯ-DXF.txt']:z.write(D/name,name)
print('вершин:',len(points),'замкнуто: да; габариты:',round(max(x for x,y in points)-min(x for x,y in points),3),round(max(y for x,y in points)-min(y for x,y in points),3),'мм')
