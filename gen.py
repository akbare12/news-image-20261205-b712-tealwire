from PIL import Image, ImageDraw, ImageFont
import textwrap, math, os
W=1024; img=Image.new('RGB',(W,W),(16,38,50)); d=ImageDraw.Draw(img)
F='/usr/share/fonts/truetype/dejavu/'
def f(n,s,b=False):
    return ImageFont.truetype(F+('DejaVuSerif-Bold.ttf' if n=='serif' and b else 'DejaVuSerif.ttf' if n=='serif' else 'DejaVuSans-Bold.ttf' if b else 'DejaVuSans.ttf'),s)
def T(x,y,s,font,fill=(20,25,35),anchor=None): d.text((x,y),s,font=font,fill=fill,anchor=anchor)
def wrap(x,y,s,font,w,fill=(25,30,40),lh=None,maxl=4):
    lh=lh or font.size+3; words=s.split(); lines=[]; cur=''
    for wd in words:
        t=(cur+' '+wd).strip()
        if d.textlength(t,font=font)<=w: cur=t
        else: lines.append(cur); cur=wd
    if cur: lines.append(cur)
    for i,l in enumerate(lines[:maxl]): T(x,y+i*lh,l,font,fill)
    return y+min(len(lines),maxl)*lh
def pill(x,y,s,c):
    w=d.textlength(s,font=f('sans',9,True))+12; d.rounded_rectangle([x,y,x+w,y+16],8,fill=c); T(x+6,y+2,s,f('sans',9,True),(255,255,255)); return x+w
# masthead dark teal, date right
d.rectangle([0,0,W,106],fill=(246,232,196)); d.rectangle([0,106,W,112],fill=(196,42,42))
T(22,10,'THE WORLD',f('serif',40,True),(10,45,55)); T(24,58,'IN ONE PAGE  •  GLOBAL BRIEFING',f('sans',15,True),(150,40,40))
T(1002,8,'Saturday',f('serif',34,True),(10,45,55),anchor='ra'); T(1002,50,'5 December 2026',f('serif',27,True),(160,35,35),anchor='ra')
T(1002,84,'All stories dated 5 Dec unless DATE CHECK says otherwise',f('sans',10),(70,80,85),anchor='ra')
# ticker
d.rectangle([0,112,W,138],fill=(176,28,36)); T(16,117,'LIVE WIRE  •  GAMBIA VOTES  •  KYIV: 123 DRONES  •  FUJIAN KILLS 26  •  BITCOIN BELOW $50K  •  FORT HOOD 1PM CST',f('sans',12,True),(255,255,255))
# KPI strip (below ticker, amber)
kpis=[('1.15M','Gambia voters'),('4','killed Kyiv/Kaniv'),('123','drones overnight'),('26','Fujian deaths'),('5 + ~30','Reko Diq dead/hostages'),('1961','last US military exec.'),('3rd','night over Riyadh')]
x=14
for v,l in kpis:
    w=138 if len(v)<7 else 150
    d.rounded_rectangle([x,144,x+w,196],7,fill=(52,36,18),outline=(230,170,60),width=2)
    T(x+w/2,147,v,f('sans',21,True),(255,205,90),anchor='ma'); T(x+w/2,173,l,f('sans',10,True),(245,230,200),anchor='ma'); x+=w+7
def scene(x,y,w,h,kind,c1,c2):
    global d
    main_d=d; layer=Image.new('RGB',(W,W),c1); d=ImageDraw.Draw(layer)
    d.rectangle([x,y,x+w,y+h],fill=c1)
    d.ellipse([x+w-52,y+8,x+w-14,y+46],fill=(255,205,80))  # sun/moon
    for i in range(5): d.rectangle([x+8+i*(w//5),y+h-28-((i*17)%34),x+26+i*(w//5),y+h],fill=c2)
    cx,cy=x+w//2,y+h//2
    if kind=='vote':
        d.rounded_rectangle([cx-42,cy-8,cx+42,cy+42],6,fill=(245,240,220),outline=(30,30,30),width=3); d.rectangle([cx-30,cy-2,cx+30,cy+4],fill=(30,30,30))
        for i,col in enumerate([(200,40,40),(40,120,200),(40,170,80)]): d.ellipse([cx-34+i*28,cy-42,cx-12+i*28,cy-20],fill=col,outline=(255,255,255),width=2)
    elif kind=='missile':
        d.line([x+16,y+h-14,cx+30,y+18],fill=(255,230,150),width=5); d.polygon([(cx+30,y+10),(cx+52,y+30),(cx+22,y+34)],fill=(230,60,40))
        for i in range(4): d.ellipse([cx-50+i*28,cy+18,cx-28+i*28,cy+40],fill=(255,120,40))
    elif kind=='fort':
        d.rectangle([cx-55,cy-28,cx+55,cy+42],fill=(215,190,150),outline=(80,60,40),width=3)
        for i in range(5): d.rectangle([cx-55+i*24,cy-42,cx-38+i*24,cy-28],fill=(180,150,110))
        d.rectangle([cx-4,cy-70,cx+4,cy-28],fill=(90,60,30)); d.polygon([(cx+4,cy-70),(cx+44,cy-60),(cx+4,cy-50)],fill=(40,70,160))
    elif kind=='plane':
        d.polygon([(cx-58,cy+8),(cx+58,cy-18),(cx+30,cy+16),(cx-20,cy+26)],fill=(235,240,245),outline=(40,60,90)); d.polygon([(cx-8,cy),(cx+18,cy-38),(cx+34,cy-4)],fill=(90,140,190))
        d.line([x+10,y+h-12,x+w-10,y+h-12],fill=(80,190,220),width=5)
    elif kind=='fire':
        for i in range(6): d.polygon([(cx-55+i*20,cy+42),(cx-42+i*20,cy-30-((i*13)%28)),(cx-28+i*20,cy+42)],fill=(240,90+i*18,25))
        d.rectangle([cx-58,cy+34,cx+58,cy+48],fill=(45,45,55))
    elif kind=='mine':
        d.polygon([(x+12,y+h),(cx,y+16),(x+w-12,y+h)],fill=(105,82,62)); d.ellipse([cx-24,cy+4,cx+24,cy+52],fill=(25,20,18)); d.line([cx,cy-8,cx,cy+20],fill=(255,210,90),width=4)
    elif kind=='coin':
        d.ellipse([cx-38,cy-38,cx+38,cy+38],fill=(245,170,35),outline=(160,100,10),width=4); T(cx,cy-20,'B',f('sans',38,True),(120,70,0),anchor='ma')
        d.line([x+12,y+22,cx-10,y+42,cx+22,y+30,x+w-14,y+h-16],fill=(200,40,40),width=4)
    elif kind=='power':
        d.line([cx,cy-52,cx-38,cy+48],fill=(35,35,45),width=5); d.line([cx,cy-52,cx+38,cy+48],fill=(35,35,45),width=5); d.line([cx-46,cy-34,cx+46,cy-34],fill=(35,35,45),width=4); d.line([cx-34,cy-8,cx+34,cy-8],fill=(35,35,45),width=4)
        d.polygon([(cx+14,cy-46),(cx-4,cy-4),(cx+10,cy-4),(cx-12,cy+34),(cx+22,cy-12),(cx+7,cy-12)],fill=(255,210,40))
    elif kind=='ship':
        d.polygon([(cx-62,cy+18),(cx+62,cy+18),(cx+42,cy+44),(cx-42,cy+44)],fill=(55,70,90)); d.rectangle([cx-30,cy-16,cx+28,cy+18],fill=(200,80,50)); d.line([x+8,y+h-10,x+w-8,y+h-10],fill=(70,170,210),width=6)
    elif kind=='podium':
        d.rectangle([cx-46,cy+2,cx+46,cy+48],fill=(90,60,40)); d.ellipse([cx-20,cy-48,cx+20,cy-8],fill=(240,200,160)); d.rectangle([cx-26,cy-10,cx+26,cy+8],fill=(40,60,120))
    elif kind=='forum':
        for i in range(4): d.rectangle([cx-56+i*32,cy-26,cx-40+i*32,cy+42],fill=(240,235,215))
        d.polygon([(cx-66,cy-26),(cx,cy-56),(cx+66,cy-26)],fill=(240,235,215)); d.rectangle([cx-66,cy+42,cx+66,cy+52],fill=(200,180,140))
    else:
        d.ellipse([cx-34,cy-34,cx+34,cy+34],fill=(255,240,200),outline=c2,width=4); T(cx,cy-16,'!',f('sans',34,True),c2,anchor='ma')
    img.paste(layer.crop((x,y,x+w,y+h)),(x,y)); d=main_d
heroes=[
 ('1','AFRICA • DEMOCRACY','CONFIRMED',(20,130,70),'vote',(35,90,120),(20,55,80),'Gambia votes: Barrow seeks a third term','1.15M voters cast marbles for 7 candidates. WHY: a rare marble-ballot test of incumbency in West Africa.','Wire reports'),
 ('2','EUROPE • WAR','CONFIRMED',(176,28,36),'missile',(35,40,75),(18,22,45),'Russian barrage hits Kyiv and Kaniv overnight','123 drones, 25 cruise missiles; 4 killed. WHY: air defence and the power grid face twin strain.','Wire reports'),
 ('3','USA • MILITARY JUSTICE','CONFIRMED',(90,60,140),'fort',(120,90,60),(80,58,38),'Fort Hood: Hasan firing squad set for 1pm CST','Scheduled — not yet carried out. First US military execution since 1961; Hasan killed 13 in 2009. WHY: a landmark, contested penalty returns.','Official schedule'),
]
y=204
for num,kick,st,c,kind,c1,c2,title,body,src in heroes:
    d.rounded_rectangle([14,y,652,y+140],9,fill=(34,46,62),outline=(230,170,60),width=2)
    scene(20,y+8,196,124,kind,c1,c2)
    d.ellipse([222,y+8,256,y+42],fill=c); T(239,y+13,num,f('sans',19,True),(255,255,255),anchor='ma')
    T(264,y+10,kick,f('sans',11,True),(255,205,90)); pill(560,y+8,st,c)
    yy=wrap(264,y+30,title,f('serif',20,True),372,(255,250,235),lh=23,maxl=2)
    wrap(264,yy+2,body,f('sans',12),372,(225,235,240),lh=15,maxl=4)
    T(264,y+120,'Source: '+src,f('sans',10,True),(190,200,210)); y+=148
# right column: map top
d.rounded_rectangle([662,204,1010,404],9,fill=(18,58,78),outline=(120,100,60),width=2)
T(676,212,'WORLD MAP — pins match story numbers',f('sans',12,True),(255,230,160))
# stylised continents
for pts in [[(690,270),(760,250),(790,300),(745,345),(705,330)],[(745,350),(780,345),(790,395),(760,400)],[(815,262),(875,252),(900,300),(850,330),(820,305)],[(840,335),(885,330),(895,380),(855,392)],[(895,255),(975,250),(990,310),(925,330),(900,300)],[(930,345),(985,340),(995,380),(945,388)]]:
    d.polygon(pts,fill=(92,165,120),outline=(200,230,200))
pins=[('1',718,318),('2',852,278),('3',722,292),('4',905,300),('5',878,292),('6',948,300),('7',918,288),('8',760,300),('9',858,288),('10',892,312),('11',912,312),('12',888,268),('13',730,306)]
for n,px,py in pins:
    d.ellipse([px-10,py-10,px+10,py+10],fill=(220,45,45),outline=(255,255,255),width=2); T(px,py-7,n,f('sans',10,True),(255,255,255),anchor='ma')
T(676,382,'Gambia 1 • Kyiv 2 • Texas 3 • Hormuz 4/11 • Fujian 6',f('sans',10),(210,235,235))
# ALSO light panel right
also=[('14','Hezbollah: Qassem protest campaign','REPORTED'),('15','China-linked hackers: Artex claim; China denies','CLAIM'),('16','Gambia method: marbles dropped in drums','CONFIRMED'),('17','Seven candidates challenge Barrow','CONFIRMED'),('18','Kaniv dam hit, traffic closed','CLAIM'),('19','Hormuz cause disputed: friendly-fire vs SAM','CLAIM'),('20','Farasan pier hit, limited damage','REPORTED'),('21','F-16 pilot rescued by drone boat','REPORTED'),('22','Reko Diq: 950+ people secured','REPORTED'),('23','Bitcoin fear: quantum / AI encryption risk','REPORTED'),('24','Doha: Araghchi, Iran-US stalemate','REPORTED'),('25','Sarov: radiation readings normal','REPORTED'),('26','Ukraine grid strikes force all-day cuts','CONFIRMED'),('27','Tankers ablaze off Fujairah, UAE','REPORTED'),('28','Bolton jailed 6 months — 4 Dec final','REPORTED'),('29','US jobs -6,000 in Nov — 4 Dec final','REPORTED'),('30','Tunisia migrants: 23 dead — 4 Dec','REPORTED'),('31','Waltz named White House press secretary','REPORTED')]
d.rounded_rectangle([662,412,1010,648],9,fill=(28,28,44),outline=(230,170,60),width=2)
T(676,418,'ALSO TODAY — numbered, sourced',f('sans',13,True),(255,205,90))
yy=440
for n,s,st in also:
    T(676,yy,n,f('sans',10,True),(255,140,120)); wrap(700,yy,s,f('sans',10),238,(240,240,235),lh=11,maxl=1); T(1002,yy,st,f('sans',7,True),(190,200,220),anchor='ra'); yy+=11.4
# 10 small cards 2 rows x5 = pictured 4-13
cards=[
 ('4','MIDDLE EAST','CLAIM','plane',(70,130,170),(40,80,110),'US F-16 down near Hormuz','Off Oman; pilot ejected, rescued by drone boat. Cause disputed.'),
 ('5','SAUDI ARABIA','REPORTED','missile',(90,70,110),(55,40,80),'Houthi missile downed over Riyadh','Third night; Farasan pier hit, limited damage.'),
 ('6','CHINA','CONFIRMED','fire',(120,60,40),(80,35,25),'Fujian tunnel truck fire kills 26','Tunnel blaze leaves 26 dead, officials confirm.'),
 ('7','PAKISTAN','REPORTED','mine',(105,82,62),(70,52,38),'Reko Diq mine attack','5 killed, ~24-30 hostages incl. foreigners; 950+ secured.'),
 ('8','MARKETS','REPORTED','coin',(45,55,85),(25,32,55),'Bitcoin below $50k','~$41-45k intraday range amid quantum/AI fears.'),
 ('9','UKRAINE','CONFIRMED','power',(60,70,95),(35,42,60),'All-day power cuts','Grid strikes force nationwide outages.'),
 ('10','QATAR','REPORTED','forum',(120,95,55),(85,65,35),'Doha Forum opens','Iran/US stalemate; Araghchi in focus.'),
 ('11','UAE • HORMUZ','REPORTED','ship',(55,95,120),(32,60,80),'Tankers hit off Fujairah','Ships hit / on fire near Hormuz strait.'),
 ('12','RUSSIA','REPORTED','fire',(95,55,75),(60,32,48),'Sarov explosion: 5 dead','Radiation reported normal; dated 4-5 Dec.'),
 ('13','USA • WHITE HOUSE','REPORTED','podium',(70,85,130),(42,52,85),'Waltz named press secretary','Named White House press secretary.'),
]
for i,(num,kick,st,kind,c1,c2,title,body) in enumerate(cards):
    cx=14+(i%5)*200; cy=656+(i//5)*138
    d.rounded_rectangle([cx,cy,cx+192,cy+130],8,fill=(40,38,58),outline=(120,150,190),width=2)
    scene(cx+6,cy+6,180,52,kind,c1,c2)
    d.ellipse([cx+8,cy+62,cx+32,cy+86],fill=(176,28,36)); T(cx+20,cy+65,num,f('sans',11,True),(255,255,255),anchor='ma')
    T(cx+36,cy+63,kick,f('sans',9,True),(255,205,90)); T(cx+186,cy+64,st,f('sans',7,True),(200,210,225),anchor='ra')
    yy=wrap(cx+8,cy+79,title,f('sans',12,True),176,(255,250,235),lh=13,maxl=2)
    wrap(cx+8,yy,body,f('sans',10),176,(225,232,240),lh=11,maxl=3)
# footer date check
d.rectangle([0,940,W,1024],fill=(8,48,58))
T(16,948,'DATE CHECK: Bolton, US jobs and Tunisia are 4 Dec finals — kept out of the leads. Hormuz cause + Kaniv dam remain CLAIM.',f('sans',12,True),(255,230,160))
T(16,970,'Fort Hood execution is SCHEDULED for 1pm CST, not reported as carried out. Bitcoin shown as a reported ~$41-45k range, not one fixed price.',f('sans',12),(220,240,240))
T(16,992,'Legend: CONFIRMED = verified  •  REPORTED = attributed reports  •  CLAIM = disputed / unverified  •  31 stories, 13 pictured  •  Sources: wire + official reports',f('sans',11),(190,220,220))
os.makedirs(os.path.dirname(os.path.abspath(__file__)),exist_ok=True)
img.save(os.path.join(os.path.dirname(os.path.abspath(__file__)),'entry.png'))
print('saved entry.png 1024x1024, 31 stories, 13 pictured')
