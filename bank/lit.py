"""Helpers for the 9ET0 bank: Pearson-style five-level grids per question type and constructors.

Pearson marks every literature essay in five levels (descriptive, general understanding, clear relevant application, discriminating
controlled application, critical and evaluative), with the AOs weighted per component.  Indicative content follows as "AOn:" lines.
No set text or poem is reproduced: questions name texts, poems and line ranges only.
"""
from gen.model import Q, P

BANDS = {35: [(1, 7), (8, 14), (15, 21), (22, 28), (29, 35)], 25: [(1, 5), (6, 10), (11, 15), (16, 20), (21, 25)],
         40: [(1, 8), (9, 16), (17, 24), (25, 32), (33, 40)], 30: [(1, 6), (7, 12), (13, 18), (19, 24), (25, 30)],
         60: [(1, 12), (13, 24), (25, 36), (37, 48), (49, 60)]}
WORDS = [
    ("Descriptive", "makes little reference to texts with limited organisation and frequent errors; uses a narrative or descriptive approach that shows limited knowledge of how meanings are shaped; shows limited awareness of contexts{x}."),
    ("General understanding/exploration", "makes general points with some relevant textual support; gives straightforward explanations of the writer's methods; shows general awareness of contexts{x}."),
    ("Clear relevant application/exploration", "offers a clear response with relevant examples and terminology; shows clear understanding of how meanings are shaped by language, form and structure; explains the significance of relevant contexts{x}."),
    ("Discriminating controlled application/exploration", "constructs a controlled argument with fluently embedded examples; analyses methods in a discriminating way; makes a detailed exploration of contexts{x}."),
    ("Critical and evaluative", "presents a critical evaluative argument with sustained, apt references; evaluates the writer's methods with sophistication; makes a sophisticated evaluation of contexts{x}."),
]
EXTRA = {
    "shakes35": [", and limited awareness of different interpretations", ", and general awareness of alternative readings and critics", ", and explains different interpretations from critical reading",
                 ", and makes a detailed exploration of critical views, integrated with the argument", ", and evaluates critical interpretations to inform a sophisticated personal reading"],
    "prose40": [", making few connections between texts", ", making general connections between the two texts", ", making relevant connections and comparisons between the texts",
                ", analysing connections across texts in a discriminating way", ", making sophisticated, sustained comparisons across the texts"],
    "potd30": [", making few links between the poems", ", making general links between the two poems", ", making clear comparisons between the poems",
               ", analysing connections between the poems in a controlled way", ", evaluating connections between the poems critically throughout"],
    "nea60": [", making few links and little use of critical views", ", making general links and some reference to critics", ", making clear connections and explaining critical interpretations",
              ", analysing connections and critical views in a discriminating way", ", evaluating connections and critical views to inform a sophisticated argument"],
}
_ids = {}


def levels(marks, kind):
    ex = EXTRA.get(kind, [""] * 5)
    out = []
    for n in range(5, 0, -1):
        lo, hi = BANDS[marks][n - 1]
        name, txt = WORDS[n - 1]
        out.append(f"Level {n} ({lo}–{hi}): {name} – " + txt.format(x=ex[n - 1]))
    return out + ["Note: 0 marks – no rewardable material."]


def _content(points):
    out = []
    for p in points:
        if len(p) > 2 and p[0] in "12345" and p[1] == " ":
            out.append(f"AO{p[0]}: {p[2:]}")
        else:
            out.append(f"AO2: {p}")
    return out


def _q(topic, k, kind, marks, text, points, d, lines):
    n = _ids.get((topic, k), 0) + 1
    _ids[(topic, k)] = n
    return Q(f"{topic.upper()}-{k}{n}", topic, [P(text, marks, levels(marks, kind) + _content(points), d=d, lines=lines)], kind=kind)


def SH(topic, play, focus, points, d=4):
    t = f"{focus} You must relate your discussion to relevant contextual factors and ideas from your critical reading."
    return _q(topic, "S", "shakes35", 35, t, points + ["5 Critical reading: engage with at least one critic or reading (for example from the Shakespeare critical anthology) and test it against the play."], d, 20)


def DR(topic, focus, points, d=3):
    return _q(topic, "D", "drama25", 25, f"{focus} You must relate your discussion to relevant contextual factors.", points, d, 16)


def PR(topic, focus, points, d=4):
    t = (f"Compare the ways in which the writers of your two chosen texts {focus}. You must relate your discussion to relevant contextual factors. "
         "<i>(One of your texts must be pre-1900.)</i>")
    return _q(topic, "P", "prose40", 40, t, points + ["4 Comparison runs through the whole answer: similarities and differences in methods, ideas and contexts."], d, 22)


def PD(poem, poet, focus, points, d=4):
    t = (f"Reread the anthology poem <i>{poem}</i> by {poet} in <i>Poems of the Decade</i> and compare it with an unseen post-2000 poem "
         f"(in the exam this is printed in the source booklet; for practice, your teacher can give you one, or use a poem from the anthology you know less well). "
         f"Compare the methods both poets use to {focus}.")
    return _q("potd", "A", "potd30", 30, t, points + ["4 Comparison of the two poems throughout, with links and contrasts in methods and ideas."], d, 18)


def PO(topic, text, points, d=4):
    return _q(topic, "B", "poetry30", 30, f"{text} You must relate your discussion to relevant contextual factors.", points, d, 18)


def NEA(focus, points):
    t = (f"Coursework planning task: {focus} Write a comparative essay of 2500–3000 words on two literary texts not set for the examination "
         "(Component 4).")
    return _q("coursework", "C", "nea60", 60, t, points, 4, 14)
