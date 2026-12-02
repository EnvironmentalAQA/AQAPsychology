"""Assemble mock papers to the 7182 structure.

Every section is filled with exactly its marks from bank questions on that section's topics, as AQA does:
  Paper 1: A Social influence 24, B Memory 24, C Attachment 24, D Psychopathology 24
  Paper 2: A Approaches 24, B Biopsychology 24, C Research methods 48
  Paper 3: A Issues and debates 24; then, like the real paper, Sections B, C and D each print all three option topics
           (24 marks each) and the candidate answers one topic per section - so the paper prints 240 marks but is out of 96.
Within a section questions run from short to extended (AQA ends sections with the long essay).  Reuse across sets is
spread evenly (least-used first) and every set is reproducible."""
import random
from collections import Counter
from bank.topics import BY_SLUG, PAPERS, SECTIONS, OPTION_GROUP, OPTIONS, OPTION_NAME

SEC = {s["n"]: s for s in SECTIONS}
LAYOUT = {1: [(1, 24), (2, 24), (3, 24), (4, 24)], 2: [(5, 24), (6, 24), (7, 48)], 3: [(8, 24)]}


def sec(q):
    return BY_SLUG[q.topic]["module"]


def eligible(q, paper):
    return sec(q) in PAPERS[paper]["sections"]


def pick(pool, target, kmin, kmax, rng, used, tries=500, maxrep=1):
    """Randomised exact subset-sum (least-used first), keeping only sets that meet the count and repeat rules."""
    best = None
    for _ in range(tries):
        cands = pool[:]
        rng.shuffle(cands)
        cands.sort(key=lambda q: used[q.id] + rng.random() * 1.5)
        par = [-1] * (target + 1)
        par[0] = -2
        for i, q in enumerate(cands):
            for s in range(target, q.marks - 1, -1):
                if par[s] == -1 and par[s - q.marks] != -1:
                    par[s] = i
        if par[target] == -1:
            return []
        sel, s = [], target
        while s > 0:
            q = cands[par[s]]
            sel.append(q)
            s -= q.marks
        reps = Counter(q.topic for q in sel)
        if not kmin <= len(sel) <= kmax or max(reps.values()) > maxrep:
            continue
        score = sum(used[q.id] for q in sel)
        if best is None or score < best[0]:
            best = (score, sel)
        if best[0] == min(used[q.id] for q in pool) * len(sel):
            break
    if not best:
        return []
    # short questions first, the longest (essay) last - AQA's order within a section
    return sorted(best[1], key=lambda q: (max(p.marks for p in q.parts), q.marks, q.id))


def fill(pool, target, rng, used):
    kmax = 9 if target <= 24 else 16
    for rep in (1, 2, 3, 4):
        sel = pick(pool, target, 2, kmax, rng, used, maxrep=rep)
        if sel:
            return sel
    return []


def units(questions):
    """AQA prints each part of a topic as its own numbered question, so self-contained parts are picked separately; a
    research-methods scenario (or any question with an introduction) stays whole because its parts share the context."""
    from dataclasses import replace
    out = []
    for q in questions:
        if sec(q) == 7 or q.intro or len(q.parts) == 1:
            out.append(q)
        else:
            out += [replace(q, id=f"{q.id}.{k}", parts=[p], figs=q.figs if k == 1 else []) for k, p in enumerate(q.parts, 1)]
    return out


def assemble(paper, n, questions, used, option=None, seed=0):
    rng = random.Random(1000 * paper + n + seed)
    qs, sections, ok = [], [], True
    layout = list(LAYOUT[paper])
    if paper == 3:
        for letter in ("B", "C", "D"):
            for code in OPTION_GROUP[letter]:
                layout.append((OPTIONS[code], 24))
    allu = units(questions)
    for s, marks in layout:
        pool = [q for q in allu if sec(q) == s]
        sel = fill(pool, marks, rng, used)
        if not sel:
            ok = False
        info = SEC[s]
        if info.get("option"):
            head = f"Section {info['letter']} · Topic: {info['name']}"
        else:
            head = f"Section {info['letter']} · {info['name']}"
        sections.append((head, len(qs)))
        qs += sel
    for x in qs:
        used[x.id] += 1
    printed = sum(q.marks for q in qs)
    tot = printed or 1
    d = round(sum(q.d * q.marks for q in qs) / tot)
    topics = sorted({t for q in qs for t in [q.topic] + q.also}, key=lambda t: BY_SLUG[t]["order"])
    return {"id": f"P{paper}-{n:02d}", "paper": paper, "n": n, "questions": qs, "mcqs": [], "essays": [],
            "marks": PAPERS[paper]["marks"] if ok else 0, "printed": printed, "sections": sections, "option": None,
            "d": max(1, min(5, d)), "topics": topics, "ok": ok}
