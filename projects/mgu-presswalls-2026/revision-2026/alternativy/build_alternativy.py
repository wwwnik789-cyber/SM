from pathlib import Path
import importlib.util, html, zipfile
D=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('base',D.parent/'build.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
B=m.basis_logo;V=m.vol;I=m.logo_itmp

def write(name,background,body):
 (D/name).write_text(m.doc(''.join(body),background),encoding='utf-8')
def txt(x,y,s,size=6.2,anchor='middle'):
 return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Verdana, DejaVu Sans, sans-serif" font-size="{size}" fill="white">{html.escape(s)}</text>'
# Белый: спокойные горизонтальные ряды, чередование, центральный главный знак.
sil='<path d="M33 228V194H51V177H69V158H86V141H101V123H114V103H126V81H136V63H143V47H148V27H152V47H157V63H164V81H174V103H186V123H199V141H214V158H231V177H249V194H267V228Z" fill="#00617F" opacity=".055"/>'
a=[sil]
for x,y in [(27,28),(217,28),(27,195),(217,195)]:a.append(B(x,y,56))
for x,y in [(126,23),(34,111),(218,111),(126,189)]:a.append(V(x,y,48))
for x,y in [(42,66),(130,65),(222,66),(42,158),(130,159),(222,158)]:a.append(I(x,y,32))
a.append(B(101,117,98));write('01-white-ritm.svg','#ffffff',a)
# Белый: шахматная композиция, главный знак в центре, мягкий силуэт.
a=[sil]
for typ,x,y,w in [('vol',28,28,47),('basis',121,34,58),('itmp',232,26,31),('itmp',37,88,31),('vol',226,84,47),('basis',94,112,112),('vol',28,164,47),('itmp',232,160,31),('basis',27,211,54),('vol',127,201,46),('itmp',232,198,31)]:a.append({'vol':V,'basis':B,'itmp':I}[typ](x,y,w))
write('02-white-center.svg','#ffffff',a)
# Синий: две композиции, каждая отдельно с каждой фразой.
for kind,lines in [('10-let',['10 лет поддержки теоретической физики','и фундаментальной математики']),('znaniya',['Мы инвестируем в людей и знания —','они изменят будущее и сформируют','новые ценности'])]:
 # плакат с горизонтальными тонкими линиями по краям, партнеры снизу
 a=['<path d="M18 85 H75 M225 85 H282 M18 160 H75 M225 160 H282" stroke="#ffffff" stroke-width=".55" opacity=".35"/>',B(83,27,134,True)]
 for j,s in enumerate(lines): a.append(txt(150,106+j*12,s,6.4))
 a.extend([V(226,181,47,True),I(238,214,23,True)])
 write(f'03-blue-akcent-{kind}.svg','#00617F',a)
 # мягкая тональная геометрия без вторжения в логотип, партнеры справа сверху
 a=['<path d="M0 170 L0 250 H117Z" fill="#ffffff" opacity=".035"/><path d="M0 182 L0 250 H96Z" fill="#ffffff" opacity=".05"/>','<path d="M19 82 H205" fill="none" stroke="#ffffff" stroke-opacity=".4" stroke-width=".5"/>',B(83,27,134,True),V(239,65,40,True),I(247,99,24,True)]
 for j,s in enumerate(lines): a.append(txt(121,112+j*12,s,6,anchor='middle'))
 write(f'04-blue-geometriya-{kind}.svg','#00617F',a)
(D/'ПРОЧТИ-МЕНЯ.txt').write_text('''ДОПОЛНИТЕЛЬНЫЕ ЭСКИЗЫ ДЛЯ СОГЛАСОВАНИЯ\n\n01 и 02 — белые пресс-воллы без слоганов. 03 и 04 — синие, каждый с двумя разными надписями.\nРазмер лицевой части 300 × 250 см, файлы в масштабе 1:10. Торцы глубиной 40 см и вылеты не входят.\n«Базис» и «Вольное дело» векторные; ИТМФ — растровый PNG от клиента. Белая версия «Вольного дела» перекрашена из предоставленного векторного оригинала, требует согласования. Силуэт МГУ — условная иллюстрация, не официальный знак. Текст использует Verdana или доступную замену. Перед печатью согласовать логотипы, цвет, торцы, вылеты и шрифты с типографией.\n''',encoding='utf-8')
with zipfile.ZipFile(D/'dopolnitelnye-varianty-bazis.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in sorted(D.glob('*.svg')):z.write(p,p.name)
 z.write(D/'ПРОЧТИ-МЕНЯ.txt','ПРОЧТИ-МЕНЯ.txt')
