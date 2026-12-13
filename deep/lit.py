"""A* deep dives for Edexcel A-level English Literature (9ET0): dramatic structure, annotated essays,
a worked unseen-poetry method and comparative essay planning."""
from _svg import *


# ---------- Hamlet: the shape of the delay ----------
_HPTS = [(80, 300), (170, 150), (260, 205), (370, 95), (430, 120), (470, 165), (560, 230), (620, 175), (700, 120), (760, 60)]
_HMARK = [
    (170, 150, "1.5 Ghost's command", "red", "above"),
    (260, 205, "2.2 Players: a plan", "blue", "below"),
    (370, 95, "3.2 The Mousetrap", "purple", "above"),
    (430, 120, "3.3 Spares Claudius", "orange", "right"),
    (470, 165, "3.4 Kills Polonius", "red", "below"),
    (620, 175, "4.4 'How all occasions'", "teal", "below"),
    (760, 60, "5.2 Revenge, and death", "red", "left"),
]


def _hm(i, x, y, lab, col, pos):
    dx, dy, anc = {"above": (0, -22, "middle"), "below": (0, 24, "middle"), "right": (12, -10, "start"), "left": (-12, 0, "end")}[pos]
    return g(circle(x, y, 7, col, fo=1), text(x + dx, y + dy, lab, 12, anc, weight="700", fill=C[col]), s=i + 1)


HAMLET = svg(840, 380,
    axes(70, 320, 780, 40, "Acts 1 to 5", "Pressure to act",
         [(130, "Act 1"), (260, "Act 2"), (400, "Act 3"), (560, "Act 4"), (720, "Act 5")]),
    path(smooth(_HPTS), "grey", 3, dash="6 5"),
    *[_hm(i, *m) for i, m in enumerate(_HMARK)],
)
HAMLET_CAPS = [
    "<b>1.5</b>: the Ghost demands revenge. Hamlet's reply already hints at reluctance: <i>“The time is out of joint. O cursed spite, / That ever I was born to set it right!”</i> Revenge is framed as a burden, not a desire.",
    "<b>2.2</b>: pressure drops. Hamlet doubts the Ghost (<i>“The spirit that I have seen / May be a devil”</i>) and invents a test, the play. Delay is rationalised as <b>Protestant caution</b> about purgatorial spirits (AO3).",
    "<b>3.2</b>: the climax of the play's <b>central act</b>. Claudius rises from The Mousetrap: the Ghost's story is confirmed. Hamlet now has certainty, so any further delay cannot be about evidence.",
    "<b>3.3</b>: the clearest chance. <i>“Now might I do it pat, now he is praying.”</i> He refuses, because killing Claudius at prayer might send him to heaven. Dramatic irony: Claudius admits <i>“My words fly up, my thoughts remain below.”</i>",
    "<b>3.4</b>: the impulsive stab through the arras kills Polonius. The paradox of the play: Hamlet can act <b>rashly</b> but not <b>deliberately</b>. This killing triggers the Laertes plot that destroys him.",
    "<b>4.4</b>: Fortinbras's army shames him: <i>“How all occasions do inform against me, / And spur my dull revenge!”</i> A foil scene. Yet he is then shipped to England; the action stalls again.",
    "<b>5.2</b>: revenge happens only when Hamlet surrenders to providence (<i>“The readiness is all”</i>) and Claudius's own plot backfires. A* point: the revenge is <b>reactive</b>, not planned, which complicates the genre's expectations.",
]


# ---------- Othello: Iago's chain of manipulation ----------
_OSTEPS = [
    ("1.1", "Rouses Brabantio:|bestial images", "grey"),
    ("2.3", "Gets Cassio drunk:|brawl, dismissal", "orange"),
    ("3.3", "'Ha! I like not that':|seeds of doubt", "purple"),
    ("3.3", "Handkerchief: Emilia|finds, Iago plants it", "red"),
    ("4.1", "Staged talk about|Bianca: 'proof'", "pink"),
    ("5.2", "Murder, then|revelation", "red"),
]


def _ob(i, act, lab, col):
    x = 75 + i * 138
    return g(box(x, 120, 124, 70, lab, col, 11.5), text(x, 70, act, 13, weight="700", fill=C[col]),
             line(x + 64, 120, x + 74, 120, "ink", 2) if i < 5 else "", s=i + 1)


OTHELLO = svg(840, 300,
    text(420, 30, "How Iago turns suspicion into 'ocular proof'", 15, weight="700"),
    *[_ob(i, *s) for i, s in enumerate(_OSTEPS)],
    g(path("M75,170 C75,240 765,240 765,170", "red", 2, arrow=True, dash="6 4"),
      text(420, 255, "Each step uses another character as an unknowing instrument (Roderigo, Cassio, Emilia, Bianca)", 12, weight="700", fill=C["red"]), s=6),
)
OTHELLO_CAPS = [
    "<b>1.1</b>: Iago works from the dark, through Roderigo, with animal imagery: <i>“an old black ram / Is tupping your white ewe.”</i> His method is set from the first scene: provoke others to act while he stays hidden.",
    "<b>2.3</b>: Cassio is made drunk and fights. Iago appears loyal (<i>“I had rather have this tongue cut from my mouth”</i>) while ruining him. Then he advises Cassio to plead through Desdemona: the trap for 3.3.",
    "<b>3.3, the temptation scene</b>: <i>“Ha! I like not that.”</i> Iago hints rather than asserts, making Othello do the work of imagining. He names the danger he creates: <i>“O, beware, my lord, of jealousy; / It is the green-eyed monster.”</i>",
    "<b>3.3</b>: the handkerchief, Othello's first gift to Desdemona, is found by Emilia and passed to Iago, who plants it with Cassio. <i>“Trifles light as air / Are to the jealous confirmations strong.”</i>",
    "<b>4.1</b>: Othello eavesdrops as Cassio laughs about Bianca, believing it is Desdemona. His verse collapses into prose and fragments: <i>“Pish! Noses, ears, and lips.”</i> Compare the poised <i>“Keep up your bright swords, for the dew will rust them”</i> (1.2).",
    "<b>5.2</b>: Othello kills Desdemona; Emilia exposes Iago and is killed. Iago refuses to explain: <i>“From this time forth I never will speak word.”</i> Coleridge's famous phrase, the <i>“motive-hunting of motiveless malignity”</i>, starts here.",
]


# ---------- Unseen poetry: a worked annotation (original poem written for this guide) ----------
POEM = [
    "My father kept his tools in rows,",
    "each spanner hung by its own shadow",
    "he'd painted on the garage wall,",
    "so anything not home would show.",
    "",
    "Now the shadows hang alone.",
    "I bring them nothing back. I stand",
    "and read the shapes of what is gone",
    "like someone learning braille by hand.",
]


def _pl(i, s):
    return text(60, 70 + i * 30, s, 15, "start", cls="poem") if s else ""


def _hlr(y, h, col, n, w=300, dash=None):
    d = ' stroke-dasharray="5 4"' if dash else ""
    return f'<rect x="50" y="{y}" width="{w}" height="{h}" rx="6" fill="{C[col]}" fill-opacity=".12" stroke="{C[col]}"{d} data-only="{n}"/>'


UNSEEN = svg(840, 360,
    text(60, 32, "Unseen practice poem (written for this guide)", 13, "start", cls="mu"),
    _hlr(55, 122, "blue", 1), _hlr(205, 32, "red", 2),
    _hlr(85, 32, "purple", 3, dash=True), _hlr(205, 32, "purple", 3, dash=True),
    _hlr(235, 62, "orange", 4), _hlr(295, 32, "green", 5),
    *[_pl(i, s) for i, s in enumerate(POEM)],
    g(text(400, 100, "1. Stanza 1: past tense, the father's|ordered world (rhyme: rows / show)", 12, "start", weight="700", fill=C["blue"]), s=1),
    g(text(400, 155, "3. Extended image: painted 'shadows' become|the outline of absence (the father himself)", 12, "start", weight="700", fill=C["purple"]), s=3),
    g(text(400, 210, "2. VOLTA: 'Now' shifts to present grief;|short, end-stopped line", 12, "start", weight="700", fill=C["red"]), s=2),
    g(text(400, 262, "4. Enjambment + caesura ('back. I stand / and|read'): hesitant, broken movement of grief", 12, "start", weight="700", fill=C["orange"]), s=4),
    g(text(400, 315, "5. Final simile: touch replaces sight;|grief as a new language, learned slowly", 12, "start", weight="700", fill=C["green"]), s=5),
)
UNSEEN_CAPS = [
    "<b>Read for situation first</b>: who speaks, to whom, when? Stanza 1 is a memory in the past tense. Regular line lengths and the rhyme <i>rows/show</i> mirror the father's ordered garage.",
    "<b>Find the turn</b>. <i>“Now”</i> shifts time and mood. The line is short and end-stopped, a full stop of loss. Most short lyric poems have a volta; naming it gives your answer a structural spine (AO2).",
    "<b>Track the controlling image</b>. Painted shadows were meant to show a <i>missing tool</i>; now they show a <i>missing person</i>. The poem's idea lives in that transfer.",
    "<b>Zoom in on form</b>: enjambment (<i>“I stand / and read”</i>) and caesura (<i>“back. I stand”</i>) break the movement, so the rhythm enacts hesitant grief. Link every technique to its effect.",
    "<b>Finish with the ending</b>. The braille simile moves from sight to touch: mourning is a slow, physical learning. Now compare: does your anthology poem also turn memory into objects (e.g. Barber's <i>Material</i>)? Use the shared idea as the first sentence of each paragraph (AO4).",
]


# ---------- Comparative prose essay structure ----------
COMP = svg(840, 300,
    text(210, 30, "Block comparison (weaker)", 14, weight="700", fill=C["grey"]),
    box(210, 80, 300, 44, "Text A: all points", "grey", 13),
    box(210, 140, 300, 44, "Text B: all points", "grey", 13),
    box(210, 200, 300, 44, "Short 'similarities' paragraph", "grey", 13),
    text(210, 255, "Comparison arrives late: AO4 is thin", 12, fill=C["grey"], weight="700"),
    text(630, 30, "Integrated comparison (A*)", 14, weight="700", fill=C["green"]),
    *[g(box(630, 80 + i * 60, 340, 44, f"Idea {i + 1}: claim, then Text A ⇄ Text B", "green", 13), s=i + 1) for i in range(3)],
    g(text(630, 255, "Every paragraph is driven by an idea, not a text", 12, fill=C["green"], weight="700"), s=3),
)
COMP_CAPS = [
    "Start each paragraph with a <b>comparative claim</b> about the question, not a text's name. E.g. “Both novels present women's ‘purity’ as a judgement imposed by men rather than a moral fact.”",
    "Weave the texts together inside the paragraph: evidence and method from Text A, then a pivot (<i>whereas, similarly, by contrast, more bleakly</i>) into Text B. Context (AO3) explains <b>why</b> they differ.",
    "Three or four idea-led paragraphs beat six text-led ones. The final paragraph can evaluate which text is more radical or more hopeful, a judgement that lifts the essay into the top band.",
]


DEEP = [
    dict(topic="hamlet", title="The shape of Hamlet's delay",
         intro="Exam questions on Hamlet often turn on <b>delay, action and inaction</b>. Step through the play's structure to see where pressure to act rises and falls, with the quotation and the critical angle at each point.",
         blocks=[
             ("anim", "Pressure to act, scene by scene", HAMLET, HAMLET_CAPS),
             ("h", "Critical views to set against each other (AO5)"),
             ("table", ["Reading", "Critic / tradition", "How to use it"], [
                 ["Delay comes from too much thought", "Coleridge (Romantic criticism)", "Supported by soliloquies, e.g. <i>“conscience does make cowards of us all”</i> (3.1). Challenge it with the rash killing of Polonius."],
                 ["Delay comes from melancholy after his father's death and mother's remarriage", "A. C. Bradley, <i>Shakespearean Tragedy</i> (1904)", "Supported by <i>“O, that this too too solid flesh would melt”</i> (1.2). Risk: treats Hamlet as a real person."],
                 ["The play cannot justify Hamlet's emotion", "T. S. Eliot, “Hamlet and His Problems” (1919), the ‘objective correlative’", "A provocative counter-view: Eliot called the play “most certainly an artistic failure”. Argue against it to show independence."],
                 ["Ophelia as a figure of silenced female madness", "Elaine Showalter, “Representing Ophelia” (1985)", "Use for questions on women, madness or power; compare with Gertrude's limited voice."],
             ]),
             ("essay", "Explore the presentation of action and inaction in Hamlet. (One A* paragraph shown)", [
                 ("Shakespeare presents Hamlet's inaction not as weakness but as the product of a mind that turns every act into a question.", "Opens with a conceptualised argument, not plot. This is the AO1 ‘thesis’ sentence."),
                 ("Even at his clearest opportunity, Hamlet's reasoning outruns his sword: <i>“Now might I do it pat, now he is praying”</i> moves from the decisive monosyllables of <i>“do it pat”</i> to a theological objection that Claudius might be sent <i>“to heaven”</i>.", "Close analysis of language and sound (AO2) embedded in a fluent sentence, with a short, precise quotation."),
                 ("The dramatic irony is crushing: the audience has just heard Claudius confess that <i>“My words fly up, my thoughts remain below”</i>, so Hamlet's caution rests on a false premise.", "Writes about the play <b>as drama</b>, the audience's knowledge, which examiners reward on Component 1."),
                 ("Coleridge's view that Hamlet suffers from an ‘overbalance’ of the contemplative faculty fits this scene, yet it cannot account for 3.4, where he stabs through the arras without a moment's thought. Shakespeare seems less interested in a single cause than in the gap between thinking and acting itself.", "AO5: uses a critic, then tests and qualifies it with counter-evidence. Ends on a personal, evaluative judgement."),
             ], "Top band: a conceptualised argument, precise embedded quotations, the play treated as theatre, and critical views weighed rather than dropped in."),
             ("pitfalls", ["Retelling the plot in sequence instead of arguing.", "Quoting a critic without agreeing, disagreeing or qualifying.", "Ignoring the audience and staging on a drama paper."]),
         ]),
    dict(topic="othello", title="Iago's method: from hint to 'ocular proof'",
         intro="An A* answer on Othello explains <b>how</b> Iago manipulates, through language, timing and other characters, and how Othello's own language changes as a result.",
         blocks=[
             ("anim", "Iago's chain of manipulation", OTHELLO, OTHELLO_CAPS),
             ("table", ["Othello's language", "Example", "What it shows"], [
                 ["1.2: measured, regal blank verse", "<i>“Keep up your bright swords, for the dew will rust them.”</i>", "Calm authority; command without violence."],
                 ["1.3: eloquent storytelling", "<i>“She loved me for the dangers I had passed”</i>", "Identity built on narrative and reputation."],
                 ["4.1: broken prose", "<i>“Pish! Noses, ears, and lips. Is't possible?”</i>", "Iago's poison is linguistic: Othello begins to speak like Iago."],
                 ["5.2: recovered verse, self-fashioning", "<i>“one that loved not wisely but too well”</i>", "F. R. Leavis (1937) saw this as self-dramatising; others read genuine tragic recognition. Weigh both (AO5)."],
             ]),
             ("tip", "Context (AO3): Venice relies on Othello as a military outsider while its senators and Iago use racist language against him. Avoid treating race as only ‘background’; show how the play stages prejudice as a tool Iago exploits."),
             ("check", [("Why does Iago's ‘hinting’ work better than open accusation in 3.3?", "It makes Othello imagine the worst himself, so the suspicion feels like his own discovery rather than Iago's claim."),
                        ("Which critic described Iago's soliloquies as ‘motive-hunting’?", "Samuel Taylor Coleridge.")]),
         ]),
    dict(topic="streetcar", title="Plastic theatre: how Williams stages Blanche's mind",
         intro="Component 1 Section B rewards writing about the play <b>in performance</b>. Williams's ‘plastic theatre’ uses sound, light and objects to externalise Blanche's inner life.",
         blocks=[
             ("table", ["Device", "Where it appears", "Effect and meaning"], [
                 ["The Varsouviana polka", "Plays when Blanche recalls Allan's suicide; stops with a gunshot only she hears", "Expressionist: the audience hears her trauma. Shows guilt as a sound that cannot be switched off."],
                 ["The paper lantern", "Scene 3: she covers the bare bulb. Scene 9: Mitch tears it off. Scene 11: Stanley tears it off again", "Light as truth and exposure; illusion as a fragile cover, removed by men."],
                 ["Bathing", "Repeated throughout; Stanley complains about the bathroom", "Ritual attempt to wash away the past; also a refuge from the shared, cramped flat."],
                 ["The ‘blue piano’", "Stage directions from Scene 1 onwards", "The spirit of New Orleans life; swells at moments of loss or violence."],
                 ["Colour and costume", "Blanche's white clothes, which ‘suggest a moth’, vs Stanley as the ‘gaudy seed-bearer’ in vivid bowling shirts", "White suggests purity she has lost; Stanley's colours, vitality and aggression."],
             ]),
             ("timeline", [("Scene 1", "Stanley's ‘animal joy’; Blanche hides her drinking. Opposition set up in stage directions."),
                           ("Scene 3", "The poker night: violence, then ‘Stell-lahhhhh!’ Stella returns: desire beats reason."),
                           ("Scene 6", "Blanche tells Mitch about Allan; the polka plays. Hope of rescue."),
                           ("Scene 9", "‘I don't want realism. I want magic!’ Mitch exposes her to the light."),
                           ("Scene 10", "‘We've had this date with each other from the beginning!’ The rape."),
                           ("Scene 11", "‘I have always depended on the kindness of strangers.’ Stella chooses not to believe her.")]),
             ("essay", "Explore how Williams presents illusion and reality. (Opening shown)", [
                 ("Williams sets Blanche's illusions against Stanley's brutal ‘realism’, but the play does not simply side with truth: it asks what truth costs, and who is allowed to define it.", "A conceptual thesis that refuses an easy answer."),
                 ("In Scene 9, Blanche's cry <i>“I don't want realism. I want magic!”</i> is undercut visually as Mitch tears the paper lantern from the bulb. The stage image does the work of an argument: exposure is presented as an act of male force, not of honesty.", "Combines quotation with staging (AO2), reading the scene as theatre."),
                 ("For a 1947 audience, Blanche embodies the decaying plantation South of Belle Reve, while Stanley, the urban son of Polish immigrants, speaks for a new, industrial America. Her defeat is therefore historical as well as personal.", "Context (AO3) used to deepen the argument, not bolted on."),
             ], "Strong answers keep returning to the stage: sound, light and objects are Williams's evidence."),
         ]),
    dict(topic="potd", title="A method for the unseen comparison",
         intro="Component 3 Section A pairs an <b>unseen</b> modern poem with an anthology poem. Practise the method on the original poem below, then apply it to the anthology.",
         blocks=[
             ("anim", "Annotating an unseen poem in five passes", UNSEEN, UNSEEN_CAPS),
             ("flow", ["10 minutes: read the unseen twice; five passes (situation, turn, image, form, ending)", "Choose 3 shared ideas linking it to the anthology poem", "Write idea-led paragraphs: claim, both poems, methods, effect", "Conclude: which poem treats the idea more hopefully or more ambiguously?"]),
             ("table", ["Comparative pivot", "Use it to"], [
                 ["Similarly / likewise", "show a shared method or idea"],
                 ["Whereas / by contrast", "make a direct difference within one sentence"],
                 ["More bleakly / more tenderly", "compare tone and attitude, an evaluative difference"],
                 ["Both poets…, but only X…", "shift from similarity to a sharper distinction"],
             ]),
             ("pitfalls", ["Spending too long on the anthology poem you have pre-learned.", "Feature-spotting (‘there is enjambment’) without effect.", "Comparing only at the end of the answer."]),
         ]),
    dict(topic="women-society", title="Writing the comparative prose essay",
         intro="Component 2 is a <b>comparison</b>: the essay is judged on how well the two novels illuminate each other. Here is the A* structure and an annotated paragraph comparing <i>Tess of the d'Urbervilles</i> and <i>A Thousand Splendid Suns</i>.",
         blocks=[
             ("anim", "Block vs integrated comparison", COMP, COMP_CAPS),
             ("essay", "Compare the ways in which writers present women who are judged by society. (One integrated paragraph)", [
                 ("Both novels expose society's judgement of women as a verdict decided before the woman has acted.", "Idea-led opening that answers the question and names no single text."),
                 ("Hardy's subtitle, <i>“A Pure Woman Faithfully Presented”</i>, challenges his Victorian readers directly, and Tess herself recognises the trap: <i>“Once victim, always victim: that's the law!”</i>", "AO2 on authorial method (the subtitle as provocation) and a character's voice."),
                 ("Hosseini gives the same fatalism to Nana, whose warning to Mariam, <i>“Like a compass needle that points north, a man's accusing finger always finds a woman. Always.”</i>, frames the whole novel; the simile makes blame as natural and inevitable as magnetism.", "Integrated pivot to Text B in the same paragraph, with close analysis of the simile (AO4 and AO2)."),
                 ("Yet the endings differ in tone. Hardy closes with bitter irony, <i>“the President of the Immortals… had ended his sport with Tess”</i>, whereas Mariam's execution is reframed as a choice: <i>“a legitimate end to a life of illegitimate beginnings.”</i> Writing in 2007 about Taliban-ruled Afghanistan, Hosseini allows his heroine an agency that Hardy, constrained by the 1890s double standard, grants only through his narrator's anger.", "Evaluative difference supported by context for both texts (AO3) and a judgement about each author's purpose."),
             ], "This is what ‘sustained comparison’ looks like: both texts in every paragraph, with context explaining the differences."),
             ("tip", "Component 2 is open book (clean copies of both novels), but there is little time to search, so learn 10 to 12 short quotations per novel, grouped by theme, so you can drop them into any question."),
         ]),
]
