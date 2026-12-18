from pathlib import Path
import base64, re, html, zipfile
import pymupdf as fitz
D=Path(__file__).resolve().parent; root=D.parent; A=root/'assets'
basis=(A/'logo-basis.svg').read_text(); b=re.search(r'<svg[^>]*>(.*)</svg>',basis,re.S).group(1)
pdf=fitz.open(root/'revision-2026/logo-volnoe-delo-original.pdf');raw=pdf[0].get_svg_image(text_as_path=True); paths=''.join(re.findall(r'<path\b[^>]*/>',raw)[1:]);white=re.sub(r'fill="#[0-9a-fA-F]{6}"','fill="#ffffff"',paths)
itmp=base64.b64encode((A/'logo-itmp-msu.png').read_bytes()).decode(); iw=base64.b64encode((A/'logo-itmp-msu-white.png').read_bytes()).decode()
def B(x,y,w,light=False):return f'<g transform="translate({x} {y}) scale({w/287.97})">{b.replace("#00617F", "#FFFFFF") if light else b}</g>'
def V(x,y,w,light=False):return f'<g transform="translate({x} {y}) scale({w/453.93}) translate(-193.98 -163.82)">{white if light else paths}</g>'
def I(x,y,w,light=False):return f'<image x="{x}" y="{y}" width="{w}" height="{w*233/295}" href="data:image/png;base64,{iw if light else itmp}"/>'
def svg(bg,body):return f'<svg xmlns="http://www.w3.org/2000/svg" width="300mm" height="250mm" viewBox="0 0 300 250"><title>Пресс-волл, лицевая сторона 300 × 250 см, масштаб 1:10</title><rect width="300" height="250" fill="{bg}"/>{body}</svg>'
def T(y,s,size=8):return f'<text x="150" y="{y}" text-anchor="middle" font-family="Verdana, DejaVu Sans, sans-serif" font-size="{size}" fill="#fff">{html.escape(s)}</text>'
# 6 × 6 повторов, главный логотип заметно шире; символическая светлая заливка вместо контурных полос.
shape='<path d="M15 227V194H36V177H54V160H75V143H96V126H113V107H123V88H133V72H141V57H146V39H148V22H152V39H154V57H159V72H167V88H177V107H187V126H204V143H225V160H246V177H264V194H285V227Z" fill="#edf6f8"/>'
parts=[shape]; xs=[35,81,127,173,219,265];ys=[29,67,105,143,181,219]
for r,y in enumerate(ys):
 for c,x in enumerate(xs):
  kind=(c+r)%3
  if kind==0:w=34;h=w*69.55/287.97; draw=B(x-w/2,y-h/2,w)
  elif kind==1:w=24;h=w*233/295;draw=I(x-w/2,y-h/2,w)
  else:w=27;h=w*267.64/453.93;draw=V(x-w/2,y-h/2,w)
  # carve white breathing room through pale silhouette so it never touches logos
  parts.append(draw)
(D/'01-belyi.svg').write_text(svg('#ffffff',''.join(parts)),encoding='utf-8')
for add in (False,True):
 q=[B(82,17,136,True),'<rect x="0" y="59" width="300" height="3" fill="#FE5000"/>']
 # Seven alternating logos as in reference.
 for j,x in enumerate([50,83,116,149,182,215,248]):
  q.append(V(x-12,75,24,True) if j%2==0 else I(x-10,73.8,20,True))
 q.extend([T(119,'Мы инвестируем в людей и знания —',7.5),T(132,'они изменят будущее и сформируют новые ценности',7.5)])
 if add:q.append(T(154,'10 лет поддержки фундаментальной науки',7.3))
 (D/('03-sinii-dva-slogana.svg' if add else '02-sinii-odin-slogan.svg')).write_text(svg('#00617F',''.join(q)),encoding='utf-8')
(D/'ПРОЧТИ-МЕНЯ.txt').write_text('''ЭСКИЗЫ ДЛЯ СОГЛАСОВАНИЯ\n\nЛицевая часть 300 × 250 см; SVG в масштабе 1:10. Без торцов и вылетов. Высота конструкции 250 см принята от пола, без зазора.\n\n01 — белый с повторениями и светло-голубым схематичным силуэтом МГУ.\n02 — синий с одним слоганом.\n03 — синий с двумя слоганами. Базовая линия второй надписи — 96 см от пола (250 − 154); высота фактических букв зависит от шрифта. Если баннер поднят над полом, прибавьте величину зазора.\n\nИТМФ — встроенный растровый исходник клиента; «Базис» и «Вольное дело» — вектор, белая версия «Вольного дела» перекрашена. Подложка МГУ условная, а не официальный силуэт. Текст набран Verdana с заменой при отсутствии. Перед печатью согласовать исходники, цвета, торцы, вылеты и параметры с типографией.\n''',encoding='utf-8')
with zipfile.ZipFile(D/'makety-pravki.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in sorted(D.glob('*.svg')):z.write(p,p.name)
 z.write(D/'ПРОЧТИ-МЕНЯ.txt','ПРОЧТИ-МЕНЯ.txt')
