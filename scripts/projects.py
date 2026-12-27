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


def card(name, title, lines, icon, action, color, team=False):
    """The name opens the repository. The adjacent button opens the demo."""
    art = bmp(10, 21, icon, 3, dict(w=CREAM, r=RED, b=BLUE, g=GREEN, y=YEL, d="#66666a"))
    art += px(68, 12, title, 2.4, color)
    if team:
        x = 68 + wid(title, 2.4) + 10
        assert x + 50 <= 325
        art += R(x, 11, 50, 19, "#353535") + px(x + 25, 15, "TEAM", 1.5, CREAM, "middle")
    for i, line in enumerate(lines):
        assert wid(line, 2) <= 252, line
        art += px(68, 39 + i * 21, line, 2, CREAM)
    label = title + (". Team project. " if team else ". ") + " ".join(lines)
    panel(name, 327, 90, label, art)

    button = R(4, 29, 86, 41, "#424242") + R(4, 24, 86, 41, color)
    button += px(47, 37, action, 1.9, BG, "middle")
    panel(name + "-link", 99, 90, action, button)


if __name__ == "__main__":
    card("jaryn", "Jaryn Mail", ["I added date search", "and saved filters."], MAIL, "VIDEO", BLUE, True)
    card("pipeline", "Pipelines", ["I built the threaded", "simulator and replay."], PIPELINE, "GALLERY", GREEN, True)
    card("genre", "Music genre", ["NumPy and PyTorch", "agreed on 150 clips."], RECORD, "RESULTS", YEL, True)
    card("sudoku", "Sudoku solver", ["Follow every guess", "and deduction."], GRID, "PLAY", RED)
    card("huffman", "Huffman", ["Turn text into a", "downloadable archive."], ARCHIVE, "TRY IT", YEL)
    card("trees", "BST vs. red-black", ["Compare heights for", "100,000 inserts."], TREE, "CHARTS", GREEN)
