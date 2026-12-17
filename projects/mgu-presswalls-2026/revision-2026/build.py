from pathlib import Path
import base64,re,zipfile,html
import pymupdf as fitz
D=Path(__file__).resolve().parent; A=D.parent/'assets'
raw=fitz.open(D/'logo-volnoe-delo-original.pdf')[0].get_svg_image(text_as_path=True)
paths=''.join(re.findall(r'<path\b[^>]*/>',raw)[1:]) # first path is page clipping rectangle
white=re.sub(r'fill="#[0-9a-fA-F]{6}"','fill="#ffffff"',paths)
basis=(A/'logo-basis.svg').read_text();basisbody=re.search(r'<svg[^>]*>(.*)</svg>',basis,re.S).group(1)
whitebasis=basisbody.replace('#00617F','#FFFFFF')
itmp=base64.b64encode((A/'logo-itmp-msu.png').read_bytes()).decode()
itmpwhite=base64.b64encode((A/'logo-itmp-msu-white.png').read_bytes()).decode()
def basis_logo(x,y,w,blue=False):
 return f'<g transform="translate({x} {y}) scale({w/287.97})">{whitebasis if blue else basisbody}</g>'
def vol(x,y,w,blue=False):
 return f'<g transform="translate({x} {y}) scale({w/453.93}) translate(-193.98 -163.82)">{white if blue else paths}</g>'
def logo_itmp(x,y,w,blue=False):
 return f'<image x="{x}" y="{y}" width="{w}" height="{w*233/295:.2f}" href="data:image/png;base64,{itmpwhite if blue else itmp}"/>'
def doc(body,bg):
 return f'''<svg xmlns="http://www.w3.org/2000/svg" width="300mm" height="250mm" viewBox="0 0 300 250"><title>Эскиз пресс-волла 300 × 250 см, масштаб 1:10</title><rect width="300" height="250" fill="{bg}"/>{body}</svg>'''
# Фоновый силуэт — схематическая иллюстрация, не официальный логотип МГУ.
sil='<path d="M40 220V180H58V157H78V139H94V119H111V98H122V79H132V64H138V52H145V34H148V20H152V34H155V52H162V64H168V79H178V98H189V119H206V139H222V157H242V180H260V220Z" fill="#00617F" opacity=".045"/>'
# сетка 3 × 3 с крупным главным знаком по центру
parts=[sil]
for typ,x,y,w in [('basis',29,32,55),('vol',125,24,48),('itmp',224,22,34),('itmp',42,101,34),('basis',104,105,92),('vol',216,99,48),('vol',35,183,48),('itmp',133,179,34),('basis',214,191,55)]:
 parts.append({'basis':basis_logo,'vol':vol,'itmp':logo_itmp}[typ](x,y,w))
(D/'01-white.svg').write_text(doc(''.join(parts),'#ffffff'))
for slogan,lines in [('anniversary',['10 лет поддержки теоретической физики','и фундаментальной математики']),('future',['Мы инвестируем в людей и знания —','они изменят будущее и сформируют','новые ценности'])]:
 for pos in ['bottom','top']:
  content=[basis_logo(82,25,136,True)]
  ys=[104,117] if len(lines)==2 else [98,111,124]
  for y,t in zip(ys,lines):content.append(f'<text x="139" y="{y}" text-anchor="middle" font-family="Verdana, DejaVu Sans, sans-serif" font-size="7" fill="#ffffff">{html.escape(t)}</text>')
  if pos=='bottom': content.extend([vol(236,175,42,True),logo_itmp(246,207,24,True)])
  else: content.extend([vol(239,67,39,True),logo_itmp(246,101,24,True)])
  (D/f'02-blue-{slogan}-{pos}.svg').write_text(doc(''.join(content),'#00617F'))
readme='''МАКЕТЫ ДЛЯ СОГЛАСОВАНИЯ\n\nФронтальная видимая часть: 300 × 250 см; SVG в масштабе 1:10. Глубина конструкции 40 см, боковые торцы в файлы не включены. Вылеты не добавлены — согласовать с типографией.\n\n01-white.svg — белый пресс-волл, схематическая тень МГУ, центральный логотип «Базис».\n02-blue-anniversary-bottom.svg и 02-blue-anniversary-top.svg — юбилейная надпись и два положения партнёров.\n02-blue-future-bottom.svg и 02-blue-future-top.svg — надпись про инвестиции и два положения партнёров.\n\n«Вольное дело»: вектор из предоставленного клиентом PDF; для синего варианта перекрашен в белый, требуется согласование. ИТМФ: встроенный PNG из материала клиента, не вектор; для синего варианта переведён в белый. Силуэт МГУ — схематичная иллюстрация, не официальный знак. Шрифт текста Verdana, заменяется при отсутствии; перед производством перевести в кривые и согласовать цветопробу, размеры, торцы и вылеты. Это эскизы для согласования, не готовые печатные файлы.\n'''
(D/'ПРОЧТИ-МЕНЯ.txt').write_text(readme)
with zipfile.ZipFile(D/'makety-bazis-novye.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in sorted(D.glob('*.svg')):z.write(p,p.name)
 z.write(D/'ПРОЧТИ-МЕНЯ.txt','ПРОЧТИ-МЕНЯ.txt')
print('Созданы:',*[p.name for p in D.glob('*.svg')])
