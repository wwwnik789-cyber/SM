"""Полуэллиптическая арка: внешний контур 2400 × 2100 мм, нормальное смещение 150 мм."""
from math import sin,cos,pi,hypot
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
D=Path(__file__).resolve().parent
# y axis points down; x=1200 is the apex axis. Offset is measured along the ellipse normal.
a,b,w=1200.,2100.,150.
N=720
out=[];inside=[]
for i in range(N+1):
 t=pi-i*pi/N
 x=a+a*cos(t); y=b-b*sin(t)
 nx=cos(t)/a;ny=-sin(t)/b;norm=hypot(nx,ny)
 out.append((x,y));inside.append((x-w*nx/norm,y-w*ny/norm))
fmt=lambda p:f'{p[0]:.3f},{p[1]:.3f}'
path='M '+fmt(out[0])+' '+' '.join('L '+fmt(p) for p in out[1:])+' L '+fmt(inside[-1])+' '+' '.join('L '+fmt(p) for p in reversed(inside[:-1]))+' Z'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="2400mm" height="2100mm" viewBox="0 0 2400 2100">
<title>Дуга 240 × 210 см, полоса 15 см</title>
<desc>Полуэллипс. Наружный габарит 2400 × 2100 мм; внутренний контур смещён по нормали на 150 мм. Замкнутый контур реза, аппроксимация 720 отрезками. Единицы миллиметры, масштаб 1:1.</desc>
<path d="{path}" fill="none" stroke="#000000" stroke-width="1" vector-effect="non-scaling-stroke"/>
</svg>'''
(D/'duga-240x210-kontur.svg').write_text(svg,encoding='utf-8')
(D/'ПРОЧТИ-МЕНЯ.txt').write_text('''ПЛОСКИЙ КОНТУР ДУГИ\n\nSVG: натуральный размер 1:1, 2400 × 2100 мм, внешний полуэллипс. Ширина полосы 150 мм измерена по нормали к внешнему контуру. Это единый замкнутый контур без стыков и припусков. Внутренний пролёт у основания — 2100 мм, высота проёма по центру — 1950 мм.\n\nГлубина готовой конструкции 100 мм и фанера 18 мм в двумерном контуре не изображены. Контур не разбит на листы, крепления, опоры, перемычки и компенсация фрезы не предусмотрены. Прочность и устойчивость конструкции необходимо проверить отдельно; ширина 150 мм сама по себе их не гарантирует. При резке учитывать наружную сторону линии и диаметр фрезы.\n''',encoding='utf-8')
with ZipFile(D/'duga-240x210-vektor.zip','w',ZIP_DEFLATED) as z:
 z.write(D/'duga-240x210-kontur.svg','duga-240x210-kontur.svg');z.write(D/'ПРОЧТИ-МЕНЯ.txt','ПРОЧТИ-МЕНЯ.txt')
