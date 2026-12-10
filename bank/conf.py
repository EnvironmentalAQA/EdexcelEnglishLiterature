"""Everything specific to this site (Pearson Edexcel A level English Literature, 9ET0) that the shared generator needs."""
import json, os, re
from bank.topics import TOPICS, BY_SLUG, SECTIONS

BOARD, BOARD_SITE = "Pearson", "qualifications.pearson.com"
COPY = "© Pearson Education Ltd"
QUAL, SUBJ, CODE = "A level", "English Literature", "9ET0"
TITLE = "Edexcel A level English Literature"
BRAND = "Edexcel English Literature · 9ET0"
QUALNAME = "Pearson Edexcel A level English Literature (9ET0)"
PREFIX = "edxlit:"
SLUG = "english-literature"
MIN_PER_MARK = 2.2                      # 135 minutes for 60 marks
RATE_TEXT = "Pearson's rate, about 2¼ minutes per mark"
MATERIALS_URL = "https://qualifications.pearson.com/en/qualifications/edexcel-a-levels/english-literature-2015.coursematerials.html"
SPEC_URL = "https://qualifications.pearson.com/en/qualifications/edexcel-a-levels/english-literature-2015.html"
FOOTER_EXTRA = (" Set texts and anthology poems are referred to, never reproduced: read them in your own edition. Pearson's Paper 3 source "
                "booklets (unseen and anthology poems) are not shown.")
SERIES_ORDER = ["JUN25", "JUN24", "JUN23", "JUN22", "OCT21", "OCT20", "JUN19", "JUN18", "JUN17"]
PAPER_NAME = {"01": "9ET0/01 Drama", "02": "9ET0/02 Prose", "03": "9ET0/03 Poetry"}
OPTION_WORD = "Text"
PAPER_WORD = "Component"
TOPIC_GROUP_PILL = False
KINDS = ("shakes35", "drama25", "prose40", "potd30", "poetry30", "nea60")
FILE_RE = r"EDX-9ET0-(01|02|03)-(QP|MS|ER)-([A-Z0-9]+)\.pdf$"
COPY_OFFICIAL = False                   # link Pearson's PDFs rather than copying ~300 MB into site/
QLAB_X = 62
MS_LAST_PAGES = 3

_man = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "official-papers", "manifest.json")
OFFICIAL_URL = {r["name"]: r["url"] for r in json.load(open(_man))} if os.path.exists(_man) else {}

TOPIC_PAST_NOTE = ("Every Pearson 9ET0 question on this text or option from the public papers (June 2017 to June 2025), newest first, with its "
                   "indicative content from the mark scheme. Difficulty comes from the examiners' reports and the demand of the question.")
INDEX_HERO = ("Every set text and option of the 9ET0 specification – the eight Shakespeare plays, the eight other drama texts, the six prose themes, "
              "Poems of the Decade and all twelve poetry options, plus coursework guidance – with revision notes (context, themes, critics, key moments to "
              "know), quick checks, original exam-style essay questions with indicative content and Pearson-style AO level grids, every real Pearson "
              "question sorted by text with its mark scheme, and mock papers built to each component. No set text or anthology poem is reproduced here.")
INDEX_NOTE = ("Students take all three exams and the coursework, answering on the texts their centre chose: one Shakespeare play and one other drama "
              "(Component 1), two prose texts from one theme (Component 2), and Poems of the Decade plus one poet or movement (Component 3).")
INDEX_JUMP = False
GROUP_SUB = {}
PAST_INTRO = ("Every public 9ET0 paper from June 2017 to June 2025 (October in 2020 and 2021) with mark schemes and examiners' reports. Open a paper "
              "question by question to see each question's text, difficulty and indicative content. The PDFs open at qualifications.pearson.com.")
PAST_NOTE = ("Questions on texts no longer set (The Home Place, The Pitmen Painters) are on the paper pages but not the topic pages. The prose themes are "
             "unchanged even where a text was replaced. June 2026 papers are still behind Pearson's secure login. The October 2021 Paper 3 and the "
             "June 2017–2018 mark schemes are linked as published.")
PAST_COMPACT = False
PAST_ROWS = {1: [("01", "")], 2: [("02", "")], 3: [("03", "")]}
MOCKS_INTRO = ("Practice papers built like Pearson's: every text has two questions and you answer on your own text. Component 1: one Shakespeare essay "
               "(35) and one other-drama essay (25), 60 marks in 2 h 15. Component 2: one comparative prose essay (40) in 1 h 15. Component 3: one Poems of "
               "the Decade comparison (30) and one poet/movement essay (30), 60 marks in 2 h 15.")
MOCK_HOW = "Answer ONE question (EITHER (a) OR (b)) on the text you studied in each section. Every answer is marked by levels against the AOs."
SEARCH_PLACEHOLDER = "e.g. Iago, Blanche, Frankenstein, Larkin, Wife of Bath, guilt, setting"
BUILDER_EXAMPLE = "1A Shakespeare"
BUILDER_DEFAULT = 60
SPEC_NOTE = ("Three exams (30%, 20%, 30%) and a comparative coursework essay (20%). Texts are not taken into the exams (closed book); Component 3 "
             "provides a source booklet with the unseen poem and the named poems.")

TECH = {
    "intro": "How 9ET0 essays are marked by assessment objectives, and what each component rewards.",
    "aos": [("AO1", "articulate informed, personal and creative responses to literary texts, using associated concepts and terminology, and coherent, accurate written expression."),
            ("AO2", "analyse ways in which meanings are shaped in literary texts (language, form and structure)."),
            ("AO3", "demonstrate understanding of the significance and influence of the contexts in which literary texts are written and received."),
            ("AO4", "explore connections across literary texts."),
            ("AO5", "explore literary texts informed by different interpretations.")],
    "aos_note": ("Component 1 Shakespeare: AO1, AO2, AO3, AO5 (critical reading); other drama: AO1, AO2, AO3. Component 2 prose: AO1–AO4 with AO4 "
                 "(comparison) at the centre. Component 3 Section A: AO1, AO2, AO4; Section B: AO1, AO2, AO3. Pearson marks every essay by five levels: "
                 "descriptive → general → clear relevant → discriminating controlled → critical evaluative."),
    "types": [("Explore… / Explore the extent to which… [Shakespeare, 35]", "Build an argument about the play as drama, using close analysis, contexts of writing and reception, and at least one critic from the Shakespeare critical anthology engaged with, not just quoted."),
              ("Explore… [other drama, 25]", "Same analytical method without the critical reading: language, form and dramatic structure, and relevant contexts."),
              ("Compare the ways in which the writers of your two chosen texts… [40]", "Comparison throughout (AO4): themes, narrative methods and contexts set side by side in every paragraph, one text pre-1900."),
              ("Compare the methods both poets use… [Poems of the Decade, 30]", "Read the unseen poem carefully and compare its methods with the named anthology poem: form, voice, imagery, structure."),
              ("Explore the ways in which… in [named poem] and one other poem [30]", "Choose a second poem that lets you compare and contrast; analyse methods and use context to explain meaning.")],
    "sections": [("Writing a top-level literature essay", "<ol><li>Open with a thesis that answers the question – an argument, not a summary.</li>"
                  "<li>Each paragraph: a point about the question, precise references (short quotations you know), analysis of the writer's methods, context that explains the effect, and – where required – a critical view you test.</li>"
                  "<li>Keep the question's key words alive in every paragraph; avoid plot narration.</li><li>End with a judgement that follows from the argument.</li></ol>"
                  "<p>Examiners reward <i>discriminating</i> choices of evidence and an <i>evaluative</i> argument at Level 4–5. Contexts and critics must "
                  "be integrated into the argument, not bolted on.</p>")],
}


def paper_of(code):
    return int(code)


def keep_item(paper, c):
    return True


def check_paper(paper, series, qs):
    marks = [c["marks"] for c in qs]
    want = {"01": [35] * 16 + [25] * 16, "02": [40] * 12, "03": [30] * 26}[paper]
    return marks == want, f"{len(marks)} questions" + ("" if marks == want else f" {marks}")


_HEADS = sorted(((h.lower(), t["slug"]) for t in TOPICS for h in t["heads"]), key=lambda x: -len(x[0]))


def past_topics(it, paper):
    if paper == "03" and (it.get("section") or "").startswith("A"):
        return ["potd"]
    opt = (it.get("option") or "").lower().replace("‑", "-")
    for h, slug in _HEADS:
        if opt.startswith(h.replace("‑", "-")) and BY_SLUG[slug]["papers"] == (int(paper),):
            return [slug]
    return []


def mock_plan(n):
    return [(1, None, n), (2, None, n + 1), (3, None, n)]


def mock_layout(paper, option, n):
    base = {"id": f"P{paper}-{n:02d}", "setname": f"Set {n:02d}", "seed": 500 * paper, "footer": f"9ET0/0{paper} practice set {n:02d}",
            "title": f"Component {paper}", "total": {1: 60, 2: 40, 3: 60}[paper], "minutes": {1: 135, 2: 75, 3: 135}[paper],
            "time": {1: "2 hours 15 minutes", 2: "1 hour 15 minutes", 3: "2 hours 15 minutes"}[paper]}
    base["sub"] = f"{['', 'Drama', 'Prose', 'Poetry'][paper]} · practice set {n:02d} · {base['total']} marks"
    plan, qn = [], 1
    def text_qs(sec, kind, head):
        nonlocal qn
        for i, t in enumerate([t for t in TOPICS if t["module"] == sec]):
            plan.append({"head": head if i == 0 else None, "qid": f"Q{qn}", "kind": kind, "k": 2, "topics": [t["slug"]], "title": t["name"], "distinct": False})
            qn += 1
    if paper == 1:
        text_qs(1, "shakes35", "SECTION A: Shakespeare – answer ONE question, EITHER (a) OR (b), on the play you have studied")
        text_qs(2, "drama25", "SECTION B: Other drama – answer ONE question, EITHER (a) OR (b), on the play you have studied")
    elif paper == 2:
        text_qs(3, "prose40", "Answer ONE question, EITHER (a) OR (b), on the two texts you have studied from your theme (one must be pre-1900)")
    else:
        text_qs(4, "potd30", "SECTION A: Post-2000 specified poetry – answer EITHER (a) OR (b)")
        text_qs(5, "poetry30", "SECTION B: Specified poetry pre- or post-1900 – answer ONE question, EITHER (a) OR (b), on your poet or movement")
    base["plan"] = plan
    return base
