"""One teaching picture per lesson (d1 to d24). Colours: green buyers, red sellers, blue waiting orders, gold key levels."""
from draw import *
SM = lambda x, y, s, c=SLATE, a='middle': T(x, y, s, 12, c, a, 600)


def d1():
    s = box(20, 30, 220, 74, NAVY, 'GC gold futures', 'COMEX: one public order book') + box(20, 158, 220, 74, '#1E2F4D', 'Spot gold', 'private trades, no central book')
    s += L(130, 106, 130, 154, GOLD, 3) + T(146, 135, 'gap = basis', 13, KEY, 'start')
    s += L(242, 67, 300, 67, GOLD, 2.4, arrow=True) + L(242, 195, 300, 195, GOLD, 2.4, arrow=True)
    s += box(304, 30, 176, 74, WAIT, 'Bookmap, footprint', 'real order flow') + box(304, 158, 176, 74, '#fff', 'Your broker', 'adds a spread', INK, WAIT)
    s += L(482, 195, 528, 195, GOLD, 2.4, arrow=True) + box(532, 158, 160, 74, GOLD, 'XAUUSD', 'your chart', NAVY)
    return s + L(482, 67, 612, 67, GOLD, 2.4) + L(612, 67, 612, 154, GOLD, 2.4, arrow=True) + SM(600, 56, 'subtract the basis', KEY)


def d2():
    s = ''
    for x, w, y, h, c, n in ((16, 520, 16, 232, '#E9EDF5', 'Month'), (150, 386, 52, 164, '#D3DDF3', 'Week'), (330, 206, 90, 92, '#B4C8F2', 'Day')):
        s += R(x, y, w, h, c, '#8FA6D6', 1, 4) + T(x+10, y+20, n, 13, INK, 'start')
    s += P([(24, 190), (70, 60), (120, 200), (165, 110), (210, 190), (262, 74), (318, 176), (352, 128), (392, 162), (430, 104), (476, 150), (520, 126)])
    for y, n in ((16, 'Month high'), (52, 'Week high'), (90, 'Day high'), (182, 'Day low'), (216, 'Week low'), (248, 'Month low')): s += D(536, 580, y, KEY)+T(588, y+5, n, 13, KEY, 'start')
    return s


def d3():
    s = ''
    for x, w, n, c, hi, lo in ((14, 220, 'Asia', '#E2E8F0', 118, 172), (238, 226, 'London', '#FBE3C8', 62, 190), (468, 226, 'New York', '#D8E2F6', 40, 138)):
        s += R(x, 14, w, 204, c, r=4)+T(x+w/2, 240, n, 14)+D(x+6, x+w-6, hi, KEY)+D(x+6, x+w-6, lo, KEY)+SM(x+10, hi-6, 'high', KEY, 'start')+SM(x+10, lo+16, 'low', KEY, 'start')
    s += P([(20, 150), (60, 124), (104, 166), (150, 118), (196, 172), (234, 140), (270, 190), (322, 110), (356, 134), (412, 62), (464, 104), (500, 138), (552, 78), (588, 104), (640, 40), (690, 72)])
    return s + dots([(150, 118), (196, 172), (412, 62), (270, 190), (640, 40), (500, 138)]) + SM(353, 260, 'Session levels: the high and low each session leaves behind')


def d4():
    Y = lambda p: 236-(p-1998)*4.2; s = L(300, 14, 300, 246, SLATE, 2)
    for p, n, c in ((2046.67, 'First resistance  2,046.67', DOWN), (2040, 'Yesterday’s high  2,040', KEY), (2030, 'Yesterday’s close  2,030', SLATE), (2023.33, 'Pivot  2,023.33', WAIT), (2020, 'Midpoint  2,020', '#7C3AED'), (2006.67, 'First support  2,006.67', UP), (2000, 'Yesterday’s low  2,000', KEY)):
        s += L(284, Y(p), 420, Y(p), c, 2.4)+T(432, Y(p)+(1 if p == 2023.33 else 10 if p == 2020 else 5), n, 13, c, 'start')
    a, _ = candles(300, 1, [(36, 100, 0, 75)], Y(2040), Y(2000), 40)
    return s + a + T(136, 96, 'Midpoint', 14, '#7C3AED')+SM(136, 114, '(high + low) ÷ 2')+T(136, 156, 'Pivot', 14, WAIT)+SM(136, 174, '(high + low + close) ÷ 3')


def d5():
    s = ''
    for i, (n, p, c) in enumerate((('Up: higher highs, higher lows', [(10, 180), (50, 110), (80, 145), (125, 70), (155, 105), (205, 30)], UP), ('Down: lower highs, lower lows', [(10, 30), (50, 105), (80, 70), (125, 145), (155, 110), (205, 185)], DOWN), ('Range: no steps', [(10, 110), (40, 50), (80, 160), (118, 52), (158, 160), (205, 95)], KEY))):
        x = 8+i*235; s += panel(x, 220, '', c)+T(x+110, 252, n, 13.5, c)
        if i == 2: s += D(x+10, x+210, 73, KEY)+D(x+10, x+210, 183, KEY)
        q = [(x+a, 22+b) for a, b in p]; s += P(q)+dots(q[1:-1])
    return s


def d6():
    s = R(14, 128, 678, 26, GOLD, op=.35)+P([(20, 60), (80, 128), (130, 70), (190, 130), (250, 56), (320, 130), (372, 214), (440, 150), (500, 216), (560, 152), (680, 240)])
    s += dots([(80, 128), (190, 130), (440, 150), (560, 152)])
    s += T(150, 178, 'Support: buyers step in', 14, UP)+T(520, 116, 'Same area, now resistance', 14, DOWN)+T(338, 116, 'breaks', 13, INK, 'start')
    return s + SM(353, 26, 'The gold area is a zone, not one exact price')


def d7():
    s = R(20, 30, 470, 100, DOWN, op=.10)+R(20, 130, 470, 100, UP, op=.10)+D(20, 490, 130, WAIT)+L(20, 30, 490, 30, KEY, 2.4)+L(20, 230, 490, 230, KEY, 2.4)
    s += R(210, 30, 84, 26, DOWN, op=.35)+R(96, 204, 84, 26, UP, op=.35)
    s += P([(26, 120), (70, 60), (128, 224), (176, 150), (250, 36), (320, 190), (372, 110), (420, 214), (482, 128)])
    s += T(302, 48, 'supply', 13, DOWN, 'start')+T(188, 222, 'demand', 13, UP, 'start')
    for y, n, c in ((82, 'Upper half = premium', DOWN), (135, 'Middle = equilibrium', WAIT), (186, 'Lower half = discount', UP)): s += T(506, y, n, 14, c, 'start')
    return s


def d8():
    p = [(20, 220), (110, 140), (165, 180), (275, 80), (335, 130), (420, 30), (505, 166), (560, 112), (670, 226)]
    s = P(p)+D(110, 222, 140, UP)+D(275, 380, 80, UP)+D(335, 484, 130, DOWN)+dots(p[1:-1])
    s += T(166, 131, 'BOS', 14, UP)+T(322, 71, 'BOS', 14, UP)+T(422, 122, 'CHoCH', 14, DOWN)+SM(166, 202, 'pullback')+SM(335, 152, 'pullback')
    return s + T(104, 40, 'Trend continues', 14, UP)+T(596, 40, 'First warning', 14, DOWN)+SM(596, 60, 'closed below the last higher low')


def d9():
    s = ''
    for x, n, data, c in ((10, 'Break: the candle closes beyond', [(20, 40, 14, 34), (34, 52, 28, 44), (44, 56, 36, 40), (40, 90, 38, 86)], UP), (361, 'No break: only the wick went beyond', [(20, 40, 14, 34), (34, 52, 28, 44), (44, 56, 36, 40), (40, 90, 34, 48)], DOWN)):
        s += panel(x, 335, n, c); a, Y = candles(x+60, 66, data, 32, 218, 30); s += D(x+14, x+321, Y(62), KEY)+a+T(x+22, Y(62)-8, 'Level', 13, KEY, 'start')
        s += T(x+296, Y(86 if c == UP else 48)+5, 'close', 13, c)
    return s


def d10():
    s = ''
    for x, n, p, c in ((10, 'Retest holds: the move goes on', [(12, 170), (50, 120), (80, 158), (112, 112), (176, 46), (222, 92), (240, 86), (322, 36)], UP), (361, 'Retest fails: the break is over', [(12, 170), (50, 120), (80, 158), (112, 112), (176, 46), (222, 92), (244, 84), (276, 140), (322, 196)], DOWN)):
        q = [(x+a, b+18) for a, b in p]; s += panel(x, 335, n, c)+D(x+10, x+325, 114, KEY)+P(q)+dots([q[4], q[5]])
        s += T(x+176, 52, '1 breakout', 13)+T(x+206, 134, '2 retest', 13, INK, 'end')+T(x+28, 106, 'Level', 13, KEY, 'start')
    return s


def d11():
    s = ''
    for i, (n, data, c) in enumerate((('Fakeout', [(30, 48, 24, 44), (44, 58, 38, 54), (54, 74, 44, 48), (48, 52, 26, 30)], DOWN), ('Sweep of an old high', [(26, 62, 24, 40), (40, 44, 22, 28), (28, 96, 26, 34), (34, 38, 8, 12)], DOWN), ('Real break', [(30, 48, 24, 44), (44, 60, 40, 56), (56, 82, 52, 78), (78, 94, 70, 90)], UP))):
        x = 8+i*235; s += panel(x, 220, n, c); a, Y = candles(x+38, 48, data, 32, 218, 24); s += D(x+8, x+212, Y(63), KEY)+a
    return s + SM(28, 88, 'level', KEY, 'start')


def d12():
    s = panel(8, 220, 'Fair value gap', '#7C3AED'); a, Y = candles(56, 62, [(12, 34, 6, 28), (28, 76, 24, 72), (72, 92, 56, 86)], 32, 218, 28)
    s += R(16, Y(56), 204, Y(34)-Y(56), '#7C3AED', op=.22)+a+SM(196, Y(45)+4, 'gap', '#7C3AED')
    s += panel(243, 220, 'Order block', '#7C3AED'); a, Y = candles(280, 48, [(44, 50, 34, 38), (38, 42, 16, 20), (20, 66, 18, 62), (62, 92, 58, 88)], 32, 218, 26)
    s += R(251, Y(42), 204, Y(16)-Y(42), '#7C3AED', op=.22)+a+SM(420, Y(29)+4, 'last red', '#7C3AED')
    s += panel(478, 220, 'Breaker', '#7C3AED')+R(486, 112, 204, 26, '#7C3AED', op=.22)
    return s + P([(488, 150), (520, 128), (552, 60), (596, 190), (634, 126), (684, 216)])+dots([(520, 128), (634, 126)])+SM(588, 48, 'zone fails, then')+SM(630, 66, 'stops the bounce')


def d13():
    s = ''
    for i, (p, q) in enumerate((('4,150.3', 100), ('4,150.2', 74), ('4,150.1', 46))): s += R(176, 14+i*34, q*1.7, 27, DOWN, op=.28)+T(164, 33+i*34, p, 13, DOWN, 'end')+SM(186, 32+i*34, q, INK, 'start')
    for i, (p, q) in enumerate((('4,150.0', 40), ('4,149.9', 70), ('4,149.8', 110))): s += R(176, 152+i*34, q*1.7, 27, UP, op=.28)+T(164, 171+i*34, p, 13, UP, 'end')+SM(186, 170+i*34, q, INK, 'start')
    s += R(176, 118, 190, 28, GOLD, r=4)+T(271, 137, 'spread', 13, NAVY)
    s += T(24, 66, 'Sellers', 14, DOWN, 'start')+T(24, 84, 'wait', 14, DOWN, 'start')+T(24, 196, 'Buyers', 14, UP, 'start')+T(24, 214, 'wait', 14, UP, 'start')
    s += box(520, 66, 172, 54, UP, 'Market buy', 'attacks the ask')+L(518, 93, 384, 93, UP, 2.6, arrow=True)
    return s + box(520, 148, 172, 54, DOWN, 'Market sell', 'attacks the bid')+L(518, 165, 384, 165, DOWN, 2.6, arrow=True)


def d14():
    s = ''
    for i, (a, b, n, m, c) in enumerate(((150, 140, 'Real push', 'big effort, big move', UP), (150, 26, 'Absorbed', 'big effort, small move', DOWN), (40, 140, 'Thin market', 'small effort, big move', KEY), (40, 26, 'No interest', 'small effort, small move', SLATE))):
        x = 8+i*176; s += R(x, 10, 164, 190, IVORY, RULE, 1, 5)+R(x+30, 178-a, 40, a, WAIT, r=2)+R(x+94, 178-b, 40, b, c, r=2)+SM(x+50, 194, 'effort')+SM(x+114, 194, 'result')+T(x+82, 224, n, 14, c)+SM(x+82, 243, m)
    return s


def d15():
    ds = [110, -40, 90, 60, -30, 70]; s = T(14, 78, 'Delta', 14, INK, 'start')+T(14, 200, 'CVD', 14, INK, 'start')+L(90, 90, 692, 90, SLATE, 1); t = 0; pts = []
    for i, v in enumerate(ds):
        x = 140+i*100; h = abs(v)*.55; c = UP if v > 0 else DOWN; s += R(x-24, 90-h if v > 0 else 90, 48, h, c)+T(x, 84-h if v > 0 else 106+h, f'{v:+d}'.replace('-', '−'), 13, c); t += v; pts.append((x, 246-t*.36, t))
    return s + P([(x, y) for x, y, _ in pts])+''.join(C(x, y, 5, GOLD, NAVY, 1.4)+T(x, y-11, v, 13) for x, y, v in pts)


def d16():
    rows = [('4,150.5', 0, 12), ('4,150.4', 8, 45), ('4,150.3', 14, 60), ('4,150.2', 15, 52), ('4,150.1', 16, 30), ('4,150.0', 18, 0)]
    s = T(152, 16, 'Sells at bid', 12.5, DOWN)+T(246, 16, 'Buys at ask', 12.5, UP)
    for i, (p, b, a) in enumerate(rows):
        y = 24+i*38; hot = i in (1, 2, 3)
        s += SM(92, y+24, p, SLATE, 'end')+R(106, y, 92, 36, '#fff', RULE)+T(152, y+24, b, 15, DOWN)+R(200, y, 92, 36, UP if hot else '#fff', RULE)+T(246, y+24, a, 15, '#fff' if hot else UP)
    s += R(106, 100, 92, 36, 'none', NAVY, 3)+R(200, 62, 92, 36, 'none', NAVY, 3)
    s += T(326, 50, 'Compare diagonally', 15, INK, 'start')+SM(326, 72, 'Ask 45 against bid 14, one tick lower', INK, 'start')+T(326, 98, '45 ÷ 14 = 3.2', 17, UP, 'start')+SM(326, 118, '3 times or more = buy imbalance', INK, 'start')
    s += T(326, 164, 'Three green cells in a row', 15, INK, 'start')+SM(326, 184, '= stacked imbalance', INK, 'start')
    return s + T(326, 224, 'Bought 199 − sold 71 = delta +128', 14, UP, 'start')


def heat(x, y, w, h, bands):
    s = R(x, y, w, h, '#0B1D3E', r=4)
    for k in range(7): s += R(x, y+6+k*(h-12)/7, w, 4, '#24508F', op=.45 if k % 2 else .25)
    return s+''.join(R(x+a, y+b, c, 11, col) for a, b, c, col in bands)


def d17():
    s = heat(10, 12, 470, 238, [(0, 40, 470, '#E5532D'), (0, 188, 470, '#F59E0B'), (40, 92, 180, '#F59E0B')])
    s += P([(14, 130), (60, 176), (100, 196), (130, 190), (190, 150), (240, 120), (300, 66), (330, 60), (390, 120), (474, 150)], '#fff', 2)
    for x, y, r, c in ((92, 196, 12, '#EF4444'), (112, 197, 14, '#EF4444'), (304, 62, 13, '#22C55E'), (326, 58, 11, '#22C55E'), (390, 120, 8, '#EF4444')): s += C(x, y, r, c, '#fff', 1.4)
    for i, (n, x, y) in enumerate(((1, 440, 57), (2, 440, 206), (3, 102, 196), (4, 214, 109))): s += C(x, y, 11, GOLD, NAVY, 1.4)+T(x, y+4.5, n, 12.5, NAVY)
    for i, (n, a, b) in enumerate(((1, 'Above price', 'sellers waiting'), (2, 'Below price', 'buyers waiting'), (3, 'Big dots, no fall', 'selling absorbed'), (4, 'Band ends early', 'order was pulled'))):
        y = 36+i*58; s += C(508, y, 12, GOLD, NAVY, 1.4)+T(508, y+5, n, 13, NAVY)+T(530, y, a, 14, INK, 'start')+SM(530, y+18, b, SLATE, 'start')
    return s


def d18():
    s = ''
    for i, (n, m, w, p, ds, c) in enumerate((('Held', 'price turns away', 160, [(6, 170), (76, 72), (154, 176)], [(76, 72, 6)], UP), ('Absorbed', 'wall takes it all', 160, [(6, 170), (52, 74), (108, 74), (154, 176)], [(54, 74, 11), (80, 72, 13), (106, 74, 11)], UP), ('Broken', 'price stays beyond', 82, [(6, 170), (84, 70), (112, 46), (130, 54), (154, 24)], [(84, 68, 11), (104, 52, 10)], DOWN), ('Swept', 'pokes, then returns', 88, [(6, 170), (84, 62), (100, 26), (118, 80), (154, 170)], [(96, 32, 12), (118, 80, 9)], KEY))):
        x = 8+i*176; s += heat(x, 10, 164, 188, [(0, 48, w, '#E5532D')])+P([(x+a, 10+b) for a, b in p], '#fff', 2)
        for a, b, r in ds: s += C(x+a, 10+b, r, '#EF4444' if n == 'Swept' and a == 118 else '#22C55E', '#fff', 1.4)
        s += T(x+82, 224, n, 14.5, c)+SM(x+82, 243, m)
    return s


def d19():
    s = ''
    for y, a, b, r in ((14, ('GC now', '3,610.7'), ('Spot now', '3,594.5'), ('Basis', '16.2')), (140, ('GC wall', '3,625.0'), ('Basis', '16.2'), ('Your XAUUSD level', '3,608.8'))):
        for x, w, (n, v), f, st, tc in ((14, 180, a, '#fff', KEY, INK), (246, 180, b, '#fff', WAIT, INK), (478, 214, r, NAVY, GOLD, GOLD)): s += R(x, y, w, 84, f, st, 2, 7)+T(x+w/2, y+30, n, 13.5, '#fff' if f == NAVY else SLATE)+T(x+w/2, y+62, v, 24, tc)
        s += T(220, y+51, '−', 26)+T(452, y+51, '=', 26)
    return s + T(353, 124, 'Step 1: measure the gap now.', 13.5, KEY)+T(353, 250, 'Step 2: subtract it. Then draw a small zone, not a line.', 13.5, KEY)


def d20():
    vols = [8, 12, 26, 34, 20, 44, 66, 92, 120, 100, 72, 48, 18, 12]; s = ''
    for i, v in enumerate(vols): s += R(80, 14+i*17, v*1.15, 14.5, GOLD if i == 8 else '#5B6B88' if 5 <= i <= 11 else '#C3CBD9')
    VH, PC, VL = 98, 157, 217
    for y, n in ((VH, 'VAH'), (PC, 'POC'), (VL, 'VAL')): s += D(80, 692, y, KEY)+T(70, y+5, n, 13.5, KEY, 'end')
    s += P([(262, 170), (300, 130), (330, 68), (348, 64), (376, 122), (404, 112), (450, 157)], DOWN)+T(348, 48, 'Rejected', 14, DOWN)
    return s + P([(480, 170), (520, 120), (548, 72), (580, 90), (612, 60), (640, 78), (686, 30)], UP)+T(566, 44, 'Accepted', 14, UP)+SM(356, 256, 'Quick poke, then back inside')+SM(586, 256, 'Holds beyond, volume builds')


def d21():
    X = lambda h: 88+(h-5)*600/24; s = ''
    for h in range(5, 30, 3): s += L(X(h), 10, X(h), 204, RULE, 1)+SM(X(h), 222, f'{h%24:02d}:00')
    for y, n, lo, ny in ((14, 'Winter', 13.5, 18.5), (112, 'Summer', 12.5, 17.5)):
        s += T(8, y+48, n, 14, INK, 'start')
        for a, b, k, c, m, lx in ((5.5, 14.5, 0, '#64748B', 'Asia', 8), (lo, lo+9, 1, '#B45309', 'London', 8), (ny, ny+9, 2, NAVY, 'New York', (lo+9-ny)*25+8)): s += R(X(a), y+k*28, X(b)-X(a), 24, c, r=3)+T(X(a)+lx, y+k*28+17, m, 12.5, '#fff', 'start')
        s += R(X(ny), y+25, X(lo+9)-X(ny), 58, 'none', GOLD, 3, 3)
    return s + R(90, 240, 16, 12, 'none', GOLD, 3)+SM(114, 251, 'London and New York together: usually busiest', INK, 'start')+SM(692, 251, 'India time. Your time: see the app.', KEY, 'end')


def d22():
    s = SM(14, 20, 'Average range the next day, as % of price', INK, 'start')
    for i, (v, c) in enumerate(((1.1, '#A9C3F5'), (1.3, '#86A9F0'), (1.4, '#5F8DEB'), (1.7, '#3E74E5'), (2.6, WAIT))): x = 20+i*78; h = v*66; s += R(x, 218-h, 60, h, c, r=2)+T(x+30, 210-h, f'{v}%', 14)
    s += L(14, 218, 404, 218)+SM(50, 238, 'after calm days', INK)+SM(352, 238, 'after wild days', INK)
    s += T(440, 40, 'What this tells you', 15, INK, 'start')+T(440, 70, 'How far: partly', 14, UP, 'start')+T(440, 94, 'Which way: no', 14, DOWN, 'start')
    s += T(440, 142, 'Days beyond 4 normal steps', 13.5, INK, 'start')+SM(440, 168, 'Bell curve expects', SLATE, 'start')+T(640, 168, '0.3', 15, SLATE, 'end')+SM(440, 194, 'Really happened', DOWN, 'start')+T(640, 196, '25', 22, DOWN, 'end')
    return s + SM(440, 238, 'Guide 7: about 5,000 days, 2007 to 2026', SLATE, 'start')


def d23():
    s = R(10, 10, 400, 232, IVORY, RULE, 1, 5)+L(10, 40, 410, 40, UP, 3)+L(10, 208, 410, 208, DOWN, 3)+D(10, 410, 152, SLATE)
    s += T(20, 31, 'Target: 20 above', 13.5, UP, 'start')+T(20, 229, 'Stop: 10 below', 13.5, DOWN, 'start')+SM(20, 146, 'entry', SLATE, 'start')
    s += P([(60, 152), (110, 120), (150, 138), (210, 90), (250, 104), (330, 40)], UP)+P([(60, 152), (96, 168), (130, 158), (190, 208)], DOWN)+P([(60, 152), (120, 146), (190, 164), (270, 134), (340, 150), (402, 136)], SLATE, 2)+SM(398, 126, 'time ran out', SLATE, 'end')
    for i, (n, v, c) in enumerate((('No skill', '33.3%', SLATE), ('Needed after 0.50 cost', '35.0%', KEY), ('Same, with a 2-dollar stop', '41.7%', DOWN))): y = 10+i*82; s += R(430, y, 262, 68, '#fff', c, 1.8, 6)+T(446, y+28, n, 13.5, INK, 'start')+T(446, y+54, v, 20, c, 'start')
    return s


def d24():
    s = ''
    for i, (a, b, c) in enumerate((('1 Time', 'busy hour, no news?', '#1E2F4D'), ('2 Level', 'at a marked level?', KEY), ('3 Liquidity', 'orders still there?', WAIT), ('4 Delta', 'CVD agrees?', UP), ('5 Footprint', 'pattern confirmed?', '#7C3AED'), ('6 Risk', 'exit, size written?', DOWN))):
        x = 10+(i % 3)*236; y = 8+(i//3)*84; s += box(x, y, 200, 64, c, a, b)
        if i % 3 < 2: s += L(x+202, y+32, x+232, y+32, GOLD, 2.6, arrow=True)
    s += L(582, 74, 582, 81, GOLD, 2.6)+L(582, 81, 110, 81, GOLD, 2.6)+L(110, 81, 110, 91, GOLD, 2.6, arrow=True)
    return s + box(10, 190, 318, 60, '#fff', 'Any “no” = no trade', 'waiting is a decision', DOWN, DOWN)+box(364, 190, 318, 60, NAVY, 'Six “yes” answers', 'you may plan a practice trade', GOLD)


ALT = ['GC futures and spot gold are linked by a gap called the basis; order-flow tools read GC and your chart shows spot.', 'A day range inside a week range inside a month range, each with its high and low marked.', 'One price path through Asia, London and New York, with each session high and low marked.', 'Yesterday’s candle with its midpoint, pivot, first resistance and first support.', 'Three price paths: rising steps, falling steps and a sideways range.', 'Price bounces twice from a zone, breaks it, then is stopped there from below.', 'A range split at its middle into premium above and discount below, with a supply and a demand zone.', 'Two breaks with the trend, then a first close against it.', 'Left: a candle closes above a level. Right: only the wick goes above it.', 'Left: a retest holds and price rises. Right: a retest fails and price falls.', 'Three panels: a fakeout, a sweep of an old high and a real break.', 'Three price zones: a fair value gap, an order block and a breaker.', 'An order ladder: sellers wait above, buyers wait below, market orders attack each side.', 'Four pairs of bars comparing trading effort with price movement.', 'Six delta bars and the running CVD total beneath them.', 'A six-row footprint with one diagonal comparison and three stacked imbalances.', 'A drawn heatmap with waiting orders as bands and trades as dots.', 'Four small heatmaps: held, absorbed, broken and swept.', 'GC minus spot gives the basis; a GC wall minus the basis gives the spot level.', 'A volume profile with its value area, and one rejected and one accepted move above it.', 'Asia, London and New York hours in India time for winter and summer, with the overlap boxed.', 'Bars showing that wide days tend to follow wide days, and a count of extreme days.', 'Price paths that hit the target, hit the stop or run out of time, with three win rates.', 'Six questions in order. Any no means no trade.']
