from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor, Color
pdfmetrics.registerFont(TTFont('DV','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('DVB','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
p='docs/montazh/chek-list-montazha.pdf'
c=canvas.Canvas(p,pagesize=A4); W,H=A4
c.setTitle('Чек-лист подготовки к монтажу')
navy=HexColor('#173d55'); muted=HexColor('#536573'); line=HexColor('#b9c5cb')
def text(x,y,s,size=8,bold=False,color=HexColor('#162737')):
 c.setFillColor(color);c.setFont('DVB' if bold else 'DV',size);c.drawString(x,y,s)
def rule(x1,y,x2,col=line):
 c.setStrokeColor(col);c.setLineWidth(.5);c.line(x1,y,x2,y)
def field(x,y,label,end,size=8):
 text(x,y,label,size,True); a=x+pdfmetrics.stringWidth(label,'DVB',size)+5;rule(a,y-2,end,muted)
def bar(x,y,w,s):
 c.setFillColor(HexColor('#e5edf1'));c.rect(x,y-4,w,17,fill=1,stroke=0);c.setFillColor(navy);c.rect(x,y-4,4,17,fill=1,stroke=0);text(x+9,y,s,8.5,True)
def cb(x,y):
 c.setStrokeColor(navy);c.setLineWidth(.65);c.rect(x-4,y-3,8,8,stroke=1,fill=0)
text(29,808,'ЧЕК-ЛИСТ ПОДГОТОВКИ К МОНТАЖУ',14,True);text(480,808,'SM PRODUCTION',7,True,muted);rule(29,800,W-29,navy)
field(29,783,'Клиент',284);field(301,783,'Площадка / адрес',W-29)
field(29,765,'Дата начала монтажа',284);field(301,765,'Окончание: дата и время (дедлайн)',W-29,7)
field(29,747,'Ответственный за монтаж / телефон',284,7);field(301,747,'Контакт на площадке / телефон',W-29,7)
field(29,729,'Дата и время погрузки со склада',284,7)
c.saveState();c.translate(0,-18)
text(29,729,'Отметьте подготовленные позиции. Ненужное зачеркните; укажите количество и расположение.',7,color=muted)
bar(29,707,W-58,'1. РЕКЛАМНЫЕ КОНСТРУКЦИИ И ИХ РАСПОЛОЖЕНИЕ')
text(33,689,'Конструкция',7,True,muted);text(195,689,'Расположение на площадке',7,True,muted);text(409,689,'Кол-во',7,True,muted);text(485,689,'Отметка',7,True,muted)
for i in range(6):
 y=672-i*20
 c.setStrokeColor(muted);c.setLineWidth(.6);c.setDash(1,2);c.line(33,y-2,182,y-2);c.setDash()
 rule(193,y-2,402);rule(410,y-2,439);cb(503,y+1);rule(29,y-6,W-29)
bar(29,543,261,'2. ИНСТРУМЕНТЫ');bar(306,543,260,'3. РАСХОДНИКИ И КРЕПЁЖ')
for x in (29,306):
 text(x+4,525,'Позиция',7,True,muted);text(x+202,525,'Отметка',7,True,muted)
tools=['Шуруповёрт / аккумуляторы','Зарядное устройство','Биты / свёрла','Рулетка','Уровень','Нож / ножницы','Удлинитель','Лестница / стремянка','Другое']
supplies=['Саморезы / дюбели','Стяжки','Скотч','Двусторонний скотч','Верёвка / шнур','Люверсы / крепления','Перчатки','Запасной крепёж','Другое']
for x,arr in ((29,tools),(306,supplies)):
 for i,s in enumerate(arr):
  y=507-i*21;text(x+4,y,s,8);cb(x+222,y+1);rule(x,y-6,x+260)
field(29,293,'Собрал / дата',284);field(306,293,'Проверил погрузку / дата',566)
field(29,270,'Примечания / особенности площадки',566)
text(29,249,'Перед выездом проверьте комплектность конструкций, креплений и материалов под площадку.',7,color=muted)
c.restoreState();c.showPage();c.save()
print(p)
