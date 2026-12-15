"""Редактируемый текстовый SVG для Adobe Illustrator, формат A4."""
from xml.sax.saxutils import escape
from pathlib import Path
W,H=595.276,841.89
parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" viewBox="0 0 {W} {H}">', '<title>Чек-лист подготовки к монтажу</title>', '<desc>Текст сохранён текстом; шрифт Arial не внедрён. Откройте в Illustrator и при необходимости замените шрифт.</desc>', '<rect width="100%" height="100%" fill="white"/>']
def T(x,y,s,size=8,bold=False,color='#162737'):
 parts.append(f'<text x="{x}" y="{H-y:.2f}" font-family="Arial, sans-serif" font-size="{size}" font-weight="{"bold" if bold else "normal"}" fill="{color}" xml:space="preserve">{escape(s)}</text>')
def line(x1,y,x2,color='#b9c5cb',dash=''):
 parts.append(f'<line x1="{x1}" y1="{H-y:.2f}" x2="{x2}" y2="{H-y:.2f}" stroke="{color}" stroke-width="0.5" {dash}/>')
def field(x,y,label,end,start,size=8):
 T(x,y,label,size,True);line(start,y-2,end,'#536573')
def bar(x,y,w,s):
 parts.append(f'<rect x="{x}" y="{H-y-13:.2f}" width="{w}" height="17" fill="#e5edf1"/><rect x="{x}" y="{H-y-13:.2f}" width="4" height="17" fill="#173d55"/>');T(x+9,y,s,8.5,True)
def cb(x,y):
 parts.append(f'<rect x="{x-4}" y="{H-y-5:.2f}" width="8" height="8" fill="none" stroke="#173d55" stroke-width="0.65"/>')
T(29,808,'ЧЕК-ЛИСТ ПОДГОТОВКИ К МОНТАЖУ',14,True);T(480,808,'SM PRODUCTION',7,True,'#536573');line(29,800,566,'#173d55')
field(29,783,'Клиент',284,70);field(301,783,'Площадка / адрес',566,390)
field(29,765,'Дата начала монтажа',284,145);field(301,765,'Окончание: дата и время (дедлайн)',566,458,7)
field(29,747,'Ответственный за монтаж / телефон',284,188,7);field(301,747,'Контакт на площадке / телефон',566,445,7)
field(29,729,'Дата и время погрузки со склада',284,180,7)
T(29,711,'Отметьте подготовленные позиции. Ненужное зачеркните; укажите количество и расположение.',7,color='#536573')
bar(29,689,537,'1. РЕКЛАМНЫЕ КОНСТРУКЦИИ И ИХ РАСПОЛОЖЕНИЕ')
for x,s in [(33,'Конструкция'),(195,'Расположение на площадке'),(409,'Кол-во'),(485,'Отметка')]:T(x,671,s,7,True,'#536573')
for i in range(6):
 y=654-i*20;line(33,y-2,182,'#536573','stroke-dasharray="1 2"');line(193,y-2,402);line(410,y-2,439);cb(503,y+1);line(29,y-6,566)
bar(29,525,261,'2. ИНСТРУМЕНТЫ');bar(306,525,260,'3. РАСХОДНИКИ И КРЕПЁЖ')
tools=['Шуруповёрт / аккумуляторы','Зарядное устройство','Биты / свёрла','Рулетка','Уровень','Нож / ножницы','Удлинитель','Лестница / стремянка','Другое']
supplies=['Саморезы / дюбели','Стяжки','Скотч','Двусторонний скотч','Верёвка / шнур','Люверсы / крепления','Перчатки','Запасной крепёж','Другое']
for x,arr in ((29,tools),(306,supplies)):
 T(x+4,507,'Позиция',7,True,'#536573');T(x+202,507,'Отметка',7,True,'#536573')
 for i,s in enumerate(arr):
  y=489-i*21;T(x+4,y,s,8);cb(x+222,y+1);line(x,y-6,x+260)
field(29,275,'Собрал / дата',284,100);field(306,275,'Проверил погрузку / дата',566,433)
field(29,252,'Примечания / особенности площадки',566,202)
T(29,231,'Перед выездом проверьте комплектность конструкций, креплений и материалов под площадку.',7,color='#536573')
parts.append('</svg>')
Path('docs/montazh/chek-list-montazha-redaktiruemy.svg').write_text('\n'.join(parts),encoding='utf-8')
