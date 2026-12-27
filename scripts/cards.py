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
    z=8;x0,y0=30,48
    art=['..rrrrrrrrrrrrrr..','.ryyyyyyyyyyyyyyr.','.ryyyyyyyyyyyyyyr.','.rrrrrrrrrrrrrrrr.']+['.rkkkkkkkkkkkkkkr.']*10+['.rrrrrrrrrrrrrrrr.','dddddddddddddddddd','dddddddddddddddddd','drrrrrrrrrrrrrrrrd']+['.rrrrrrrrrrrrrrrr.']*2+['.rrrrrkkkkkkrrrrr.']*3+['.rrrrrrrrrrrrrrrr.']*2+['.dddddddddddddddd.']
    b=bmp(x0,y0,'\n'.join(art),z,dict(r='#c8372d',y=YEL,k='#0b0f0c',d='#7d1f19'))+px(x0+72,y0+11,'CODE',2,'#141414','middle')
    b+=R(x0+36,y0+108,5,16,CREAM)+R(x0+31,y0+102,14,12,RED)+R(x0+84,y0+122,12,6,YEL)+R(x0+104,y0+122,12,6,GREEN)
    # code types itself on the cabinet screen
    for i,(ind,w,c) in enumerate([(0,52,'#6db3f2'),(12,64,CREAM),(24,48,GREEN),(24,60,YEL),(12,30,CREAM),(0,20,'#6db3f2')]):
        a=.06+i*.12;b+=f'<rect x="{x0+24+ind}" y="{y0+38+i*11}" width="{w}" height="5" fill="{c}"><animate attributeName="width" values="0;0;{w};{w}" keyTimes="0;{a:.2f};{a+.1:.2f};1" dur="7s" repeatCount="indefinite"/></rect>'
    y=32
    for p in ABOUT:
        line=''
        for w in p.split()+[None]:
            if w is None or wid((line+' '+w).strip(),3)>632:
                b+=px(204,y,line,3,CREAM);y+=32;line=w or ''
            else:line=(line+' '+w).strip()
        y+=9
    cup='.yyyyyyyyy.\nyyyyyyyyyyy\ny.yyyyyyy.y\ny.yyyyyyy.y\nyyyyyyyyyyy\n..yyyyyyy..\n...yyyyy...\n....yyy....\n....yyy....\n..yyyyyyy..\n..yyyyyyy..'
    b+=bmp(204,y+1,cup,2,dict(y=YEL))+px(236,y+2,'ECPC finalist',2.5,YEL);print('about text ends',y+22)
    panel('about',860,y+48,' '.join(ABOUT)+' ECPC finalist.',b)
def skills():
    b=''
    for i,(n,c,s) in enumerate([('Java','#ee7d2b','#b05514'),('TypeScript','#3b86e0','#2360ab'),('Python','#f5c431','#b98d12')]):
        w=262;x=24+i*275;y=24;b+=R(x,y,w,180,s)+R(x,y,w,172,c)+''.join(R(x+16+k*14,y+10,7,12,s)+R(x+w-23-k*14,y+10,7,12,s) for k in range(4))+R(x+16,y+34,w-32,94,BG)
        b+=px(x+w/2,y+53,'TS',8,CREAM,'middle') if n=='TypeScript' else bmp(x+w/2-42,y+39,ICON[n],7,dict(w=CREAM if n=='Java' else YEL,b='#4b9be0'))
        b+=px(x+w/2,y+139,n,3,'#fff' if n=='TypeScript' else '#141414','middle')
    w=(812-5*10)/6
    for i,(n,c,d) in enumerate([('JS','#e9d44d','#a89527'),('SQL','#e06aa8','#a53f76'),('HTML','#e4552d','#a83515'),('CSS','#7a55c7','#553690'),('C','#7f8b99','#58626e'),('C++','#5c6bc0','#3d4a94')]):
        x=round(24+i*(w+10),1);W=round(w,1);b+=R(x,218,W,70,d)+R(x,218,W,64,c)+R(x+9,227,round(W-18,1),46,BG)+px(x+w/2,238,n,3.5,CREAM,'middle')
    y=306
    for row in([('Angular','#d6304f'),('React','#2a7f97'),('Spring Boot','#4f9e3a'),('Node.js','#5a8f3c')],[('PostgreSQL','#336791'),('MySQL','#2f8fa8'),('Git','#de5236')]):
        need=[44+24+wid(n,2.5) for n,_ in row];pad=(812-10*(len(row)-1)-sum(need))/len(row);x=24
        for (n,c),q in zip(row,need):
            q+=pad;b+=R(round(x,1),y,round(q,1),44,CELL)+R(round(x,1),y,44,44,c)+bmp(round(x+4,1),y+4,ICON[re.split('[ .]',n)[0]],3,dict(w='#fff'))+px(round(x+56,1),y+13,n,2.5,CREAM);x+=q+10
        y+=54
    panel('skills',860,y+14,'Languages: Java, TypeScript, Python, JavaScript, SQL, HTML, CSS, C, C++. Tools: Angular, React, Spring Boot, Node.js, PostgreSQL, MySQL, Git',b)

def stats():
    cx,cy,arm,h=222,184,88,32;b=''
    cross=lambda g,c:f'<path fill="{c}" d="M{cx-h-g} {cy-arm-g}h{2*(h+g)}v{arm-h}h{arm-h}v{2*(h+g)}h-{arm-h}v{arm-h}h-{2*(h+g)}v-{arm-h}h-{arm-h}v-{2*(h+g)}h{arm-h}z"/>'
    b+=cross(6,'#3a3a3a')+cross(0,'#2b2b2b');m=max(SHARE.values());ln=arm-12;v={k:s/m*ln for k,s in SHARE.items()}
    b+=R(cx-ln,cy-2,2*ln,4,GREEN)+R(cx-2,cy-ln,4,2*ln,GREEN)
    pts=[(cx-v['commits'],cy),(cx,cy-v['reviews']),(cx+v['issues'],cy),(cx,cy+v['prs'])]
    b+=f'<path fill="{GREEN}" fill-opacity=".55" stroke="{GREEN}" stroke-width="4" d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)+'z"/>'
    for x,y in pts:b+=R(round(x-5,1),round(y-5,1),10,10,GREEN)+R(round(x-2.5,1),round(y-2.5,1),5,5,'#fff')
    for x,y,k,l in[(cx,cy-arm-68,'reviews','Code review'),(cx,cy+arm+14,'prs','Pull requests'),(66,cy-26,'commits','Commits'),(372,cy-26,'issues','Issues')]:b+=px(x,y,f'{SHARE[k]}%',3,CREAM,'middle')+px(x,y+28,l,2.5,DIM,'middle')
    b+=px(470,34,'High scores',4,YEL)
    for i,(l,v) in enumerate(ROWS):
        y=100+i*56;b+=px(470,y,l,3,CREAM)+px(832,y,str(v),3,GREEN,'end');a=470+wid(l,3)+12;e=832-wid(str(v),3)-12
        b+=''.join(R(round(q,1),y+18,3,3,'#4a4a4a') for q in range(int(a),int(e),12))
    panel('stats',860,350,'This year: '+', '.join(f'{SHARE[k]}% {l}' for k,l in(('commits','commits'),('reviews','code review'),('prs','pull requests'),('issues','issues')))+'. '+', '.join(f'{l} {v}' for l,v in ROWS),b)
def button():
    li='ww........\nww........\n..........\nww.wwwwww.\nww.wwwwwww\nww.ww...ww\nww.ww...ww\nww.ww...ww\nww.ww...ww\nww.ww...ww'
    panel('linkedin',300,72,'LinkedIn',R(0,8,300,64,'#07468a','rx="8"')+R(0,0,300,63,'#0a66c2','rx="8"')+R(18,11,42,42,'#fff')+bmp(24,17,li,3,dict(w='#0a66c2'))+px(82,19,'LinkedIn',4,'#fff'),False)


def tag():
    """Small link that sits under the score table."""
    w = 24 + wid('Codeforces', 2) + 10 + 14 + 12
    b = R(0, 0, w, 36, BG, 'rx="8"') + px(14, 11, 'Codeforces', 2, DIM)
    b += bmp(w - 26, 11, '..wwwww\n.....ww\n....w.w\n...w..w\n..w...w\n.w.....\nw......', 2, dict(w=DIM))
    panel('codeforces', w, 36, 'Codeforces', b, False)
    print('tag width', w)


about()
button()
skills()
stats()
tag()
