from pathlib import Path
from decimal import Decimal
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer, KeepTogether
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
D=Path(__file__).resolve().parent
pdfmetrics.registerFont(TTFont('DejaVu','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('DejaVuBold','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
rows=[
 ('01','Баннерное каше: печать на баннере','м²','13.475','900'),
 ('01','Каше: конструкция и крепёж, ориентировочно','компл.','1','34000'),
 ('02','Раус: печать на баннере','м²','8.4','900'),
 ('02','Раус: брус, каркас и крепёж','компл.','1','16500'),
 ('02','Лестница: материал, печать и каркас','компл.','1','12500'),
 ('03','Оконная плёнка съёмная: материал и полноцветная печать','м²','5.652','1900'),
 ('04','Баннер за стойкой: печать','м²','9.8','900'),
 ('04','Баннер: крепёж / конструкция, ориентировочно','компл.','1','9500'),
 ('05','Логотипы: плёнка и плоттерная резка','шт.','6','1000'),
 ('06','Круглые наклейки: печать и контурная резка','шт.','8','650'),
 ('07','Доставка на площадку и разгрузка','рейс','1','12500'),
 ('08','Монтаж и нанесение всех позиций','компл.','1','45000'),
 ('09','Демонтаж, снятие плёнки и погрузка','компл.','1','28000'),
 ('10','Вывоз и утилизация: резерв, по согласованию','компл.','1','9000'),
]
def money(d):return f'{d.quantize(Decimal("1")):,}'.replace(',',' ')+' ₽'
total=sum((Decimal(q)*Decimal(p)).quantize(Decimal("1")) for _,_,_,q,p in rows)
print('total',total)
pdfmetrics.registerFontFamily('DejaVu',normal='DejaVu',bold='DejaVuBold',italic='DejaVu',boldItalic='DejaVuBold')
normal=ParagraphStyle('normal',fontName='DejaVu',fontSize=7.8,leading=11,spaceAfter=4)
small=ParagraphStyle('small',parent=normal,fontSize=6.8,leading=9)
head=ParagraphStyle('head',fontName='DejaVuBold',fontSize=15,leading=19,spaceAfter=7,textColor=colors.HexColor('#153f55'))
sub=ParagraphStyle('sub',fontName='DejaVuBold',fontSize=9.5,leading=13,spaceBefore=8,spaceAfter=5)
P=lambda s:Paragraph(s,small)
data=[[P('<b>№ ТЗ</b>'),P('<b>Позиция / состав</b>'),P('<b>Ед.</b>'),P('<b>Кол-во</b>'),P('<b>Цена</b>'),P('<b>Стоимость</b>')]]
for num,desc,unit,q,price in rows:
 data.append([P(num),P(desc),P(unit),P(q.replace('.',',')),P(money(Decimal(price))),P(money(Decimal(q)*Decimal(price)))])
data.append([P(''),P('<b>ИТОГО (включая резерв на вывоз)</b>'),P(''),P(''),P(''),P('<b>'+money(total)+'</b>')])
t=Table(data,colWidths=[14*mm,75*mm,13*mm,19*mm,22*mm,25*mm],repeatRows=1,hAlign='LEFT')
t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#dce8ed')),('BACKGROUND',(0,-1),(-1,-1),colors.HexColor('#e9f0f3')),('GRID',(0,0),(-1,-1),.35,colors.HexColor('#b4c5cb')),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),4),('RIGHTPADDING',(0,0),(-1,-1),4),('TOPPADDING',(0,0),(-1,-1),3.5),('BOTTOMPADDING',(0,0),(-1,-1),3.5)]))
story=[Paragraph('Предварительная смета',head),Paragraph('Оформление конференции МАВРС · Москва · 22–23 января 2027 года',normal),Paragraph('<b>Ориентировочный внутренний расчёт: цены и объёмы требуют проверки и согласования. Не является подтверждённым коммерческим предложением.</b>',normal),Paragraph('Площадка: Palmira Art Hotel, Москва, 4-я Магистральная ул., 4/11. Монтаж: 21 января 2027 года. Демонтаж — по согласованию с площадкой.',normal),t,Spacer(1,6*mm),Paragraph('Условия и допущения',sub),Paragraph('• НДС не выделяется — по указанным заказчиком условиям; формулировку для договора необходимо проверить по фактическому налоговому режиму.',normal),Paragraph('• Цены условные, не являются проверенными прайсами поставщиков. Вывоз и утилизация — отдельная резервная строка, включена в общий итог; окончательный объём и необходимость согласовываются.',normal),Paragraph('• Стоимость монтажа и демонтажа указана общими отдельными строками и не включена в цены изготовления; разгрузка включена в доставку, погрузка — в демонтаж. Включены материалы, печать, резка и ориентировочный крепёж, указанные в таблице.',normal),Paragraph('• Замер, крепления каше на высоте и доступ к площадке, условия применения съёмной оконной плёнки и её демонтажа, размеры лестницы и поинтов требуют уточнения. Стоимость выезда на замер в расчёт не включена.',normal),Paragraph('• Изготовление и дата получения финальных макетов будут подтверждены после замера, согласования технического решения и сроков поставки; фирменный логотип МАВРС необходим в векторе.',normal),Paragraph('Контакты: +7 (495) 799-00-19 · sm-production.ru · @sm_production',normal)]
SimpleDocTemplate(str(D/'предварительная-смета-МАВРС.pdf'),pagesize=A4,leftMargin=18*mm,rightMargin=18*mm,topMargin=14*mm,bottomMargin=14*mm,title='Предварительная смета МАВРС').build(story)
