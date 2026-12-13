"""Revision notes and quick checks for every 9ET0 set text and option.  Notes refer to the texts; nothing is quoted beyond a few words."""
from gen.model import Note, M

NOTES, MCQS = [], []


def T(slug, context, themes, moments, exam, checks, mistakes=()):
    secs = [("Context", context), ("Themes and ideas", themes), ("Moments and methods to know", moments), ("How it is examined", exam)]
    NOTES.append(Note(slug, secs, mistakes=list(mistakes) or ["Retelling the plot instead of analysing methods.", "Context bolted on rather than used to explain meaning.",
                                                              "Quoting at length instead of choosing short, precise references."]))
    for i, (stem, right, wrong, why) in enumerate(checks, 1):
        MCQS.append(M(f"{slug.upper()}-M{i}", slug, stem, [right] + wrong, "A", d=2, why=why))


SHX = ["Component 1 Section A: one of two questions on your play (35 marks).", "AO1, AO2, AO3 and AO5: critical reading from the Shakespeare critical anthology must be engaged with.",
       "Write about the play as drama – staging, structure, dramatic irony."]
DRX = ["Component 1 Section B: one of two questions on your play (25 marks).", "AO1, AO2 and AO3 – no critical reading required.", "Treat the text as a play in performance."]
PRX = ["Component 2: one of two questions on your theme (40 marks), comparing your two texts – one pre-1900.", "AO1–AO4; comparison (AO4) carries real weight.",
       "Open book (clean copies), but time is short: know where key passages are and learn short quotations from both texts."]
POX = ["Component 3 Section B: one of two questions on your poet or movement (30 marks).", "Discuss the named poem and one other of your choice that lets you compare.",
       "AO1, AO2 and AO3."]

# ---------------------------------------------------------------- Shakespeare
T("antony-cleopatra", ["Written c.1606–07; source: Plutarch's Lives in Thomas North's translation.", "Set between 40 and 30 BC: the last years of the Roman Republic before Octavius becomes Augustus."],
  ["Rome versus Egypt; love and politics; honour and reputation; theatricality and spectacle.", "Antony's divided identity; Cleopatra's 'infinite variety'."],
  ["Enobarbus's description of Cleopatra on her barge (2.2).", "Actium and Antony's flight (3.10–11).", "Enobarbus's desertion and death (4.6, 4.9).", "Cleopatra's death with the asp (5.2)."],
  SHX, [("Whose description of Cleopatra on her barge is one of the play's most famous speeches?", "Enobarbus", ["Octavius Caesar", "Charmian", "Lepidus"], "Enobarbus describes the barge in Act 2 Scene 2."),
        ("At which sea battle does Antony follow Cleopatra's fleeing ships?", "Actium", ["Philippi", "Lepanto", "Pharsalus"], "Actium (31 BC), Act 3."),
        ("Which writer's work was Shakespeare's main source for Antony and Cleopatra?", "Plutarch, in Thomas North's translation", ["Holinshed", "Ovid", "Seneca"], "North's Plutarch (1579).")])
T("hamlet", ["Written c.1599–1601; revenge tragedy tradition (Kyd's The Spanish Tragedy).", "Protestant and Catholic beliefs about the afterlife; the Ghost's purgatory."],
  ["Revenge and delay; madness; corruption and disease; mortality; appearance and reality."],
  ["The Ghost's appearance (1.5).", "'To be or not to be' (3.1).", "The Mousetrap (3.2).", "The closet scene and Polonius's death (3.4).", "The graveyard (5.1)."],
  SHX, [("What is the name of the play Hamlet stages to test Claudius's guilt?", "The Mousetrap", ["The Murder of Priam", "The Spanish Tragedy", "Dido and Aeneas"], "Hamlet calls it The Mousetrap (3.2)."),
        ("Who is killed by Hamlet behind the arras?", "Polonius", ["Claudius", "Laertes", "Rosencrantz"], "Polonius dies in the closet scene (3.4)."),
        ("Whose skull does Hamlet hold in the graveyard?", "Yorick's", ["Polonius's", "Old Hamlet's", "Osric's"], "Yorick, the king's jester (5.1).")])
T("king-lear", ["Written c.1605–06; sources include the old play King Leir and Holinshed.", "James I's project to unite England and Scotland gives the division of the kingdom an edge."],
  ["Parents and children; nature and order; blindness and insight; justice and suffering; kingship."],
  ["The love test (1.1).", "Edmund's 'Thou, Nature' soliloquy (1.2).", "The storm (3.2–4).", "Gloucester's blinding (3.7).", "Lear with the dead Cordelia (5.3)."],
  SHX, [("Which daughter refuses to flatter Lear in the love test?", "Cordelia", ["Goneril", "Regan", "Ophelia"], "Cordelia answers 'Nothing' (1.1)."),
        ("Who blinds Gloucester?", "Cornwall", ["Edmund", "Albany", "Oswald"], "Cornwall puts out his eyes, helped by Regan (3.7)."),
        ("What name does Edgar take in disguise?", "Poor Tom", ["Caius", "Cesario", "Ganymede"], "Edgar becomes Poor Tom, a Bedlam beggar.")])
T("othello", ["Written c.1603–04; source: Cinthio's Hecatommithi.", "Venice and the Ottoman threat to Cyprus; Elizabethan attitudes to Moors."],
  ["Jealousy; manipulation; race and the outsider; honour and reputation; gender."],
  ["Iago's opening scheme with Roderigo (1.1).", "Othello's speech to the Senate (1.3).", "The temptation scene (3.3).", "The willow song (4.3).", "Othello's final speech (5.2)."],
  SHX, [("To which island does the action move after Act 1?", "Cyprus", ["Rhodes", "Sicily", "Crete"], "The war with the Turks takes everyone to Cyprus."),
        ("Who picks up Desdemona's handkerchief and gives it to Iago?", "Emilia", ["Bianca", "Cassio", "Roderigo"], "Emilia finds it in 3.3."),
        ("Whose phrase 'motiveless malignity' describes Iago?", "Coleridge", ["Bradley", "Leavis", "Johnson"], "Coleridge's comment on Iago's soliloquies.")])
T("midsummer", ["Written c.1595–96; possibly for a wedding; Ovid's Metamorphoses (Pyramus and Thisbe)."],
  ["Love's irrationality; Athens and the forest; order and disorder; dreams and imagination; theatre."],
  ["Egeus's complaint (1.1).", "The love potion and confusions (2.1–3.2).", "Titania and Bottom (3.1, 4.1).", "Pyramus and Thisbe (5.1)."],
  SHX, [("Who is transformed with an ass's head?", "Bottom", ["Quince", "Flute", "Snout"], "Puck gives Bottom an ass's head (3.1)."),
        ("Which flower's juice causes the confusions of love?", "Love-in-idleness", ["Rosemary", "Rue", "Eglantine"], "Oberon's 'love-in-idleness' (2.1)."),
        ("Whose father demands she marry Demetrius?", "Hermia's", ["Helena's", "Hippolyta's", "Titania's"], "Egeus demands Hermia marry Demetrius.")])
T("measure", ["Written c.1603–04; James I's interest in law and government (Basilikon Doron)."],
  ["Justice and mercy; sex and the law; hypocrisy; power and disguise; the problem-play ending."],
  ["Angelo's appointment (1.1).", "Isabella's pleas (2.2, 2.4).", "Claudio's fear of death (3.1).", "The bed trick and the Duke's return (5.1)."],
  SHX, [("Why is Claudio condemned to death?", "Getting Juliet pregnant before marriage", ["Treason", "Murder", "Theft"], "Angelo revives the law against fornication."),
        ("Who replaces Isabella in Angelo's bed?", "Mariana", ["Juliet", "Mistress Overdone", "Francisca"], "The bed trick with Mariana."),
        ("Which city is the play set in?", "Vienna", ["Venice", "Milan", "Florence"], "Measure for Measure is set in Vienna.")])
T("taming", ["Written c.1590–92; the Induction frames the play as entertainment for Christopher Sly."],
  ["Marriage and money; gender roles; disguise and role-play; performance."],
  ["The Induction.", "Petruchio's arrival and wooing (2.1).", "The wedding and taming (3.2–4.3).", "Kate's final speech (5.2)."],
  SHX, [("Who is the drunken tinker of the Induction?", "Christopher Sly", ["Grumio", "Tranio", "Biondello"], "Christopher Sly is tricked into thinking he is a lord."),
        ("Who is Bianca's father?", "Baptista", ["Vincentio", "Gremio", "Hortensio"], "Baptista Minola of Padua."),
        ("In which city is the main plot set?", "Padua", ["Verona", "Venice", "Mantua"], "The play is set in Padua.")])
T("twelfth-night", ["Written c.1600–01; Twelfth Night was the last night of Christmas festivity."],
  ["Gender and disguise; desire and melancholy; festivity; folly and madness; social ambition."],
  ["Viola's shipwreck and disguise (1.2).", "The letter scene (2.5).", "Malvolio imprisoned (4.2).", "Recognition and Malvolio's exit (5.1)."],
  SHX, [("What name does Viola take in disguise?", "Cesario", ["Sebastian", "Ganymede", "Balthasar"], "Viola becomes Cesario."),
        ("Who writes the forged letter that tricks Malvolio?", "Maria", ["Sir Toby", "Feste", "Fabian"], "Maria imitates Olivia's hand."),
        ("Who is Viola's twin brother?", "Sebastian", ["Antonio", "Orsino", "Valentine"], "Sebastian is rescued by Antonio.")])
# ---------------------------------------------------------------- other drama
T("les-blancs", ["Lorraine Hansberry, staged 1970 (posthumously, adapted by Robert Nemiroff).", "Set in an unnamed African colony during an uprising; response to Genet's Les Nègres."],
  ["Colonialism and resistance; violence; family and identity; liberal guilt."], ["Tshembe's return for his father's funeral.", "Debates with Charlie Morris.", "The Woman's dances.", "The final violence."],
  DRX, [("Who returns from Europe for his father's funeral?", "Tshembe Matoseh", ["Eric", "Charlie Morris", "Abioseh"], "Tshembe is the central character."),
        ("Which American journalist debates with Tshembe?", "Charlie Morris", ["Major Rice", "Dr DeKoven", "Reverend Neilsen"], "Charlie Morris represents liberal opinion.")])
T("faustus", ["Christopher Marlowe, c.1588–92; morality-play structure in a Renaissance tragedy."], ["Ambition; knowledge; damnation and repentance; power."],
  ["Opening soliloquy rejecting learning.", "The pact signed in blood.", "Helen of Troy.", "The final hour."],
  DRX, [("For how many years does Faustus sell his soul?", "Twenty-four", ["Seven", "Twelve", "Forty"], "Twenty-four years of service by Mephistopheles."),
        ("Whose face does Faustus call 'the face that launched a thousand ships'?", "Helen of Troy's", ["Gretchen's", "Dido's", "Cleopatra's"], "Helen is summoned near the end.")])
T("duchess-malfi", ["John Webster, c.1612–14; Jacobean tragedy set in Italy."], ["Corruption; female autonomy; status; death."],
  ["The secret marriage to Antonio.", "Ferdinand's tortures (Act 4).", "The Duchess's death.", "The echo scene."],
  DRX, [("Whom does the Duchess secretly marry?", "Antonio", ["Bosola", "Delio", "Castruchio"], "Antonio, her steward."),
        ("Who is the Duchess's twin brother?", "Ferdinand", ["The Cardinal", "Bosola", "Delio"], "Ferdinand is her twin.")])
T("streetcar", ["Tennessee Williams, 1947; New Orleans; plastic theatre."], ["Desire and death; illusion; masculinity; class and the Old South."],
  ["Blanche's arrival.", "The poker night.", "The birthday party.", "The rape and Blanche's removal."],
  DRX, [("What was the name of Blanche's family plantation?", "Belle Reve", ["Elysian Fields", "Laurel", "Tara"], "Belle Reve has been lost."),
        ("Who is Stella's husband?", "Stanley Kowalski", ["Mitch", "Steve", "Pablo"], "Stanley Kowalski.")])
T("earnest", ["Oscar Wilde, 1895; comedy of manners."], ["Identity; marriage; triviality and seriousness; class."],
  ["Bunburying.", "Lady Bracknell's interview.", "Cecily and Gwendolen.", "The handbag."],
  DRX, [("Where was Jack found as a baby?", "In a handbag at Victoria Station", ["On a doorstep in Belgravia", "In a church", "In Hertfordshire"], "The handbag at Victoria Station."),
        ("What is the name of Algernon's invented friend?", "Bunbury", ["Ernest", "Chasuble", "Lane"], "Bunbury, an invalid.")])
T("rover", ["Aphra Behn, 1677; Restoration comedy set in Naples at carnival."], ["Female choice; libertinism; money and marriage; exile."],
  ["Hellena's plan.", "Angellica's portrait.", "Willmore's pursuit.", "The marriages."],
  DRX, [("Who is the courtesan in The Rover?", "Angellica Bianca", ["Hellena", "Florinda", "Lucetta"], "Angellica Bianca."),
        ("Where is The Rover set?", "Naples", ["Madrid", "Venice", "Paris"], "Naples, at carnival time.")])
T("sweat", ["Lynn Nottage, 2015; Reading, Pennsylvania; Pulitzer Prize 2017."], ["Work; race; friendship; violence."],
  ["2008 parole meetings.", "The bar in 2000.", "Cynthia's promotion.", "The fight."],
  DRX, [("In which town is Sweat set?", "Reading, Pennsylvania", ["Detroit, Michigan", "Flint, Michigan", "Youngstown, Ohio"], "Reading, Pennsylvania."),
        ("Which two years does the play move between?", "2000 and 2008", ["1990 and 2000", "2008 and 2015", "1985 and 1995"], "2000 and 2008.")])
T("godot", ["Samuel Beckett, 1953 (French), 1955 (English); Theatre of the Absurd."], ["Waiting; time; friendship; power; meaning."],
  ["The tree.", "Pozzo and Lucky.", "Lucky's speech.", "The boy's message."],
  DRX, [("Who is Lucky's master?", "Pozzo", ["Vladimir", "Estragon", "Godot"], "Pozzo leads Lucky on a rope."),
        ("What is the only object on the stage besides a stone?", "A tree", ["A lamppost", "A bench", "A door"], "A tree, which grows leaves in Act 2.")])
# ---------------------------------------------------------------- prose
T("childhood", ["Hard Times (Dickens, 1854), What Maisie Knew (Henry James, 1897), Atonement (McEwan, 2001), The Color Purple (Walker, 1982)."],
  ["Innocence and experience; education; adult failure; perspective."], ["Gradgrind's school.", "Maisie's divided parents.", "Briony's misreading.", "Celie's letters."],
  PRX, [("Who wrote What Maisie Knew?", "Henry James", ["Charles Dickens", "Thomas Hardy", "George Eliot"], "Henry James, 1897."),
        ("Celie addresses her letters first to whom in The Color Purple?", "God", ["Nettie", "Shug", "Mr ___"], "Celie writes to God, later to Nettie.")])
T("colonisation", ["Heart of Darkness (Conrad, 1899), Huckleberry Finn (Twain, 1884), The Lonely Londoners (Selvon, 1956), Home Fire (Shamsie, 2017)."],
  ["Power; race; identity; belonging; journeys."], ["Marlow's journey.", "Huck and Jim on the raft.", "Moses in London.", "The Pasha siblings."],
  PRX, [("Who narrates most of Heart of Darkness?", "Marlow", ["Kurtz", "the Manager", "the Russian"], "Marlow tells the story on the Thames."),
        ("Which Greek tragedy does Home Fire reimagine?", "Antigone", ["Medea", "Oedipus Rex", "The Bacchae"], "Sophocles' Antigone.")])
T("crime", ["The Moonstone (Collins, 1868), Lady Audley's Secret (Braddon, 1862), In Cold Blood (Capote, 1966), The Cutting Season (Locke, 2012)."],
  ["Guilt; investigation; secrets; justice."], ["Sergeant Cuff.", "Robert Audley.", "The Clutter murders.", "Belle Vie plantation."],
  PRX, [("Who is the detective in The Moonstone?", "Sergeant Cuff", ["Inspector Bucket", "Robert Audley", "Franklin Blake"], "Sergeant Cuff."),
        ("In Cold Blood is about murders in which US state?", "Kansas", ["Texas", "Ohio", "Nebraska"], "Holcomb, Kansas, 1959.")])
T("science", ["Frankenstein (Shelley, 1818), The War of the Worlds (Wells, 1898), Never Let Me Go (Ishiguro, 2005), The Handmaid's Tale (Atwood, 1985)."],
  ["Ambition; humanity; control; dystopia."], ["The creature's narrative.", "Martian invasion.", "Hailsham.", "Gilead."],
  PRX, [("What is the name of the school in Never Let Me Go?", "Hailsham", ["Gilead", "Lowood", "Kingsmead"], "Hailsham."),
        ("Who narrates The Handmaid's Tale?", "Offred", ["Serena Joy", "Moira", "Ofglen"], "Offred.")])
T("supernatural", ["Dracula (Stoker, 1897), The Picture of Dorian Gray (Wilde, 1890), Beloved (Morrison, 1987), The Little Stranger (Waters, 2009)."],
  ["Haunting; desire; the past; the uncanny."], ["Jonathan Harker's journal.", "The portrait.", "124 Bluestone Road.", "Hundreds Hall."],
  PRX, [("What is the house called in The Little Stranger?", "Hundreds Hall", ["Thornfield", "Manderley", "Bly"], "Hundreds Hall."),
        ("Beloved is set mainly at which address?", "124 Bluestone Road", ["221B Baker Street", "Sweet Home", "Elysian Fields"], "124 Bluestone Road.")])
T("women-society", ["Wuthering Heights (E. Brontë, 1847), Tess (Hardy, 1891), Mrs Dalloway (Woolf, 1925), A Thousand Splendid Suns (Hosseini, 2007)."],
  ["Marriage; freedom; constraint; voice."], ["Catherine's choice.", "Tess and Angel.", "Clarissa's party.", "Mariam and Laila."],
  PRX, [("Who narrates most of Wuthering Heights?", "Nelly Dean", ["Lockwood alone", "Catherine", "Heathcliff"], "Nelly Dean tells Lockwood."),
        ("A Thousand Splendid Suns is set in which country?", "Afghanistan", ["Iran", "Pakistan", "Iraq"], "Afghanistan.")])
# ---------------------------------------------------------------- poetry
T("potd", ["Poems of the Decade: An Anthology of the Forward Books of Poetry (Forward, 2015 edition) – twenty poems from 2002–2011."],
  ["Memory, identity, family, violence, loss, place."], ["Unseen-comparison skills: voice, form, imagery, structure."],
  ["Component 3 Section A: compare an unseen post-2000 poem with one named anthology poem (30 marks).", "AO1, AO2, AO4."],
  [("Who wrote 'The Lammas Hireling'?", "Ian Duhig", ["Seamus Heaney", "Simon Armitage", "John Burnside"], "Ian Duhig."),
   ("Who wrote 'Out of the Bag'?", "Seamus Heaney", ["Andrew Motion", "Daljit Nagra", "Alan Jenkins"], "Seamus Heaney."),
   ("Who wrote 'A Minor Role'?", "U A Fanthorpe", ["Helen Dunmore", "Vicki Feaver", "Carol Ann Duffy"], "U A Fanthorpe.")])
for slug, ctx, chk in [
    ("medieval-drama", "The mystery cycles (York, Chester, Wakefield) and Everyman, late medieval religious drama.", [("Who is summoned by Death in Everyman?", "Everyman", ["Fellowship", "Goods", "Knowledge"], "Everyman is summoned to reckoning.")]),
    ("chaucer", "Geoffrey Chaucer, The Wife of Bath's Prologue and Tale, Canterbury Tales (c.1387–1400).", [("How many husbands has the Wife of Bath had?", "Five", ["Three", "Four", "Seven"], "Five husbands at the church door.")]),
    ("metaphysicals", "Donne, Herbert, Marvell, Vaughan, Carew, Philips and others (17th century).", [("Who wrote 'The Collar'?", "George Herbert", ["John Donne", "Andrew Marvell", "Henry Vaughan"], "George Herbert.")]),
    ("donne", "John Donne (1572–1631): love poems and Holy Sonnets.", [("Which Donne poem compares lovers' souls to the legs of a compass?", "A Valediction: Forbidding Mourning", ["The Flea", "The Sun Rising", "The Canonization"], "The compass conceit.")]),
    ("romantics", "Blake, Wordsworth, Coleridge, Byron, Shelley, Keats (c.1789–1830).", [("Who wrote 'Lines Composed a Few Miles above Tintern Abbey'?", "William Wordsworth", ["Samuel Taylor Coleridge", "Percy Bysshe Shelley", "Lord Byron"], "Wordsworth, 1798.")]),
    ("keats", "John Keats (1795–1821): odes, sonnets and narrative poems.", [("In which year did Keats write his great odes?", "1819", ["1815", "1821", "1810"], "The odes of spring 1819.")]),
    ("victorians", "Tennyson, Browning, Barrett Browning, Arnold, Hardy, the Rossettis.", [("Who wrote 'Drummer Hodge'?", "Thomas Hardy", ["Alfred Tennyson", "Matthew Arnold", "Robert Browning"], "Hardy, Boer War poem.")]),
    ("rossetti", "Christina Rossetti (1830–1894): devotional and love lyrics, Goblin Market.", [("Which narrative poem by Rossetti tells of two sisters and fruit-selling goblins?", "Goblin Market", ["The Prince's Progress", "Maude Clare", "Echo"], "Goblin Market, 1862.")]),
    ("modernism", "Frost, Eliot, Pound, Auden, cummings, Millay and others.", [("Who wrote 'Mowing'?", "Robert Frost", ["Ezra Pound", "W H Auden", "e e cummings"], "Robert Frost.")]),
    ("eliot", "T S Eliot (1888–1965): Prufrock, The Waste Land, The Hollow Men.", [("In which year was The Waste Land published?", "1922", ["1915", "1930", "1910"], "1922.")]),
    ("movement", "Larkin, Jennings, Wain, Porter, Macbeth and others (1950s–60s).", [("Who wrote 'Answers'?", "Elizabeth Jennings", ["Philip Larkin", "John Wain", "Peter Porter"], "Elizabeth Jennings.")]),
    ("larkin", "Philip Larkin (1922–1985): The Whitsun Weddings (1964), High Windows (1974).", [("Which Larkin collection contains 'Wires'?", "The Less Deceived", ["High Windows", "The Whitsun Weddings", "The North Ship"], "The Less Deceived (1955).")])]:
    T(slug, [ctx], ["See the topic summary; build a list of poems grouped by theme."], ["Learn short quotations from at least eight poems."], POX, chk)
T("coursework", ["Component 4 (20%): one comparative essay, 2500–3000 words, on two texts linked by theme, movement, author or period."],
  ["Choose texts not set for the exams; a title framed as a question; critical reading."], ["Planning, drafting, bibliography."],
  ["Centre-marked out of 60 and moderated by Pearson; AO1–AO5."], [("What is the word count for 9ET0 coursework?", "2500–3000 words", ["1500–2000 words", "3000–4000 words", "4000–5000 words"], "2500–3000 words.")])
