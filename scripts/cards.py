"""Redraw the intro, buttons, skills and score panels. Run by hand after editing."""
import re

from pixels import *

# These include private repositories, so the daily job can't refresh them.
SHARE = dict(commits=87, reviews=5, issues=5, prs=3)  # percent, past year
ROWS = [('Commits', 287), ('Repos', 35), ('Team repos', 15), ('Solved on CF', '800+')]

ICON=dict(
Java=('''
...w..w.....
....w..w....
...w..w.....
............
wwwwwwwww...
wwwwwwwwwww.
wwwwwwwww.w.
wwwwwwwwwww.
wwwwwwwww...
.wwwwwww....
............
wwwwwwwwww..'''),Python='''
...bbbbbb...
..bbwbbbbb..
..bbbbbbbb..
......bbbb..
.bbbbbbbbb.w
bbbbbbbbb.ww
bbb.wwwwwwww
bb.wwwwwwwww
.b.wwww.....
...wwwwwwww.
...wwwwwbww.
....wwwwww..''',Angular='''
.....ww.....
...wwwwww...
.wwwwwwwwww.
.wwww..wwww.
.wwww..wwww.
.www....www.
.www.ww.www.
.ww......ww.
.ww.wwww.ww.
..wwwwwwww..
...wwwwww...
.....ww.....''',Spring='''
..........w.
.........ww.
....wwwwwww.
..wwwwwwwww.
.wwwwwwww.w.
.wwwwwww.ww.
wwwwwww.www.
wwwwww.wwww.
wwww..wwww..
.w..wwwww...
..wwwww.....
.w..........''',PostgreSQL='''
...wwwww....
..wwwwwwww..
.wwwwwwwwww.
.wwwwwww.ww.
.wwwwwwwwww.
.wwwwwwwwwww
.wwwwwww..ww
.wwwwwww..ww
.ww.ww....ww
.ww.ww....w.
.ww.ww..www.
.ww.ww......''',MySQL='''
...wwwwww...
.wwwwwwwwww.
.wwwwwwwwww.
...wwwwww...
.ww......ww.
.wwwwwwwwww.
...wwwwww...
.ww......ww.
.wwwwwwwwww.
.wwwwwwwwww.
...wwwwww...''',React='''
...ww..ww...
..w..ww..w..
..w..ww..w..
.wwwwwwwwww.
w..w....w..w
w..w.ww.w..w
w..w.ww.w..w
w..w....w..w
.wwwwwwwwww.
..w..ww..w..
..w..ww..w..
...ww..ww...''',Node='''
.....ww.....
...wwwwww...
.wwwwwwwwww.
wwwwwwwwwwww
ww.wwwww.www
ww..wwww.www
ww.w.www.www
ww.ww.ww.www
ww.www.w.www
.w.wwww..ww.
...wwwwww...
.....ww.....''',Git='''
..ww........
.wwww.......
.wwww...ww..
..ww...wwww.
..ww...wwww.
..ww....ww..
..ww...ww...
..wwwwww....
..wwww......
.wwww.......
.wwww.......
..ww........''')
ABOUT=["Hi, I'm Ahmed. I study computer and systems engineering at Alexandria University.","I build full-stack web apps, mostly with Java, Spring Boot and Angular. What I like most is the system design and the algorithms behind them."]
def about():
    z=8;x0,y0=30,32
    art=['..rrrrrrrrrrrrrr..','.ryyyyyyyyyyyyyyr.','.ryyyyyyyyyyyyyyr.','.rrrrrrrrrrrrrrrr.']+['.rkkkkkkkkkkkkkkr.']*10+['.rrrrrrrrrrrrrrrr.','dddddddddddddddddd','dddddddddddddddddd','drrrrrrrrrrrrrrrrd']+['.rrrrrrrrrrrrrrrr.']*2+['.rrrrrkkkkkkrrrrr.']*3+['.rrrrrrrrrrrrrrrr.']*2+['.dddddddddddddddd.']
    b=bmp(x0,y0,'\n'.join(art),z,dict(r='#c8372d',y=YEL,k='#0b0f0c',d='#7d1f19'))+px(x0+72,y0+11,'CODE',2,'#141414','middle')
    b+=R(x0+36,y0+108,5,16,CREAM)+R(x0+31,y0+102,14,12,RED)+R(x0+84,y0+122,12,6,YEL)+R(x0+104,y0+122,12,6,GREEN)
    # code types itself on the cabinet screen
    for i,(ind,w,c) in enumerate([(0,52,'#6db3f2'),(12,64,CREAM),(24,48,GREEN),(24,60,YEL),(12,30,CREAM),(0,20,'#6db3f2')]):
        a=.06+i*.12;b+=f'<rect x="{x0+24+ind}" y="{y0+38+i*11}" width="{w}" height="5" fill="{c}"><animate attributeName="width" values="0;0;{w};{w}" keyTimes="0;{a:.2f};{a+.1:.2f};1" dur="7s" repeatCount="indefinite"/></rect>'
    b=f'<g transform="translate(4 -4) scale(.8)">{b}</g>'
    y=26
    for p in ABOUT:
        line=''
        for w in p.split()+[None]:
            if w is None or wid((line+' '+w).strip(),2.3)>664:
                b+=px(176,y,line,2.3,CREAM);y+=25;line=w or ''
            else:line=(line+' '+w).strip()
        y+=9
    cup='.yyyyyyyyy.\nyyyyyyyyyyy\ny.yyyyyyy.y\ny.yyyyyyy.y\nyyyyyyyyyyy\n..yyyyyyy..\n...yyyyy...\n....yyy....\n....yyy....\n..yyyyyyy..\n..yyyyyyy..'
    b+=bmp(176,y,cup,1.7,dict(y=YEL))+px(202,y+2,'ECPC finalist',1.9,YEL)
    panel('about',860,max(y+44,196),' '.join(ABOUT)+' ECPC finalist.',b)
def skills():
    b=''
    for i,(n,c,d) in enumerate([('Java','#ee7d2b','#b05514'),('TypeScript','#3b86e0','#2360ab'),('Python','#f5c431','#b98d12')]):
        x,y,w=24+i*275,20,262
        b+=R(x,y,w,118,d)+R(x,y,w,112,c)+''.join(R(x+14+k*11,y+7,5,8,d)+R(x+w-19-k*11,y+7,5,8,d) for k in range(4))+R(x+14,y+21,w-28,62,BG)
        b+=px(x+w/2,y+33,'TS',5.5,CREAM,'middle') if n=='TypeScript' else bmp(x+w/2-27,y+25,ICON[n],4.5,dict(w=CREAM if n=='Java' else YEL,b='#4b9be0'))
        b+=px(x+w/2,y+90,n,2.2,'#fff' if n=='TypeScript' else '#141414','middle')
    w=(812-5*10)/6
    for i,(n,c,d) in enumerate([('JS','#e9d44d','#a89527'),('SQL','#e06aa8','#a53f76'),('HTML','#e4552d','#a83515'),('CSS','#7a55c7','#553690'),('C','#7f8b99','#58626e'),('C++','#5c6bc0','#3d4a94')]):
        x=round(24+i*(w+10),1);W=round(w,1);b+=R(x,150,W,42,d)+R(x,150,W,38,c)+R(x+6,156,round(W-12,1),26,BG)+px(x+w/2,161.5,n,2.2,CREAM,'middle')
    row=[('Angular','#d6304f'),('React','#2a7f97'),('Spring Boot','#4f9e3a'),('Node.js','#5a8f3c'),('PostgreSQL','#336791'),('MySQL','#2f8fa8'),('Git','#de5236')]
    z=1.6;need=[28+wid(n,z) for n,_ in row];pad=(812-6*8-sum(need))/7;x=24
    for (n,c),q in zip(row,need):
        q+=pad;b+=R(round(x,1),204,round(q,1),28,CELL)+R(round(x,1),204,28,28,c)+bmp(round(x+3.2,1),207.2,ICON[re.split('[ .]',n)[0]],1.8,dict(w='#fff'))+px(round(x+28+pad/2,1),212.5,n,z,CREAM);x+=q+8
    panel('skills',860,252,'Languages: Java, TypeScript, Python, JavaScript, SQL, HTML, CSS, C, C++. Tools: Angular, React, Spring Boot, Node.js, PostgreSQL, MySQL, Git',b)
def stats():
    cx,cy,arm,h=222,126,62,23;b=''
    cross=lambda g,c:f'<path fill="{c}" d="M{cx-h-g} {cy-arm-g}h{2*(h+g)}v{arm-h}h{arm-h}v{2*(h+g)}h-{arm-h}v{arm-h}h-{2*(h+g)}v-{arm-h}h-{arm-h}v-{2*(h+g)}h{arm-h}z"/>'
    b+=cross(4,'#3a3a3a')+cross(0,'#2b2b2b');m=max(SHARE.values());ln=arm-9;v={k:s/m*ln for k,s in SHARE.items()}
    b+=R(cx-ln,cy-1.5,2*ln,3,GREEN)+R(cx-1.5,cy-ln,3,2*ln,GREEN)
    pts=[(cx-v['commits'],cy),(cx,cy-v['reviews']),(cx+v['issues'],cy),(cx,cy+v['prs'])]
    b+=f'<path fill="{GREEN}" fill-opacity=".55" stroke="{GREEN}" stroke-width="3" d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)+'z"/>'
    for x,y in pts:b+=R(round(x-4,1),round(y-4,1),8,8,GREEN)+R(round(x-2,1),round(y-2,1),4,4,'#fff')
    for x,y,k,l in[(cx,cy-arm-48,'reviews','Code review'),(cx,cy+arm+11,'prs','Pull requests'),(104,cy-18,'commits','Commits'),(332,cy-18,'issues','Issues')]:b+=px(x,y,f'{SHARE[k]}%',2.2,CREAM,'middle')+px(x,y+20,l,1.8,DIM,'middle')
    b+=px(470,26,'High scores',3,YEL)
    for i,(l,v) in enumerate(ROWS):
        y=74+i*42;b+=px(470,y,l,2.2,CREAM)+px(832,y,str(v),2.2,GREEN,'end');a=470+wid(l,2.2)+10;e=832-wid(str(v),2.2)-10
        b+=''.join(R(round(q,1),y+13,2,2,'#4a4a4a') for q in range(int(a),int(e),9))
    panel('stats',860,250,'This year: '+', '.join(f'{SHARE[k]}% {l}' for k,l in(('commits','commits'),('reviews','code review'),('prs','pull requests'),('issues','issues')))+'. '+', '.join(f'{l} {v}' for l,v in ROWS),b)
def button():
    li='ww........\nww........\n..........\nww.wwwwww.\nww.wwwwwww\nww.ww...ww\nww.ww...ww\nww.ww...ww\nww.ww...ww\nww.ww...ww'
    panel('linkedin',300,72,'LinkedIn',R(0,8,300,64,'#07468a','rx="8"')+R(0,0,300,63,'#0a66c2','rx="8"')+R(18,11,42,42,'#fff')+bmp(24,17,li,3,dict(w='#0a66c2'))+px(90,20,'LinkedIn',3.5,'#fff'),False)


def tag():
    """Small link that sits under the score table."""
    w = 24 + wid('Codeforces', 1.6) + 10 + 14 + 12
    b = R(0, 0, w, 30, BG, 'rx="6"') + px(12, 9, 'Codeforces', 1.6, DIM)
    b += bmp(w - 23, 9, '..wwwww\n.....ww\n....w.w\n...w..w\n..w...w\n.w.....\nw......', 1.6, dict(w=DIM))
    panel('cf-tag', round(w), 30, 'Codeforces', b, False)
    print('tag width', w)


about()
button()
skills()
stats()
tag()
