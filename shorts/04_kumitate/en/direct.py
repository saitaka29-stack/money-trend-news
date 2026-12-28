# 英語版：字幕とラベル。動きと音は ../parts.py
C = 1590
CAP = [(0, 0, .4, C, ["You [built] this box", "yourself."]), (0, .43, 1.08, C, ["So why does it feel", "so [special]?"]),
    (1, 0, .36, C, ["In one [experiment]"]), (1, .36, 1.07, C, ["people put together", "a simple [storage box]"]),
    (2, 0, .5, C, ["They were willing", "to [pay more] for it"]), (2, .5, 1.06, C, ["than the [same box]", "built by [someone else]"]),
    (3, 0, .3, C, ["[Same box.]"]), (3, .34, 1.06, C, ["The only difference:", "[their own effort]"]),
    (4, 0, .52, C, ["But when they", "[didn't finish]..."]), (4, .52, 1.08, C, ["the magic", "[disappeared]"]),
    (5, 0, .52, C, ["Don't just let", "customers help"]), (5, .52, 1.06, C, ["Make sure they", "can [finish]"]),
    (6, 0, .43, C, ["[Effort] turns into [love]"]), (6, .47, 1.1, C, ["That's why your box", "feels [special]"])]
LB = dict(t1="You built it...", s1=108, t2="[now it's special?!]", s2=104, exp="THE EXPERIMENT", mine="YOU built it", other="Someone else", sz=44, dy=-30,
    pay="What they'd pay", img="*illustration only", same="[SAME BOX]", eff="YOUR EFFORT", bad="UNFINISHED", done="[DONE!]", love="Effort = [Love]", sl=118)
MUSIC = ([(60, 64, 67, 72), (57, 60, 64, 69), (65, 69, 72, 77), (67, 71, 74, 79)], [0, None, 2, 1, None, 3, 2, 1], 2)
exec(open(f"{V}/../parts.py").read())
