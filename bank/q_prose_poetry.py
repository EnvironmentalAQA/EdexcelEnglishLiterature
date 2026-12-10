"""Components 2, 3 and 4 practice bank: comparative prose (40), Poems of the Decade comparison (30), poet/movement essays (30) and coursework
planning tasks (60).  Named poems are those Pearson prints in its own questions on the specified selections."""
from bank.lit import PR, PD, PO, NEA

_P = {
    "childhood": ["present the loss of innocence", "explore the influence of adults on children", "use a child's perspective to shape the reader's response",
                  "present education and learning", "present the relationship between children and society", "explore guilt and its consequences in childhood"],
    "colonisation": ["present the abuse of power", "explore identity and belonging", "present journeys and their significance",
                     "explore the relationship between individuals and the state", "present resistance", "use narrative voice to explore colonial attitudes"],
    "crime": ["present the detective or investigator", "explore the causes of crime", "present secrets and their discovery",
              "create suspense", "present justice and its limits", "present victims of crime"],
    "science": ["present the dangers of scientific ambition", "explore what it means to be human", "present the control of individuals",
                "present the natural world", "explore responsibility", "use setting to explore ideas about society"],
    "supernatural": ["present the past returning", "create a sense of dread", "explore desire and transgression",
                     "present houses and settings", "present the unexplained", "use narrative structure to create uncertainty"],
    "women-society": ["present marriage", "explore female independence", "present the constraints placed on women",
                      "present relationships between women", "explore the consequences of transgression", "use place and setting"],
}
_POTD = [("History", "John Burnside", "explore the effect of public events on private lives"), ("The Gun", "Vicki Feaver", "present the effects of violence"),
         ("Out of the Bag", "Seamus Heaney", "explore childhood memory"), ("The Lammas Hireling", "Ian Duhig", "present guilt"),
         ("A Minor Role", "U A Fanthorpe", "present illness and care"), ("Eat Me", "Patience Agbabi", "explore power in relationships"),
         ("Material", "Ros Barber", "explore the passing of time"), ("Genetics", "Sinéad Morrissey", "present family and inheritance")]
_B = {
    "medieval-drama": ["Explore the presentation of sin in a prescribed extract of your choice and in one other extract of similar length from any of the poetic dramas.",
                       "Explore the presentation of God's power in one extract from the poetic dramas and one other extract of similar length.",
                       "Explore the use of comedy in one extract from the poetic dramas and one other extract of similar length.",
                       "Explore the presentation of death in Everyman, referring to one extract and one other of similar length."],
    "chaucer": ["Explore the ways in which Chaucer presents authority and experience in The Wife of Bath's Prologue and Tale, by referring to lines 1–34 and one other extract of similar length.",
                "Explore the ways in which Chaucer presents marriage as a power struggle in The Wife of Bath's Prologue and Tale, referring to lines 193–223 and one other extract of similar length.",
                "Explore the ways in which Chaucer uses the tale to reflect the prologue in The Wife of Bath's Prologue and Tale, referring to lines 857–890 and one other extract of similar length.",
                "Explore the presentation of the Wife's husbands in The Wife of Bath's Prologue and Tale, referring to lines 453–502 and one other extract of similar length."],
    "metaphysicals": ["Explore the ways in which poets present love in The Flea by John Donne and one other poem.", "Explore the ways in which faith is presented in The Collar by George Herbert and one other poem.",
                      "Explore the ways in which time is presented in To His Coy Mistress by Andrew Marvell and one other poem.", "Explore the ways in which friendship is presented in Orinda to Lucasia by Katherine Philips and one other poem."],
    "donne": ["Explore the ways in which Donne presents love in Love's Growth and one other poem.", "Explore the ways in which Donne presents death in A Nocturnal upon St Lucy's Day and one other poem.",
              "Explore the ways in which Donne presents faith in A Hymn to God the Father and one other poem.", "Explore the ways in which Donne presents anger in The Apparition and one other poem."],
    "romantics": ["Explore the ways in which nature is presented in Lines Composed a Few Miles above Tintern Abbey by Wordsworth and one other poem.",
                  "Explore the ways in which art is presented in Ode on a Grecian Urn by John Keats and one other poem.",
                  "Explore the ways in which childhood is presented in Songs of Innocence: Holy Thursday by William Blake and one other poem.",
                  "Explore the ways in which loss is presented in So We'll Go no more A Roving by Lord Byron and one other poem."],
    "keats": ["Explore the ways in which Keats presents beauty in Ode to a Nightingale and one other poem.", "Explore the ways in which Keats presents love in The Eve of St Agnes and one other poem.",
              "Explore the ways in which Keats presents the natural world in On the Sea and one other poem.", "Explore the ways in which Keats presents rest and escape in To Sleep and one other poem."],
    "victorians": ["Explore the ways in which poets present death in Drummer Hodge by Thomas Hardy and one other poem.", "Explore the ways in which love is presented in Maud: I.xi 'O let the solid ground' by Alfred Tennyson and one other poem.",
                   "Explore the ways in which ageing is presented in 'I Look into My Glass' by Thomas Hardy and one other poem.", "Explore the ways in which joy is presented in The Best Thing in the World by Elizabeth Barrett Browning and one other poem."],
    "rossetti": ["Explore the ways in which Rossetti presents love in Twice and one other poem.", "Explore the ways in which Rossetti presents memory in Memory and one other poem.",
                 "Explore the ways in which Rossetti presents faith in As froth on the face of the deep and one other poem.", "Explore the ways in which Rossetti presents temptation in Babylon the Great and one other poem."],
    "modernism": ["Explore the ways in which poets present nature in Mowing by Robert Frost and one other poem.", "Explore the ways in which poets present choice in Stopping by Woods on a Snowy Evening by Robert Frost and one other poem.",
                  "Explore the ways in which love is presented in Lullaby by Auden and one other poem.", "Explore the ways in which poets experiment with form in in Just by Cummings and one other poem."],
    "eliot": ["Explore the ways in which Eliot presents the city in Preludes and one other poem.", "Explore the ways in which Eliot presents time in Rhapsody on a Windy Night and one other poem.",
              "Explore the ways in which Eliot presents emptiness in The Hollow Men and one other poem.", "Explore the ways in which Eliot presents relationships in The Waste Land II. A Game of Chess and one other poem."],
    "movement": ["Explore the ways in which death is presented in Nothing to be Said by Philip Larkin and one other poem.", "Explore the ways in which suffering is presented in Answers by Elizabeth Jennings and one other poem.",
                 "Explore the ways in which conformity is presented in Metamorphosis by Peter Porter and one other poem.", "Explore the ways in which the natural world is presented in The Wasps' Nest by George Macbeth and one other poem."],
    "larkin": ["Explore the ways in which Larkin presents hope in Born Yesterday and one other poem.", "Explore the ways in which Larkin presents freedom in Wires and one other poem.",
               "Explore the ways in which Larkin presents memory in Lines on a Young Lady's Photograph Album and one other poem.", "Explore the ways in which Larkin presents belonging in Places, Loved Ones and one other poem."],
}
_BPTS = {
    "medieval-drama": "3 The mystery cycles and Everyman in late medieval religious culture; guild performance; theology of salvation.",
    "chaucer": "3 Medieval antifeminism (Jerome), estates satire, the Arthurian romance, Chaucer's narrative frame.",
    "metaphysicals": "3 Seventeenth-century religious conflict, new science, patronage and manuscript circulation.",
    "donne": "3 Donne's Catholic background, conversion and preaching; the conceit; love poetry and divine poetry.",
    "romantics": "3 Revolution, nature, the imagination; Lyrical Ballads; second-generation Romantics.",
    "keats": "3 Keats's illness and early death, his letters (negative capability), classical myth.",
    "victorians": "3 Faith and doubt, industrial change, the dramatic monologue, women poets.",
    "rossetti": "3 Anglo-Catholic faith, Pre-Raphaelite circle, renunciation and sisterhood.",
    "modernism": "3 First World War aftermath, experiment with form, American and British modernisms.",
    "eliot": "3 Post-war crisis, urban alienation, mythic method, Eliot's conversion.",
    "movement": "3 Post-war Britain, anti-romantic plain style, irony and the ordinary.",
    "larkin": "3 Post-war England, provincial life, religion and secularism, Larkin's library life.",
}

QUESTIONS = []
for slug, focuses in _P.items():
    for f in focuses:
        QUESTIONS.append(PR(slug, f, ["1 An argument that answers the question with apt textual references from both texts.",
                                      "Narrative methods: voice, structure, setting and symbolism in each text.",
                                      "3 Contexts of production and reception for both texts – pre-1900 and post-1900."]))
for poem, poet, focus in _POTD:
    QUESTIONS.append(PD(poem, poet, focus, ["1 A coherent comparative argument about both poems.", "Close analysis of form, voice, imagery and structure in each poem."]))
for slug, qs in _B.items():
    for q in qs:
        QUESTIONS.append(PO(slug, q, ["1 A relevant argument about the named poem or extract and a well-chosen second text.",
                                      "Analysis of language, form and structure in both.", _BPTS[slug]]))
for focus in ["Compare how two texts present power and resistance.", "Compare how two texts explore memory and identity.",
              "Compare how two texts from different periods present the outsider.", "Compare how two texts explore the relationship between people and place."]:
    QUESTIONS.append(NEA(focus, ["1 A clear, sustained comparative argument with a title framed as a question.", "Close analysis of methods in both texts.",
                                 "3 Contexts of production and reception.", "4 Connections running throughout.", "5 Critical views engaged with and evaluated."]))
