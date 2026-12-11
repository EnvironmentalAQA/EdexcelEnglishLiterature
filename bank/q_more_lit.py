"""Extra practice for every 9ET0 topic, in the same Pearson-style formats as the main bank (level grids from bank.lit)."""
from bank.lit import SH, DR, PR, PD, PO

QUESTIONS = []
_S = {
    "antony-cleopatra": ("Explore the presentation of loyalty and betrayal in Antony and Cleopatra.", ["Enobarbus's desertion and death; Cleopatra's flight at Actium; Antony's men.", "3 Roman honour and Jacobean ideas of service."]),
    "hamlet": ("Explore the presentation of performance and pretence in Hamlet.", ["The antic disposition; the players; The Mousetrap; Claudius's public face.", "3 Elizabethan theatre and anti-theatrical writing."]),
    "king-lear": ("Explore the significance of the storm in King Lear.", ["Pathetic fallacy; Lear's 'unaccommodated man'; the hovel; the Fool's disappearance.", "3 Divine order and natural disorder."]),
    "othello": ("Explore the presentation of reputation in Othello.", ["Cassio's lament; Iago's 'good name' speech; Othello's final speech.", "3 Honour culture and military status."]),
    "midsummer": ("Explore the presentation of authority in A Midsummer Night's Dream.", ["Theseus and Egeus; Oberon and Titania; Puck's mistakes.", "3 Elizabethan patriarchy and the monarch."]),
    "measure": ("Explore the presentation of the Duke in Measure for Measure.", ["Disguise; the bed-trick; the final judgements and proposal.", "3 James I's Basilikon Doron."]),
    "taming": ("Explore the presentation of role-play and disguise in The Taming of the Shrew.", ["The Induction; Lucentio and Tranio; Petruchio's performances.", "3 Early modern theatre and boy actors."]),
    "twelfth-night": ("Explore the presentation of melancholy in Twelfth Night.", ["Orsino's opening; Olivia's mourning; Feste's songs; Antonio.", "3 Elizabethan ideas of melancholy as fashion and illness."]),
}
for slug, (focus, pts) in _S.items():
    QUESTIONS.append(SH(slug, None, focus, ["1 A clear argument across the whole play."] + pts))

_D = {
    "les-blancs": [("Explore the presentation of Charlie Morris in Les Blancs.", ["Liberal sympathy; his debates with Tshembe.", "3 Western journalism and decolonisation."]),
                   ("Explore Hansberry's presentation of family in Les Blancs.", ["Tshembe, Abioseh and Eric; the dead father.", "3 Colonialism and divided loyalties."])],
    "faustus": [("Explore Marlowe's presentation of Mephistopheles in Doctor Faustus.", ["Torment; honesty about hell; temptation.", "3 Reformation theology."]),
                ("Explore the presentation of pride in Doctor Faustus.", ["Opening soliloquy; the pact; final scene.", "3 Renaissance humanism and hubris."])],
    "duchess-malfi": [("Explore Webster's presentation of Ferdinand in The Duchess of Malfi.", ["Obsession; lycanthropy; the dead man's hand.", "3 Jacobean court and aristocratic honour."]),
                      ("Explore the presentation of madness in The Duchess of Malfi.", ["The madmen; Ferdinand's lycanthropy; the Duchess's endurance.", "3 Jacobean attitudes to madness."])],
    "streetcar": [("Explore Williams's presentation of Stella in A Streetcar Named Desire.", ["Her desire for Stanley; her final choice.", "3 Post-war marriage and gender roles."]),
                  ("Explore the presentation of light and darkness in A Streetcar Named Desire.", ["The paper lantern; Mitch's exposure of Blanche.", "3 Plastic theatre."])],
    "earnest": [("Explore the presentation of identity in The Importance of Being Earnest.", ["Names; the handbag; Bunburying.", "3 Victorian respectability and Wilde's double life."]),
                ("Explore Wilde's presentation of Cecily and Gwendolen in The Importance of Being Earnest.", ["The tea scene; diaries; desire for 'Ernest'.", "3 The New Woman."])],
    "rover": [("Explore the presentation of masks and disguise in The Rover.", ["Carnival; Hellena's breeches role.", "3 Restoration theatre."]),
              ("Explore Behn's presentation of Blunt in The Rover.", ["Gulling by Lucetta; violence.", "3 English gentry abroad."])],
    "sweat": [("Explore the presentation of Stan in Sweat.", ["Bar owner; injury; witness to change.", "3 Industrial labour and injury."]),
              ("Explore Nottage's presentation of violence in Sweat.", ["The build-up; aftermath in 2008.", "3 Economic despair."])],
    "godot": [("Explore the presentation of hope in Waiting for Godot.", ["The boy's message; the tree's leaves.", "3 Existentialism."]),
              ("Explore Beckett's use of setting in Waiting for Godot.", ["A country road, a tree, evening.", "3 Post-war landscape."])],
}
for slug, qs in _D.items():
    for focus, pts in qs:
        QUESTIONS.append(DR(slug, focus, pts + ["1 A clear argument with precise references to the play as drama (staging, dialogue, structure)."]))

for slug, f in [("childhood", "present the consequences of adult choices for children"), ("colonisation", "present the outsider"),
                ("crime", "present guilt"), ("science", "present the consequences of knowledge"),
                ("supernatural", "present the power of the past"), ("women-society", "present women's voices")]:
    QUESTIONS.append(PR(slug, f, ["1 An argument that answers the question with apt textual references from both texts.",
                                  "Narrative methods: voice, structure, setting and symbolism in each text.",
                                  "3 Contexts of production and reception for both texts – pre-1900 and post-1900."]))

for poem, poet, focus in [("The Map Woman", "Carol Ann Duffy", "explore identity and place"), ("On Her Blindness", "Julia Copus", "present loss")]:
    QUESTIONS.append(PD(poem, poet, focus, ["1 A coherent comparative argument about both poems.", "Close analysis of form, voice, imagery and structure in each poem."]))

_B = {
    "medieval-drama": ["Explore the presentation of the shepherds in one extract from the poetic dramas and one other extract of similar length.",
                       "Explore the presentation of fellowship and desertion in Everyman, referring to one extract and one other of similar length."],
    "chaucer": ["Explore the ways in which Chaucer presents the loathly lady in The Wife of Bath's Tale, referring to one extract and one other extract of similar length.",
                "Explore the ways in which Chaucer presents the Wife's use of learning and argument, referring to one extract and one other extract of similar length."],
    "metaphysicals": ["Explore the ways in which poets present death in Death be not proud by John Donne and one other poem.",
                      "Explore the ways in which poets use argument to persuade in one poem from the selection and one other poem."],
    "donne": ["Explore the ways in which Donne presents separation in A Valediction: Forbidding Mourning and one other poem.",
              "Explore the ways in which Donne presents the relationship between body and soul in The Ecstasy and one other poem."],
    "romantics": ["Explore the ways in which poets present the imagination in Kubla Khan by Coleridge and one other poem.",
                  "Explore the ways in which political protest is presented in London by William Blake and one other poem."],
    "keats": ["Explore the ways in which Keats presents transience in To Autumn and one other poem.",
              "Explore the ways in which Keats presents enchantment in La Belle Dame sans Merci and one other poem."],
    "victorians": ["Explore the ways in which poets present the speaker's character in My Last Duchess by Robert Browning and one other poem.",
                   "Explore the ways in which poets present faith and doubt in Dover Beach by Matthew Arnold and one other poem."],
    "rossetti": ["Explore the ways in which Rossetti presents sisterhood in Goblin Market and one other poem.",
                 "Explore the ways in which Rossetti presents death in Remember and one other poem."],
    "modernism": ["Explore the ways in which poets present the modern city in one poem from the selection and one other poem.",
                  "Explore the ways in which poets use precise, concentrated images in one poem from the selection and one other poem."],
    "eliot": ["Explore the ways in which Eliot presents indecision in The Love Song of J. Alfred Prufrock and one other poem.",
              "Explore the ways in which Eliot presents spiritual journeys in Journey of the Magi and one other poem."],
    "movement": ["Explore the ways in which ordinary life is presented in one poem by Kingsley Amis and one other poem.",
                 "Explore the ways in which the past is presented in one poem by Donald Davie and one other poem."],
    "larkin": ["Explore the ways in which Larkin presents religion and belief in High Windows and one other poem.",
               "Explore the ways in which Larkin presents death in Ambulances and one other poem."],
}
_CTX = {"medieval-drama": "3 Late medieval religious culture and guild performance.", "chaucer": "3 Medieval antifeminism and estates satire.",
        "metaphysicals": "3 Seventeenth-century faith, science and wit.", "donne": "3 Donne's Catholic background and later ministry.",
        "romantics": "3 Revolution, nature and the imagination.", "keats": "3 Keats's illness and negative capability.",
        "victorians": "3 Victorian faith and doubt; the dramatic monologue.", "rossetti": "3 Anglo-Catholic faith and the Pre-Raphaelites.",
        "modernism": "3 Post-war experiment and urban change.", "eliot": "3 Post-war crisis and Eliot's conversion.",
        "movement": "3 Post-war Britain and the plain style.", "larkin": "3 Post-war England and secularism."}
for slug, qs in _B.items():
    for q in qs:
        QUESTIONS.append(PO(slug, q, ["1 A relevant argument about the named poem or extract and a well-chosen second text.",
                                      "Analysis of language, form and structure in both.", _CTX[slug]]))
