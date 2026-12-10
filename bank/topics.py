"""Pearson Edexcel A level English Literature (9ET0) topic tree: one topic per set text, prose theme or poetry option.

Component 1 Drama (9ET0/01, 2 h 15, 60 marks, 30%): Section A one Shakespeare essay (35 marks, with ideas from the Shakespeare
critical anthology); Section B one essay on another play (25 marks).  Each text has two questions (EITHER/OR).
Component 2 Prose (9ET0/02, 1 h 15, 40 marks, 20%): one comparative essay on two texts from a theme, one pre-1900 (40 marks).
Component 3 Poetry (9ET0/03, 2 h 15, 60 marks, 30%): Section A post-2000 specified poetry – compare an unseen modern poem with a
named poem from Poems of the Decade (30 marks); Section B one essay on a named poem and one other from the chosen poet or
movement (30 marks).
Component 4 Coursework (NEA, 20%): a comparative essay of 2500–3000 words on two texts (60 marks).
Set texts as printed on the June 2024 and June 2025 papers (Les Blancs and Sweat replaced The Home Place and The Pitmen Painters;
Home Fire replaced A Passage to India; The Cutting Season replaced The Murder Room).
"""

SECTIONS = [
    {"n": 1, "name": "Shakespeare", "short": "Shakespeare", "papers": (1,), "letter": "1A", "group": "Component 1: Drama"},
    {"n": 2, "name": "Other drama", "short": "Other drama", "papers": (1,), "letter": "1B", "group": "Component 1: Drama"},
    {"n": 3, "name": "Prose themes", "short": "Prose", "papers": (2,), "letter": "2", "group": "Component 2: Prose"},
    {"n": 4, "name": "Post-2000 specified poetry", "short": "Poems of the Decade", "papers": (3,), "letter": "3A", "group": "Component 3: Poetry"},
    {"n": 5, "name": "Specified poetry pre- or post-1900", "short": "Poets and movements", "papers": (3,), "letter": "3B", "group": "Component 3: Poetry"},
    {"n": 6, "name": "Coursework (non-examined assessment)", "short": "Coursework", "papers": (), "letter": "4", "group": "Component 4: Coursework"},
]
MODULES = SECTIONS
OPTIONS, OPTION_NAME, OPTION_GROUP, HEADING = {}, {}, {}, {}
REQUIRED_PRACTICALS = []

# code, slug, name, section, summary, headings printed on the papers (prefix match, case-insensitive)
_T = [
    ("S1", "antony-cleopatra", "Antony and Cleopatra", 1, "Shakespeare tragedy: Rome and Egypt, love and politics, Cleopatra's theatricality, Antony's divided identity, honour and reputation, the play's sweeping structure and its double tragic ending.", ["Antony and Cleopatra"]),
    ("S2", "hamlet", "Hamlet", 1, "Shakespeare tragedy: revenge and delay, madness real and feigned, corruption in Denmark, Gertrude and Ophelia, death and the afterlife, theatre and performance.", ["Hamlet"]),
    ("S3", "king-lear", "King Lear", 1, "Shakespeare tragedy: kingship and its division, filial ingratitude, nature and the natural order, blindness and insight, the Fool, suffering and redemption, the bleak ending.", ["King Lear"]),
    ("S4", "othello", "Othello", 1, "Shakespeare tragedy: Iago's manipulation, jealousy, race and the outsider in Venice, Desdemona and gender, honesty and reputation, the shift from Venice to Cyprus.", ["Othello"]),
    ("S5", "midsummer", "A Midsummer Night's Dream", 1, "Shakespeare comedy: love's irrationality, Athens and the forest, the fairies and magic, the mechanicals and the play within the play, order and disorder, marriage.", ["A Midsummer Night"]),
    ("S6", "measure", "Measure for Measure", 1, "Shakespeare problem comedy: justice and mercy, Angelo's hypocrisy, Isabella's chastity, the disguised Duke, sex and the law in Vienna, the ambiguous ending.", ["Measure for Measure"]),
    ("S7", "taming", "The Taming of the Shrew", 1, "Shakespeare comedy: the Sly induction, Kate and Petruchio, marriage as economic exchange, disguise and role-play, Kate's final speech and how to read it.", ["The Taming of the Shrew"]),
    ("S8", "twelfth-night", "Twelfth Night", 1, "Shakespeare comedy: disguise and gender, desire and melancholy, Malvolio's gulling, festivity and its limits, Feste, and the darker notes of the ending.", ["Twelfth Night"]),
    ("D1", "les-blancs", "Les Blancs (Lorraine Hansberry)", 2, "Colonial rule in an unnamed African country; Tshembe's choice between exile and struggle; the mission, Charlie Morris and liberal guilt; violence and resistance; the silent Woman.", ["Les Blancs"]),
    ("D2", "faustus", "Doctor Faustus (Christopher Marlowe)", 2, "Ambition and the limits of knowledge; damnation and repentance; the pact with Lucifer; Mephistopheles; comic subplots; the Renaissance and Reformation context.", ["Doctor Faustus"]),
    ("D3", "duchess-malfi", "The Duchess of Malfi (John Webster)", 2, "The Duchess's secret marriage; her brothers' corruption and violence; Bosola as malcontent and agent; the court, power and status; death and Jacobean tragic style.", ["The Duchess of Malfi"]),
    ("D4", "streetcar", "A Streetcar Named Desire (Tennessee Williams)", 2, "Blanche and Stanley; the Old South against the new America; desire and death; illusion and reality; plastic theatre, music and lighting; Stella's choice.", ["A Streetcar Named Desire"]),
    ("D5", "earnest", "The Importance of Being Earnest (Oscar Wilde)", 2, "Wilde's comedy of manners: Bunburying and double lives; Lady Bracknell and Victorian marriage; triviality and seriousness; epigrams; identity and the handbag plot.", ["The Importance of Being Earnest"]),
    ("D6", "rover", "The Rover (Aphra Behn)", 2, "Restoration comedy: carnival in Naples; Willmore the libertine; Hellena, Florinda and Angellica Bianca; marriage, money and female choice; exile and the Cavalier context.", ["The Rover"]),
    ("D7", "sweat", "Sweat (Lynn Nottage)", 2, "Reading, Pennsylvania, 2000 and 2008: deindustrialisation and the loss of work; friendship broken by race and class; the bar as a community; the violence and its aftermath.", ["Sweat"]),
    ("D8", "godot", "Waiting for Godot (Samuel Beckett)", 2, "Theatre of the Absurd: waiting and the search for meaning; Vladimir and Estragon; Pozzo and Lucky and power; repetition, circular structure, comedy and despair.", ["Waiting for Godot"]),
    ("P1", "childhood", "Childhood", 3, "What Maisie Knew (Henry James) and Hard Times (Charles Dickens) [pre-1900]; Atonement (Ian McEwan) and The Color Purple (Alice Walker) [post-1900]. Innocence and experience, education, adult failure, perspective.", ["Childhood"]),
    ("P2", "colonisation", "Colonisation and its Aftermath", 3, "Heart of Darkness (Joseph Conrad) and The Adventures of Huckleberry Finn (Mark Twain) [pre-1900]; Home Fire (Kamila Shamsie) and The Lonely Londoners (Sam Selvon) [post-1900]. Power, race, identity, belonging.", ["Colonisation"]),
    ("P3", "crime", "Crime and Detection", 3, "Lady Audley's Secret (Mary Elizabeth Braddon) and The Moonstone (Wilkie Collins) [pre-1900]; The Cutting Season (Attica Locke) and In Cold Blood (Truman Capote) [post-1900]. Guilt, investigation, secrets, justice.", ["Crime and Detection"]),
    ("P4", "science", "Science and Society", 3, "Frankenstein (Mary Shelley) and The War of the Worlds (H G Wells) [pre-1900]; Never Let Me Go (Kazuo Ishiguro) and The Handmaid's Tale (Margaret Atwood) [post-1900]. Scientific ambition, control, humanity, dystopia.", ["Science and Society"]),
    ("P5", "supernatural", "The Supernatural", 3, "The Picture of Dorian Gray (Oscar Wilde) and Dracula (Bram Stoker) [pre-1900]; The Little Stranger (Sarah Waters) and Beloved (Toni Morrison) [post-1900]. Haunting, the uncanny, desire, the past returning.", ["The Supernatural"]),
    ("P6", "women-society", "Women and Society", 3, "Wuthering Heights (Emily Brontë) and Tess of the D'Urbervilles (Thomas Hardy) [pre-1900]; Mrs Dalloway (Virginia Woolf) and A Thousand Splendid Suns (Khaled Hosseini) [post-1900]. Marriage, freedom, social constraint, voice.", ["Women and Society"]),
    ("A1", "potd", "Poems of the Decade", 4, "Poems of the Decade: An Anthology of the Forward Books of Poetry (2011/2015 editions): compare a named anthology poem with an unseen post-2000 poem. Poets include Armitage, Duffy, Heaney, Motion, Agbabi, Jamie, Burnside, Copus, Doshi and Minhinnick.", ["Post", "Post-2000", "Post‑2000"]),
    ("B1", "medieval-drama", "Medieval Poetic Drama", 5, "Everyman and Medieval Miracle Plays (ed. Cawley) or English Mystery Plays (ed. Happé): the cycle plays and Everyman – God, sin, salvation, comedy and community.", ["Medieval Poetic Drama"]),
    ("B2", "chaucer", "Medieval Poet: Geoffrey Chaucer", 5, "The Wife of Bath's Prologue and Tale: marriage, sovereignty, authority and experience, antifeminist tradition, the Arthurian tale, Chaucer's narrative voices.", ["Medieval Poet"]),
    ("B3", "metaphysicals", "The Metaphysical Poets", 5, "Metaphysical Poetry (ed. Colin Burrow): Donne, Herbert, Marvell, Vaughan, Crashaw, Carew and others – conceits, love, faith, death, argument and wit.", ["The Metaphysical Poets"]),
    ("B4", "donne", "Metaphysical Poet: John Donne", 5, "John Donne Selected Poems: the Songs and Sonnets and Holy Sonnets – love and separation, sex and the soul, death, faith and doubt, the dramatic voice and the conceit.", ["Metaphysical Poet"]),
    ("B5", "romantics", "The Romantics", 5, "English Romantic Verse (ed. David Wright): Blake, Wordsworth, Coleridge, Byron, Shelley, Keats, Clare and others – nature, imagination, the individual, revolution and loss.", ["The Romantics"]),
    ("B6", "keats", "Romantic Poet: John Keats", 5, "Selected Poems: John Keats (ed. John Barnard): the odes, narrative poems and sonnets – beauty and truth, transience, desire, art, nature and mortality.", ["Romantic Poet"]),
    ("B7", "victorians", "The Victorians", 5, "The New Oxford Book of Victorian Verse (ed. Christopher Ricks): Tennyson, Browning, Arnold, the Rossettis, Hardy, Hopkins and others – faith and doubt, love, the city, the dramatic monologue.", ["The Victorians"]),
    ("B8", "rossetti", "Victorian Poet: Christina Rossetti", 5, "Christina Rossetti Selected Poems: love and renunciation, faith, death and remembrance, sisterhood, temptation (Goblin Market), lyric form and repetition.", ["Victorian Poet"]),
    ("B9", "modernism", "Modernism", 5, "The Great Modern Poets (ed. Michael Schmidt): Yeats, Eliot, Pound, Stevens, Williams, Frost, Auden and others – fragmentation, the city, myth, experiment with form.", ["Modernism"]),
    ("B10", "eliot", "Modernist Poet: T S Eliot", 5, "T S Eliot Selected Poems: Prufrock, Preludes, Rhapsody on a Windy Night, The Waste Land, The Hollow Men, Ariel poems – alienation, memory, the city, spiritual crisis.", ["Modernist Poet"]),
    ("B11", "movement", "The Movement", 5, "The Movement selection Pearson prescribes: Larkin, Amis, Jennings, Enright, Davie, Gunn, Conquest and others – plain style, irony, postwar England, everyday life.", ["The Movement"]),
    ("B12", "larkin", "The Movement Poet: Philip Larkin", 5, "Philip Larkin The Whitsun Weddings and High Windows: time, ageing and death, love and isolation, religion, England and change, wry irony and formal control.", ["The Movement Poet"]),
    ("C1", "coursework", "Comparative coursework essay", 6, "Component 4: one comparative essay (2500–3000 words, 60 marks) on two texts not studied for the exams, linked by theme, movement, author or period; AO1–AO5; centre-marked and moderated.", []),
]

TOPICS = []
for i, (code, slug, name, sec, summary, heads) in enumerate(_T):
    s = next(x for x in SECTIONS if x["n"] == sec)
    TOPICS.append({"code": code, "slug": slug, "name": name, "module": sec, "section": s["name"], "summary": summary, "kw": [], "papers": s["papers"],
                   "order": i, "option": None, "group": s["group"], "rps": [], "heads": heads})
BY_SLUG = {t["slug"]: t for t in TOPICS}
assert len(BY_SLUG) == len(TOPICS)

PAPERS = {
    1: {"code": "9ET0/01", "name": "Component 1", "long": "Drama", "marks": 60, "time": "2 hours 15 minutes", "minutes": 135, "weight": "30% of A level",
        "sections": (1, 2), "layout": "Section A: one Shakespeare essay with critical reading (35 marks). Section B: one essay on another drama text (25 marks). Two questions on every text."},
    2: {"code": "9ET0/02", "name": "Component 2", "long": "Prose", "marks": 40, "time": "1 hour 15 minutes", "minutes": 75, "weight": "20% of A level",
        "sections": (3,), "layout": "One comparative essay on two texts from your theme, one of them pre-1900 (40 marks). Two questions per theme."},
    3: {"code": "9ET0/03", "name": "Component 3", "long": "Poetry", "marks": 60, "time": "2 hours 15 minutes", "minutes": 135, "weight": "30% of A level",
        "sections": (4, 5), "layout": "Section A: compare an unseen post-2000 poem with a named poem from Poems of the Decade (30 marks). Section B: one essay on your poet or movement (30 marks)."},
}
for _p in PAPERS.values():
    _p["modules"] = _p["sections"]
