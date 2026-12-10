"""Graphs for problem set 3 (Part 1: problems 1-3, Part 2: problems 4-6)."""
import os
import sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import econ_style as es

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "set3")
os.makedirs(OUT, exist_ok=True)
DASH = dict(ls=(0, (4, 4)), color=es.MUTED, lw=1.2)


def cross(fname, caption, lo, hi, z0, z1, slope, y0, y1, lab0, lab1):
    """Keynesian cross zoomed on [lo, hi]."""
    X = lambda v: (v - lo) / (hi - lo) * 10
    fig, ax = es.figure("Y", "Z", size=(8, 8.4), caption=caption)
    yy = np.linspace(lo, hi - (hi - lo) * 0.03, 50)
    ax.plot(X(yy), X(yy), color=es.MUTED, lw=1.2)
    es.note(ax, X(yy[-1]) - 0.2, X(yy[-1]) + 0.1, "45°: Z = Y", es.MUTED, ha="right")
    es.line(ax, X(yy), X(z0 + slope * yy), es.TAN, label=lab0, at=-1, dx=0, dy=-0.75, ha="right")
    es.line(ax, X(yy), X(z1 + slope * yy), es.RUST, label=lab1, at=-1, dx=0, dy=-0.75, ha="right")
    ym = lo + (hi - lo) * 0.2
    es.arrow(ax, (X(ym), X(z0 + slope * ym) + 0.1), (X(ym), X(z1 + slope * ym) - 0.1), es.RUST)
    es.project(ax, X(y0), X(y0), f"{y0:g}", f"{y0:g}")
    es.project(ax, X(y1), X(y1), f"{y1:g}", f"{y1:g}")
    es.point(ax, X(y0), X(y0), "A", dx=0.25, dy=-0.55)
    es.point(ax, X(y1), X(y1), "B", dx=-0.3, dy=0.3, ha="right")
    es.save(fig, os.path.join(OUT, fname))


# ---------- 1.3: TR 125 -> 250 ----------
cross("1_3_keynesian_cross.png",
      "Fig. 1.3. TR rises from 125 to 250: Z shifts up by 0.8·125 = 100 and Y rises from 3000 to 3250.",
      2800, 3400, 1200, 1300, 0.6, 3000, 3250, "Z (TR = 125)", "Z' (TR = 250)")

# ---------- 4.2: Yf 400 -> 500 ----------
cross("4_2_keynesian_cross.png",
      "Fig. 4.2. Foreign income rises from 400 to 500: exports rise by 60, Z shifts up and Y rises "
      "from 1000 to 1120.",
      900, 1250, 500, 560, 0.5, 1000, 1120, "Z ($Y^f$ = 400)", "Z' ($Y^f$ = 500)")

# ---------- 2.3: money market (left) + IS-LM (right), t 0.25 -> 0.4 ----------
M2 = lambda m: (m - 2300) / 140
I2 = lambda i: i / 0.017
X2 = lambda y: (y - 2400) / 220
fig, (mm, il) = es.figure(["M/P", "Y"], ["i", "i"], size=(14, 7.6), ncols=2,
                          caption="Fig. 2.3. t rises to 0.4: the IS rotates (steeper) and Y falls from "
                                  "4000 to 2857; money demand falls and the CB cuts money supply from "
                                  "3504 to 2475 to keep i = 0.08.")
iv = np.linspace(0, 0.15, 30)
es.line(mm, M2(3600 - 1200 * iv), I2(iv), es.TAN, label="$M^d$", at=-1, dx=-0.15,
        dy=0.1, ha="right")
es.line(mm, M2(2571.4 - 1200 * iv), I2(iv), es.GREEN, label=r"$M^{d\prime}$", at=0,
        dx=0.15, dy=0.3)
es.line(mm, [M2(3504)] * 2, [0, 9.7], es.TAN, label="$M^s$", dx=0.15, dy=-0.3)
es.line(mm, [M2(2475.4)] * 2, [0, 9.7], es.RUST, label=r"$M^{s\prime}$", dx=0.15, dy=-0.3)
es.arrow(mm, (M2(3450), 8.3), (M2(2530), 8.3), es.RUST)
es.project(mm, M2(3504), I2(0.08), "3504")
es.project(mm, M2(2475.4), I2(0.08), "2475.4", "0.08")
es.point(mm, M2(3504), I2(0.08), "A")
es.point(mm, M2(2475.4), I2(0.08), "B", dx=0.25, dy=0.3)
iv = np.linspace(0, 0.155, 30)
es.line(il, X2((1280 - 1000 * iv) / 0.3), I2(iv), es.TAN, label="IS (t = 0.25)", at=-1, dx=0.15,
        dy=-0.2)
es.line(il, X2((1280 - 1000 * iv) / 0.42), I2(iv), es.RUST, label="IS' (t = 0.4)", at=-1, dx=0.15,
        dy=-0.2)
es.line(il, [0, 10], [I2(0.08)] * 2, es.NAVY, label="LM: i = 0.08", at=-1, dx=-0.1, dy=-0.6, ha="right")
es.arrow(il, (X2(3850), I2(0.03)), (X2(3100), I2(0.03)), es.RUST)
es.project(il, X2(4000), I2(0.08), "4000", "0.08")
es.project(il, X2(2857.1), I2(0.08), "2857.1")
es.point(il, X2(4000), I2(0.08), "A", dx=0.25, dy=0.3)
es.point(il, X2(2857.1), I2(0.08), "B", dx=-0.25, dy=0.3, ha="right")
es.save(fig, os.path.join(OUT, "2_3_money_market_islm.png"))

# ---------- 3.1 / 3.2: intertemporal choice ----------
C = lambda c: c / 27.0
W = 100 + 150 / 1.05


def ic(ax, c1, c2, beta, color, label):
    u = np.log(c1) + beta * np.log(c2)
    xs = np.linspace(c1 * 0.55, c1 * 1.25, 80)
    ys = np.exp((u - np.log(xs)) / beta)
    keep = ys < 262
    es.line(ax, C(xs[keep]), C(ys[keep]), color, label=label, at=-1, dx=0.1, dy=0.0)


def intertemporal(fname, caption, both):
    fig, ax = es.figure("$C_1$", "$C_2$", size=(8, 8.4), caption=caption)
    es.line(ax, [0, C(W)], [C(255), 0], es.INK, lw=2,
            label="budget: $C_1 + C_2/1.05 = 242.86$", at=0, dx=0.25, dy=0.1)
    ic(ax, 142.857, 105, 0.7, es.NAVY, r"IC ($\beta$ = 0.7)")
    es.project(ax, C(100), C(150), "100", "150")
    es.point(ax, C(100), C(150), "E", dx=0.25, dy=0.2)
    es.project(ax, C(142.857), C(105), "142.9", "105")
    es.point(ax, C(142.857), C(105), "A", dx=0.25, dy=0.2)
    if both:
        ic(ax, 161.9, 85, 0.5, es.RUST, r"IC' ($\beta$ = 0.5)")
        es.project(ax, C(161.9), C(85), None, "85")
        ax.text(C(161.9), -0.95, "161.9", ha="center", va="top", fontsize=13)
        es.point(ax, C(161.9), C(85), "B", dx=0.25, dy=0.2)
        es.arrow(ax, (C(146), C(99)), (C(158), C(88)), es.RUST)
    else:
        es.note(ax, C(150), C(128), "borrows 42.86", es.RUST)
    es.save(fig, os.path.join(OUT, fname))


intertemporal("3_1_intertemporal.png",
              "Fig. 3.1. Endowment E = (100, 150); the optimum A = (142.9, 105) lies to the right "
              "of E, so the consumer borrows 42.86 in period 1.", both=False)
intertemporal("3_2_intertemporal.png",
              r"Fig. 3.2. A lower $\beta$ (e.g. 0.5) makes the consumer more impatient: the optimum "
              "moves from A to B along the same budget line, so she borrows more in period 1 "
              "and repays more in period 2.", both=True)

# ---------- 5.2 / 5.3: IS-LM (r, Y) on top, PC below ----------
X5 = lambda y: (y - 4600) / 50
R5 = lambda r: r / 0.0085
P5 = lambda v: 4 + 80 * v
Ys = np.linspace(4650, 5080, 50)


def islm_pc(fname, caption, shock):
    fig, (top, bot) = es.figure(["Y", "Y"], ["r", r"$\pi - \pi^e$"], caption=caption,
                                size=(8, 13), nrows=2, xaxis_y=[0, 4])
    yv = np.linspace(4830, 5062.5, 50)
    es.line(top, X5(yv), R5((5062.5 - yv) / 3125), es.TAN if shock else es.NAVY,
            label="IS", at=0, dx=0.15, dy=0.1)
    es.line(top, [0, 10], [R5(0.02)] * 2, es.NAVY, label="LM: r = 0.02", at=0, dx=0.3, dy=0.3)
    es.line(bot, X5(Ys), P5((Ys - 4750) / 5000), es.NAVY, label="PC", at=-1, dx=-0.2, dy=0.35,
            ha="right")
    es.project(top, X5(5000), R5(0.02), "5000", "0.02")
    es.point(top, X5(5000), R5(0.02), "A", dx=0.25, dy=0.3)
    es.project(bot, X5(5000), P5(0.05), None, "0.05", y0=4)
    es.point(bot, X5(5000), P5(0.05), "A", dx=0.25, dy=-0.6)
    bot.plot([X5(5000)] * 2, [0, 4], **DASH)
    bot.text(X5(5000), -0.35, "5000", ha="center", va="top", fontsize=13)
    bot.plot([X5(4750)] * 2, [0, 4], **DASH)
    bot.text(X5(4750), -0.35, "$Y_n$\n4750", ha="center", va="top", fontsize=13)
    if not shock:
        bot.plot(X5(4750), 4, "o", ms=7, color=es.NAVY)
        es.note(bot, X5(4760), P5(0.055), "output gap = 250\nπ = 0.03 + 0.05 = 0.08")
        return es.save(fig, os.path.join(OUT, fname))
    yv = np.linspace(4700, 4937.5, 50)
    es.line(top, X5(yv), R5((4937.5 - yv) / 3125), es.RUST, label=r"IS' ($I_0$ ↓)", at=0,
            dx=0.15, dy=0.1)
    es.arrow(top, (X5(4950), R5(0.035)), (X5(4840), R5(0.035)), es.RUST)
    es.project(top, X5(4875), R5(0.02), "4875")
    es.point(top, X5(4875), R5(0.02), "B", dx=-0.25, dy=-0.7, ha="right")
    es.line(top, [0, 10], [R5(0.06)] * 2, es.GREEN, label="LM': r = 0.06", at=0, dx=0.3, dy=0.3)
    es.project(top, X5(4750), R5(0.06), "4750", "0.06")
    es.point(top, X5(4750), R5(0.06), "C", dx=0.25, dy=0.3)
    es.project(bot, X5(4875), P5(0.025), None, "0.025", y0=4)
    es.point(bot, X5(4875), P5(0.025), "B", dx=0.25, dy=-0.6)
    bot.plot([X5(4875)] * 2, [0, 4], **DASH)
    bot.text(X5(4875), -0.35, "4875", ha="center", va="top", fontsize=13)
    bot.plot(X5(4750), 4, "o", ms=10, color="black", zorder=6)
    bot.text(X5(4750) - 0.2, 4.5, "C", fontsize=14, fontweight="bold", ha="right")
    es.save(fig, os.path.join(OUT, fname))


islm_pc("5_2_islm_pc.png", "Fig. 5.2. With r = 0.02 output is 5000, above $Y_n$ = 4750: the positive "
        "output gap of 250 keeps inflation 5 points above $\\pi^e$.", shock=False)
islm_pc("5_3_islm_pc.png", "Fig. 5.3. $I_0$ falls (here by 40): IS shifts left, A → B, the gap and "
        "inflation fall; the CB raises r to 0.06 to close the gap, B → C, so π = $\\pi^e$.",
        shock=True)

# ---------- 6.2: money market (left) + IS-LM (right), c1 0.8 -> 0.9 ----------
M6 = lambda m: (m - 1450) / 75
I6 = lambda i: i / 0.021
X6 = lambda y: (y - 1600) / 125
fig, (mm, il) = es.figure(["M/P", "Y"], ["i", "i"], size=(14, 7.6), ncols=2,
                          caption="Fig. 6.2. c1 rises (here to 0.9): the IS rotates out and Y rises from "
                                  "2000 to 2353 at i = 0.10; money demand rises and the CB expands "
                                  "money supply from 1670 to 1988.")
iv = np.linspace(0, 0.2, 30)
es.line(mm, M6(1800 - 1300 * iv), I6(iv), es.NAVY, label="$M^d$", at=-1, dx=-0.15,
        dy=0.1, ha="right")
es.line(mm, M6(2117.6 - 1300 * iv), I6(iv), es.GREEN, label=r"$M^{d\prime}$", at=-1,
        dx=-0.15, dy=0.1, ha="right")
es.line(mm, [M6(1670)] * 2, [0, 9.7], es.TAN, label="$M^s$", dx=-0.15, dy=-0.3, ha="right")
es.line(mm, [M6(1987.6)] * 2, [0, 9.7], es.RUST, label=r"$M^{s\prime}$", dx=0.15, dy=-0.3)
es.arrow(mm, (M6(1700), 8.3), (M6(1955), 8.3), es.RUST)
es.project(mm, M6(1670), I6(0.10), "1670", "0.10")
es.project(mm, M6(1987.6), I6(0.10), "1987.6")
es.point(mm, M6(1670), I6(0.10), "A", dx=-0.25, dy=0.3, ha="right")
es.point(mm, M6(1987.6), I6(0.10), "B")
iv = np.linspace(0, 0.2, 30)
es.line(il, X6(2300 - 3000 * iv), I6(iv), es.TAN, label="IS", at=-1, dx=0.15,
        dy=-0.1)
es.line(il, X6((1150 - 1500 * iv) / 0.425), I6(iv), es.RUST, label="IS'", at=-1,
        dx=0.15, dy=-0.1)
es.line(il, [0, 10], [I6(0.10)] * 2, es.NAVY, label="LM: i = 0.10", at=0, dx=0.3, dy=0.3)
es.arrow(il, (X6(2140), I6(0.035)), (X6(2520), I6(0.035)), es.RUST)
es.project(il, X6(2000), I6(0.10), "2000", "0.10")
es.project(il, X6(2352.9), I6(0.10), "2352.9")
es.point(il, X6(2000), I6(0.10), "A", dx=-0.25, dy=0.3, ha="right")
es.point(il, X6(2352.9), I6(0.10), "B")
es.save(fig, os.path.join(OUT, "6_2_money_market_islm.png"))
print("ok")
