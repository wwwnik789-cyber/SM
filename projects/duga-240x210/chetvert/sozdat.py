from math import sin,cos,pi,hypot
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
D=Path(__file__).resolve().parent
a,b,w=2400.,2100.,150.
outer=[];inner=[]
for i in range(721):
 t=pi-i*pi/2/720
 x=a+a*cos(t);y=b-b*sin(t)
 nx=cos(t)/a;ny=-sin(t)/b;norm=hypot(nx,ny)
 outer.append((x,y));inner.append((x-w*nx/norm,y-w*ny/norm))
fmt=lambda p:f'{p[0]:.4f},{p[1]:.4f}'
path='M '+fmt(outer[0])+' '+' '.join('L '+fmt(p) for p in outer[1:])+' L '+fmt(inner[-1])+' '+' '.join('L '+fmt(p) for p in reversed(inner[:-1]))+' Z'
(D/'duga-chetvert-240x210.svg').write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="2400mm" height="2100mm" viewBox="0 0 2400 2100"><title>Четверть дуги 240 × 210 см</title><desc>Замкнутый контур полуэллиптической четверти, ширина 150 мм, единицы мм, масштаб 1:1. Ломаная 720 сегментов на сторону.</desc><path d="{path}" fill="none" stroke="black" stroke-width="1"/></svg>''',encoding='utf-8')
(D/'ПРОЧТИ-МЕНЯ.txt').write_text('''ПЛОСКАЯ ЧЕТВЕРТЬ ДУГИ\n\nSVG, масштаб 1:1, миллиметры. Внешний контур: 2400 × 2100 мм. От нижнего левого угла к верхнему правому; ширина полосы 150 мм по нормали. Один замкнутый контур, аппроксимация 720 отрезками на кривую. Без деления на листы, компенсации фрезы и креплений. Два края в крайнем положении соответственно горизонтальны и вертикальны. Фанера 18 мм и глубина изделия 100 мм в плоском контуре не изображаются. Конструкция, устойчивость, опоры и соединения требуют отдельной проверки.\n''',encoding='utf-8')
with ZipFile(D/'duga-chetvert-240x210.zip','w',ZIP_DEFLATED) as z:
 for n in ['duga-chetvert-240x210.svg','ПРОЧТИ-МЕНЯ.txt']: z.write(D/n,n)
