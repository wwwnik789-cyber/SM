from math import sin,cos,pi,hypot
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import ezdxf
D=Path(__file__).resolve().parent
a,b,w=2400.,2100.,150.; outer=[];inner=[]
for i in range(361):
 t=pi-i*pi/2/360;x=a+a*cos(t);y=b*sin(t);nx=cos(t)/a;ny=sin(t)/b;n=hypot(nx,ny)
 outer.append((x,y));inner.append((x-w*nx/n,y-w*ny/n))
pts=outer+inner[::-1]
for version,name,entity in [('R12','duga-r12-linii.dxf','lines'),('R2000','duga-2000-poliliniya.dxf','poly')]:
 d=ezdxf.new(version,setup=False);d.header['$INSUNITS']=4;m=d.modelspace()
 if entity=='lines':
  for u,v in zip(pts,pts[1:]+pts[:1]):m.add_line((*u,0),(*v,0),dxfattribs={'layer':'0'})
 else:m.add_lwpolyline(pts,close=True,dxfattribs={'layer':'0'})
 d.saveas(D/name)
 read=ezdxf.readfile(D/name); report=read.audit()
 print(name,'entities',len(read.modelspace()),'ошибки аудита',len(report.errors),'исправления',len(report.fixes))
(D/'ИНСТРУКЦИЯ.txt').write_text('''ЦЕЛАЯ ДУГА ДЛЯ ИМПОРТА В SKETCHUP\n\nНоминальный размер 2400 × 2100 мм, ширина 150 мм, координаты в миллиметрах. Плоские контуры без стыка, размещены в плоскости XY, кривая аппроксимирована короткими отрезками.\n\n1. du ga-r12-linii.dxf: версия DXF R12, отрезки LINE; сначала попробуйте этот файл.\n2. duga-2000-poliliniya.dxf: версия DXF 2000, замкнутая полилиния; попробуйте, если первый не импортируется или не создаёт грань.\n\nВ SketchUp Pro: Файл → Импорт → AutoCAD (*.dxf), в параметрах выбрать миллиметры. После импорта открыть группу и проверить габариты. Если грань не создана, проверьте замкнутость или обведите одно ребро инструментом «Линия». Затем вытяните грань на 18 мм. Файлы не проверены в самом SketchUp. Версия SketchUp, поддержка импорта DWG/DXF и текст ошибки важны для диагностики.\n'''.replace('du ga','duga'),encoding='utf-8')
with ZipFile(D/'duga-sketchup-ispravlennaya.zip','w',ZIP_DEFLATED) as z:
 for n in ['duga-r12-linii.dxf','duga-2000-poliliniya.dxf','ИНСТРУКЦИЯ.txt']:z.write(D/n,n)
