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

# Each row has two links. Keep the project and the action the same height.
def row(name, title, lines, icon, action, color, team=True):
    art = bmp(24, 20, icon, 5, dict(w=CREAM, r=RED, b=BLUE, g=GREEN, y=YEL, d="#66666a"))
    art += px(130, 18, title, 3, color)
    if team:
        x = 130 + wid(title, 3) + 20
        art += R(x, 17, 68, 24, "#353535") + px(x + 34, 22, "TEAM", 2, CREAM, "middle")
    for i, line in enumerate(lines):
        assert wid(line, 2.35) <= 532
        art += px(130, 54 + i * 26, line, 2.35, CREAM)
    label = title + ". " + " ".join(lines)
    panel(name, 672, 120, label, art)

    button = R(10, 36, 154, 58, "#424242") + R(10, 30, 154, 57, color)
    button += px(87, 49, action, 2.6, BG, "middle")
    panel(name + "-link", 188, 120, action, button)


if __name__ == "__main__":
    row("jaryn", "Jaryn Mail",
        ["I added date range search and a way", "to turn a search into a mail filter."],
        MAIL, "VIDEO", BLUE)
    row("pipeline", "Producer / Consumer",
        ["I built the threaded simulation and", "added replay from saved snapshots."],
        PIPELINE, "GALLERY", GREEN)
    row("genre", "Music genre classifier",
        ["We wrote backprop in NumPy. PyTorch", "made the same 39 mistakes we did."],
        RECORD, "RESULTS", YEL)
    row("sudoku", "Sudoku solver",
        ["Step through each deduction and see", "where the solver has to guess."],
        GRID, "PLAY", RED, team=False)
