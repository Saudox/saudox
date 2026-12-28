"""Redraw the project menu with python3 scripts/projects.py."""
from pixels import BG, CREAM, GREEN, RED, YEL, bmp, panel, px, R, wid

BLUE = "#71b7ff"
MAIL = """
................
............rrr.
..wwwwwwwwwrrrrr
..wbbbbbbbwrrrrr
..bwwbbbbbwrrrrr
..bbbwwbbbbwrrr.
..bbbbbwwbbbbbw.
..bbbbwbbwbbbbw.
..bbbwwbbwwbbbw.
..bbwwbbbbwwbbw.
..bwwbbbbbbwwbw.
..wwwwwwwwwwwww.
..ddddddddddddd.
................
................
................"""
PIPELINE = """
................
...ggg....ggg...
..ggggg..ggggg..
..gg.gg..gg.gg..
..ggggg..ggggg..
...ggg....ggg...
...............w
.yyy..bbb..rrr.w
.yyy..bbb..rrr.w
.yyy..bbb..rrr.w
...............w
.wwwwwwwwwwwwww.
w..w..w..w..w..w
.wwwwwwwwwwwwww.
................
................"""
RECORD = """
.....wwwwww.....
...ww......ww...
..w...dd.....w..
.w..dd........w.
.w.d..........w.
w.d...yyyy.....w
w.d..yyyyyy....w
w....yy..yy....w
w....yy..yy....w
w....yyyyyy..d.w
w.....yyyy...d.w
.w..........d.w.
.w........dd..w.
..w.....dd...w..
...ww......ww...
.....wwwwww....."""
GRID = """
................
.wwww.wwww.rrrr.
.w..w.w..w.rrrr.
.w..w.w..w.rrrr.
.wwww.wwww.rrrr.
................
.wwww.rrrr.wwww.
.w..w.rrrr.w..w.
.w..w.rrrr.w..w.
.wwww.rrrr.wwww.
................
.rrrr.wwww.wwww.
.rrrr.w..w.w..w.
.rrrr.w..w.w..w.
.rrrr.wwww.wwww.
................"""

ARCHIVE = """
..wwwwwwwwwww...
..wyyyywyyyyww..
..wyyywyyyywyww.
..wyyyywyyywwww.
..wyyywyyyyyyyw.
..wyyyywyyyyyyw.
..wyyywyyyyyyyw.
..wyyyywyyyyyyw.
..wyywwwwyyyyyw.
..wyywyywyyyyyw.
..wyywwwwyyyyyw.
..wyyyyyyyyyyyw.
..wyyyyyyyyyyyw.
..wwwwwwwwwwwww.
................
................"""
TREE = """
......gggg......
......gggg......
......gggg......
.......ww.......
...wwwwwwwwww...
...w........w...
..rrr......ggg..
..rrr......ggg..
..rrr......ggg..
...w........w...
.wwwww....wwwww.
.w...w....w...w.
ggg.ggg..rrr.rrr
ggg.ggg..rrr.rrr
ggg.ggg..rrr.rrr
................"""


BARS = """
................
.............bb.
.............bb.
..........bb.bb.
..........bb.bb.
..........bb.bb.
.......yy.bb.bb.
.......yy.bb.bb.
....bb.yy.bb.bb.
....bb.yy.bb.bb.
.bb.bb.yy.bb.bb.
.bb.bb.yy.bb.bb.
.bb.bb.yy.bb.bb.
................
.wwwwwwwwwwwwww.
................"""
GRAPH = """
..........rrr...
..........rrr...
.........wrrrw..
........w.w...w.
..yyy..w..w..ggg
..yyyww...w..ggg
..yyy.....w.wggg
...w.w....ww..w.
...w..w..rrr..w.
...w...w.rrr..w.
..rrr...wrrr..w.
..rrr..ww..w..w.
..rrrww.....wyyy
.............yyy
.............yyy
................"""


FOUR = """
................
.bbbbbbbbbbbbbb.
.b............b.
.b............b.
.b....yy......b.
.b....yy......b.
.b....rr.yy...b.
.b....rr.yy...b.
.b.rr.yy.rr...b.
.b.rr.yy.rr...b.
.b.yy.rr.yy.rrb.
.b.yy.rr.yy.rrb.
.bbbbbbbbbbbbbb.
..bb........bb..
.bbbb......bbbb.
................"""


FOX = """
................
..kk........kk..
..kok......kok..
..kwokkkkkkowk..
..kdwooooowodk..
..kdoooooooodk..
.koooaaaaaooook.
.kooooooooooook.
.kookkoooookkok.
kwwokkowwokkowwk
.kwwwwwaawwwwwk.
..kwwwwkkwwwwk..
...kkwwwwwwkk...
.....kkkkkk.....
................
................"""


def responsive(full, small, breakpoint):
    return (f'<style>.small{{display:none}}@media(max-width:{breakpoint}px){{'
            '.full{display:none}.small{display:inline}}</style>'
            f'<g class="full">{full}</g><g class="small">{small}</g>')


def teaser():
    # Small standalone link to the public handheld teaser.
    radar = """
......rrrrr......
....rr.....rr....
...r.........r...
..r.....w.....r..
.r......w..ww..r.
.r........ww...r.
r....rr..ww.....r
r....rr.ww......r
r..ww..www..ww..r
r.......w.......r
r...............r
.r.........rr..r.
.r......w..rr..r.
..r.....w.....r..
...r.........r...
....rr.....rr....
......rrrrr......"""
    mark = bmp(22, 10, radar, 2.8, dict(r=RED, w=CREAM))
    body = mark + px(91, 22, "SPAWN", 3.4, RED)
    body += px(222, 25, "Signal Unknown", 2.4, CREAM)
    body += "".join(R(438 + i * 10, 32, 4, 4, "#454546") for i in range(26))
    body += R(726, 16, 112, 37, RED) + px(782, 27, "TEASER", 2.1, BG, "middle")
    compact = mark + px(95, 19, "SPAWN", 4.4, RED) + px(825, 20, "TEASER", 4.1, CREAM, "end")
    panel("spawn", 860, 68, "Spawn · Signal Unknown · Interactive teaser", responsive(body, compact, 620))


def card(name, title, lines, icon, action, color, team=False):
    """The name opens the repository. The adjacent button opens the demo."""
    art = bmp(10, 21, icon, 3, dict(w=CREAM, r=RED, b=BLUE, g=GREEN, y=YEL, d="#66666a", k="#382333", o="#ff8137", a="#ffc75c"))
    short = {"genre": "Music NN", "trees": "BST / RBT", "sudoku": "Sudoku",
             "sorting": "Sorting", "graph": "Graphs", "seek": "Hide+Seek"}.get(name, title)
    compact = art + px(68, 29, short, 4.3, color)
    art += px(68, 12, title, 2.4, color)
    if team:
        x = 68 + wid(title, 2.4) + 10
        assert x + 50 <= 325
        art += R(x, 11, 50, 19, "#353535") + px(x + 25, 15, "TEAM", 1.5, CREAM, "middle")
    for i, line in enumerate(lines):
        assert wid(line, 2) <= 252, line
        art += px(68, 39 + i * 21, line, 2, CREAM)
    label = title + (". Team project. " if team else ". ") + " ".join(lines)
    panel(name, 327, 90, label, responsive(art, compact, 240))

    button = R(4, 29, 86, 41, "#424242") + R(4, 24, 86, 41, color)
    button += px(47, 37, action, 1.9, BG, "middle")
    arrow = R(8, 13, 81, 64, color)
    arrow += bmp(31, 24, "..k....\n..kk...\n..kkk..\nkkkkkk.\n..kkk..\n..kk...\n..k....", 6, {"k": BG})
    panel(name + "-link", 99, 90, action, responsive(button, arrow, 73))


if __name__ == "__main__":
    card("jaryn", "Jaryn Mail", ["I added date search", "and saved filters."], MAIL, "VIDEO", BLUE, True)
    card("pipeline", "Pipelines", ["I built the threaded", "simulator and replay."], PIPELINE, "GALLERY", GREEN, True)
    card("genre", "Music genre", ["NumPy and PyTorch", "agreed on 150 clips."], RECORD, "RESULTS", YEL, True)
    card("sudoku", "Sudoku solver", ["Follow every guess", "and deduction."], GRID, "PLAY", RED)
    card("huffman", "Huffman", ["Turn text into a", "downloadable archive."], ARCHIVE, "TRY IT", YEL)
    card("trees", "BST vs. red-black", ["Compare heights for", "100,000 inserts."], TREE, "CHARTS", GREEN)

    card("sorting", "Sorting replay", ["Step through six", "sorts on one array."], BARS, "REPLAY", BLUE)
    card("graph", "Graph benchmarks", ["Compare MSTs and", "shortest paths."], GRAPH, "CHARTS", RED)
    card("connect4", "Connect 4", ["Play all 42 moves", "against a minimax AI."], FOUR, "PLAY", RED)
    card("seek", "Hide & Seek", ["Hide as the fox or", "seek as the owl."], FOX, "PLAY", GREEN, True)
    teaser()
