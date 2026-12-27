"""Pixel font and drawing helpers shared by the profile panels."""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
BG,CELL,CREAM,DIM,GREEN,YEL,RED='#141414','#262626','#f4f1e8','#9b978c','#46c46e','#ffcf3f','#ff5a4f'
# ---------- pixel font: 5x7, stored as columns, low bit on top
G={}
rows=dict(A='0E11111F111111',B='1E11111E11111E',C='0E11101010110E',D='1E11111111111E',E='1F10101E10101F',F='1F10101E101010',G='0E11101711110F',H='1111111F111111',I='0E04040404040E',L='1010101010101F',M='111B1515111111',N='11191513111111',O='0E11111111110E',P='1E11111E101010',R='1E11111E141211',S='0F10100E01011E',T='1F040404040404',U='1111111111110E',V='11111111110A04',X='11110A040A1111',Y='11110A04040404')
rows.update({'0':'0E11131519110E','1':'040C040404040E','2':'0E11010204081F','3':'1F02040201110E','4':'02060A121F0202','5':'1F101E0101110E','6':'0608101E11110E','7':'1F010204080808','8':'0E11110E11110E','9':'0E11110F01020C'})
for ch,h in rows.items():
    r=[int(h[i:i+2],16) for i in range(0,14,2)];G[ch]=[sum((r[y]>>(4-x)&1)<<y for y in range(7)) for x in range(5)]
for line in '''a 2054545478|b 7F48444438|c 3844444420|d 384444487F|e 3854545418|f 087E090102|g 0814545 43C|h 7F08040478|i 447D40|j 2040443D|k 7F102844|l 417F40|m 7C04180478|n 7C08040478|o 3844444438|p 7C14141408|q 081414187C|r 7C08040408|s 4854545420|t 043F444020|u 3C4040207C|v 1C2040201C|w 3C4030403C|x 4428102844|y 0C5050503C|z 4464544C44|J 2040413F01|K 7F08142241|Q 3E4151215E|W 7F2018207F|Z 6159494D43|. 6060|, 5030|' 0503|+ 08083E0808|% 2313086462|/ 2010080402|- 080808|: 3636|! 5F|& 3649552250'''.split('|'):
    c,h=line.split(' ',1);h=h.replace(' ','');G[c]=list(bytes.fromhex(h))
G.update(p=[0x1FC,0x44,0x44,0x44,0x38],q=[0x38,0x44,0x44,0x44,0x1FC],g=[0x138,0x144,0x144,0x144,0xFC],y=[0x13C,0x140,0x140,0x140,0xFC],j=[0x100,0x100,0xFD])
G[' ']=[0,0,0]
TEXT = .88  # overall text size; boxes and icons keep theirs


def wid(t,z): return (sum(len(G[c])+1 for c in t)-1)*z*TEXT
def px(x,y,t,z,col,a='start'):
    x-={'start':0,'middle':wid(t,z)/2,'end':wid(t,z)}[a];d=''
    y+=z*(1-TEXT)*3.5;z*=TEXT  # stay centred on the same line
    for ch in t:
        for i,col_ in enumerate(G[ch]):
            y0=0
            while y0<9:
                if col_>>y0&1:
                    e=y0
                    while e<9 and col_>>e&1:e+=1
                    d+=f'M{x+i*z:.2f} {y+y0*z:.2f}h{z:.2f}v{(e-y0)*z:.2f}h-{z:.2f}z';y0=e
                else:y0+=1
        x+=(len(G[ch])+1)*z
    return f'<path fill="{col}" d="{d}"/>'
def R(x,y,w,h,c,e=''): return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{c}" {e}/>'
def bmp(x,y,art,z,pal):
    o='';art=art.strip('\n').split('\n')
    for j,l in enumerate(art):
        i=0
        while i<len(l):
            e=i
            while e<len(l) and l[e]==l[i]:e+=1
            if l[i] in pal:o+=R(x+i*z,y+j*z,(e-i)*z,z,pal[l[i]])
            i=e
    return f'<g shape-rendering="crispEdges">{o}</g>'
def panel(n,w,h,title,b,bg=True):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img"><title>{escape(title)}</title>'+(f'<rect width="{w}" height="{h}" rx="14" fill="{BG}"/>' if bg else '')+b+'</svg>'
    open(ASSETS / f'{n}.svg','w').write(s)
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
