"""In-depth notes for the 9ET0 prose themes, poetry and coursework, plus extra depth for the Shakespeare comedies: each set
text or poem with its ideas, methods and context, and how to compare.  These extend notes_lit.py (build.py appends
sections, keys and mistakes to a topic's notes)."""
from gen.model import Note


def D(topic, sections, keys=()):
    return Note(topic, sections, keys=list(keys))


NOTES = [
    # ================================================================ extra depth: comedies
    D("midsummer", [("Scene by scene in more depth", [
        "**1.1** Theseus and Hippolyta prepare to marry (she was conquered in war). Egeus invokes Athenian law: Hermia must marry Demetrius or die or enter a nunnery. Lysander and Hermia plan to elope; Helena betrays them to Demetrius to win his favour.",
        "**2.1–2.2** Oberon and Titania quarrel over a changeling boy, disrupting the seasons. Oberon orders Puck to fetch the flower love-in-idleness; Puck anoints the wrong Athenian (Lysander), who falls for Helena.",
        "**3.1–3.2** Puck gives Bottom an ass’s head; Titania wakes and dotes on him. Both men now love Helena; she believes she is mocked; Hermia and Helena quarrel (‘though she be but little, she is fierce’).",
        "**4.1** Oberon has the changeling, releases Titania; Theseus finds the lovers asleep and overrules Egeus. Bottom wakes and tries to describe his ‘most rare vision’.",
        "**5.1** Theseus’s speech on ‘the lunatic, the lover and the poet’; the mechanicals’ hilariously bad ‘Pyramus and Thisbe’, a parody of tragic love that mirrors what nearly happened to the lovers."]),
        ("Methods to write about", [
            "Verse forms mark social worlds: blank verse for the nobles, rhyming couplets for the lovers and fairies, prose for the mechanicals.",
            "Play-within-a-play and Puck’s epilogue make the audience reflect on theatre as a dream.",
            "Doubling (Theseus/Oberon, Hippolyta/Titania) in many productions suggests the wood mirrors the court."])]),
    D("measure", [("Scene by scene in more depth", [
        "**Act 1:** The Duke hands power to Angelo and Escalus, then disguises himself as a friar. Angelo revives a law against fornication and condemns Claudio. Lucio fetches Isabella from her convent.",
        "**Act 2:** Isabella’s first plea; Angelo is aroused by her virtue and propositions her (‘redeem thy brother / By yielding up thy body to my will’). Isabella refuses.",
        "**Act 3:** Claudio, afraid of death, begs her to agree (‘Ay, but to die, and go we know not where’); she furiously rejects him. The disguised Duke proposes the bed-trick with Mariana.",
        "**Act 4:** The trick takes place; Angelo still orders Claudio’s execution; the Duke substitutes the head of a dead pirate, Ragozine, and lets Isabella believe Claudio is dead.",
        "**Act 5:** The Duke returns publicly, exposes Angelo, orders him to marry Mariana, condemns then pardons him at Isabella’s plea, reveals Claudio alive, punishes Lucio by forced marriage, and proposes to Isabella, who gives no answer."]),
        ("Methods to write about", [
            "Disguise and surveillance: the Duke as a stage-manager or God-like figure.",
            "Silence at the end is a powerful dramatic choice open to interpretation in performance.",
            "Prose for the low-life characters (Pompey, Mistress Overdone) shows the reality of sex in Vienna."])]),
    D("taming", [("Scene by scene in more depth", [
        "**Induction:** A lord tricks Christopher Sly into thinking he is a nobleman; the play is performed for him, framing everything as a show.",
        "**Act 1:** Lucentio arrives in Padua and falls for Bianca; he disguises himself as a tutor. Petruchio arrives to ‘wive it wealthily in Padua’.",
        "**Act 2:** Petruchio’s quick-fire wooing of Kate, full of puns; he insists she has agreed to marry.",
        "**Act 3:** Petruchio arrives late and absurdly dressed, behaves outrageously at the wedding and carries Kate away before the feast.",
        "**Act 4:** At his house he denies her food and sleep, claiming nothing is good enough; on the road she agrees the sun is the moon.",
        "**Act 5:** Lucentio marries Bianca in secret; the husbands wager on whose wife is most obedient; Kate comes when called and lectures the other wives."]),
        ("Methods to write about", [
            "Falconry imagery: Petruchio ‘mans’ his ‘haggard’ (wild hawk) as Kate is tamed.",
            "Wordplay in their first meeting shows them as equals in wit.",
            "The unresolved Sly frame raises the question of whether the taming is a fantasy."])]),
    D("twelfth-night", [("Scene by scene in more depth", [
        "**Act 1:** Orsino pines for Olivia, who mourns her brother. Viola, shipwrecked in Illyria, disguises herself as Cesario and is sent to woo Olivia; Olivia falls for ‘him’. Sir Toby and Sir Andrew revel.",
        "**Act 2:** Antonio, who rescued Sebastian, follows him to Illyria. Malvolio scolds the late-night revellers (‘Dost thou think, because thou art virtuous, there shall be no more cakes and ale?’); Maria forges a letter. Viola and Orsino discuss love; Viola hints at her feelings through her imaginary ‘sister’.",
        "**Act 3:** Malvolio appears in yellow stockings and smiles; is locked up as mad. Sir Andrew is pushed into a duel with Cesario; Antonio intervenes and is arrested, calling Viola ‘Sebastian’.",
        "**Act 4:** Olivia marries Sebastian thinking he is Cesario. Feste, as Sir Topas, torments Malvolio in the dark room.",
        "**Act 5:** Confusions unravel when the twins meet; Orsino will marry Viola; Malvolio exits vowing revenge; Feste ends with the melancholy song ‘The rain it raineth every day’."]),
        ("Methods to write about", [
            "Dramatic irony from disguise: the audience knows what characters do not.",
            "Festive comedy (C. L. Barber) under Twelfth Night misrule, ending with the return to ordinary life.",
            "Songs (‘O mistress mine’, ‘Come away, death’) set the bittersweet tone."])]),
    # ================================================================ prose themes
    D("childhood", [
        ("Hard Times (Dickens, 1854)", [
            "Thomas Gradgrind raises his children Louisa and Tom on ‘Facts’ alone; the opening classroom scene shows children as ‘little vessels’ to be filled.",
            "Louisa’s loveless marriage to Bounderby and Tom’s theft show the failure of utilitarian education; Sissy Jupe, from the circus, represents imagination and compassion.",
            "Methods: satire, caricature names (Gradgrind, M’Choakumchild), the industrial setting of Coketown."]),
        ("What Maisie Knew (Henry James, 1897)", [
            "After her parents’ divorce, Maisie is shuttled between them; both remarry and use her as a pawn. The narrative is filtered through her limited but growing understanding.",
            "She finally chooses to stay with the governess Mrs Wix, gaining a kind of moral sense the adults lack.",
            "Methods: restricted third-person focalisation; irony between what Maisie sees and what the reader understands."]),
        ("The Color Purple (Alice Walker, 1982)", [
            "Epistolary novel of Celie, abused by her stepfather and husband in the rural American South, who writes letters to God and later to her sister Nettie.",
            "Through Shug Avery’s love she gains confidence and independence; childhood trauma and the loss of her children shape her life.",
            "Methods: African American Vernacular English, letters, a journey from silence to voice."]),
        ("Atonement (Ian McEwan, 2001)", [
            "In 1935 thirteen-year-old Briony misinterprets events between her sister Cecilia and Robbie Turner and falsely accuses Robbie of rape. The consequences span war and decades.",
            "The final section reveals Briony as the novelist who has written the story as an act of atonement and given the lovers an invented reunion.",
            "Methods: shifting perspectives, metafiction, unreliable narration."]),
        ("Comparing texts", [
            "Compare how childhood perception is presented (limited focalisation in James and McEwan vs letters in Walker).",
            "Compare adult failure and responsibility; education and imagination; the effect of trauma.",
            "Link to context: Victorian views of childhood, the rise of child psychology, 20th-century ideas of memory."])]),
    D("colonisation", [
        ("Heart of Darkness (Conrad, 1899)", [
            "Marlow, aboard a ship on the Thames, tells of his journey up the Congo for a Belgian trading company to find the ivory agent Kurtz.",
            "He witnesses brutality and exploitation; Kurtz, once idealistic, has become a godlike tyrant; his last words are ‘The horror! The horror!’",
            "Methods: frame narrative, imagery of light and dark, ambiguity. Achebe criticised the novel as racist for denying Africans voice."]),
        ("Adventures of Huckleberry Finn (Twain, 1884)", [
            "Huck flees his abusive father and travels down the Mississippi with Jim, an escaped slave.",
            "Huck’s conscience struggles with the morality of helping Jim (‘All right, then, I’ll go to hell’).",
            "Methods: first-person vernacular, satire of Southern society."]),
        ("The Lonely Londoners (Selvon, 1956)", [
            "Episodic novel of Caribbean immigrants (the Windrush generation) in 1950s London, centred on Moses Aloetta.",
            "Shows racism, poverty, loneliness and community; written in a Creolised narrative voice.",
            "Methods: stream-of-consciousness passages; humour and melancholy."]),
        ("Home Fire (Kamila Shamsie, 2017)", [
            "Modern retelling of Sophocles’ Antigone: British Pakistani siblings Isma, Aneeka and Parvaiz; Parvaiz joins ISIS’s media wing; the Home Secretary Karamat Lone strips citizenship.",
            "Explores identity, belonging, citizenship and the state.",
            "Methods: multiple perspectives, tragic structure."]),
        ("Comparing texts", ["Compare journeys, power and identity; outsider perspectives; how language and voice reflect colonised and colonisers."])]),
    D("crime", [
        ("The Moonstone (Wilkie Collins, 1868)", [
            "A sacred Indian diamond is stolen from Rachel Verinder’s house; multiple narrators (Betteredge, Miss Clack, Franklin Blake) piece together the mystery solved by Sergeant Cuff and Ezra Jennings.",
            "The thief was Franklin, under the influence of opium; the real villain is Godfrey Ablewhite.",
            "Methods: multiple narrative perspectives; early detective novel; colonial context."]),
        ("Lady Audley’s Secret (Mary Elizabeth Braddon, 1862)", [
            "Sensation novel: Lucy Audley hides a bigamous past; Robert Audley investigates the disappearance of George Talboys.",
            "Lucy is declared mad and confined; questions of gender, class and madness.",
            "Methods: sensation fiction, suspense."]),
        ("In Cold Blood (Truman Capote, 1966)", [
            "Non-fiction novel about the 1959 murder of the Clutter family in Kansas by Perry Smith and Dick Hickock.",
            "Capote humanises the killers, especially Perry, and questions the death penalty.",
            "Methods: journalism with novelistic techniques."]),
        ("The Cutting Season (Attica Locke, 2012)", [
            "Caren Gray, manager of a Louisiana plantation museum, investigates a murdered migrant worker; uncovers buried history of slavery.",
            "Methods: crime genre mixed with historical memory."]),
        ("Comparing texts", ["Compare detection and narrative structure, guilt and justice, social anxieties of their time."])]),
    D("science", [
        ("Frankenstein (Mary Shelley, 1818)", [
            "Victor Frankenstein creates a being and abandons it; the creature, rejected, kills Victor’s brother, friend and bride.",
            "Frame narrative: Walton’s letters, Victor’s story, the creature’s story.",
            "Themes: ambition, responsibility, nature vs nurture; Romantic and Gothic context."]),
        ("The War of the Worlds (H. G. Wells, 1898)", [
            "Martians invade England; humanity is powerless; the Martians die from bacteria.",
            "Satire of imperialism and Darwinian ideas."]),
        ("Never Let Me Go (Kazuo Ishiguro, 2005)", [
            "Kathy H. recalls her life at Hailsham, a school for clones raised as organ donors.",
            "Themes: memory, humanity, acceptance."]),
        ("The Handmaid’s Tale (Margaret Atwood, 1985)", [
            "Offred lives in Gilead, a theocratic regime where fertile women are forced to bear children for the elite.",
            "Themes: power, gender, resistance; ‘Historical Notes’ epilogue."]),
        ("Comparing texts", ["Compare scientific ambition, control and dehumanisation, narrative voice and the warning to readers."])]),
    D("supernatural", [
        ("Dracula (Bram Stoker, 1897)", [
            "Jonathan Harker travels to Transylvania and is imprisoned by Count Dracula, who moves to England, preys on Lucy Westenra and then Mina Harker.",
            "Van Helsing leads Seward, Holmwood, Morris and Harker to destroy Dracula, combining modern technology (typewriters, phonographs, telegrams) with folklore.",
            "Themes: fear of female sexuality (the ‘New Woman’), reverse colonisation, degeneration, science vs superstition. Methods: epistolary form of diaries, letters and newspaper cuttings."]),
        ("The Picture of Dorian Gray (Wilde, 1890)", [
            "Basil Hallward paints Dorian; Lord Henry’s hedonistic philosophy seduces him; Dorian wishes the portrait would age instead of him.",
            "He rejects Sibyl Vane, who kills herself; the portrait shows his cruelty. He murders Basil and finally stabs the painting, killing himself.",
            "Themes: aestheticism, duality, moral corruption, the double life. Methods: epigrams, Gothic doppelgänger, the supernatural portrait as conscience."]),
        ("Beloved (Toni Morrison, 1987)", [
            "Ohio, 1873: Sethe, who escaped slavery at Sweet Home, lives at 124 Bluestone Road haunted by the ghost of the daughter she killed rather than let her be returned to slavery.",
            "Paul D arrives; then a young woman called Beloved appears, apparently the daughter in flesh, and consumes Sethe. The community of women exorcise her.",
            "Themes: memory (‘rememory’), trauma, motherhood, the dehumanisation of slavery. Methods: fragmented chronology, multiple voices, magical realism."]),
        ("The Little Stranger (Sarah Waters, 2009)", [
            "Post-war Warwickshire: Dr Faraday, son of a former servant, becomes attached to the declining Ayres family at Hundreds Hall.",
            "Strange events — a child bitten by the dog, scorch marks, bells — lead to Roddy’s breakdown, Mrs Ayres’s suicide and Caroline’s death after she breaks off her engagement to Faraday.",
            "Themes: class change after 1945, decay of the gentry, repressed desire; the ‘stranger’ may be Faraday’s own envy. Methods: unreliable first-person narrator, ambiguity."]),
        ("Comparing texts", ["Compare how the supernatural expresses repressed desires, guilt or social anxieties."])]),
    D("women-society", [
        ("Wuthering Heights (Emily Brontë, 1847)", [
            "Heathcliff, a foundling, grows up with Catherine Earnshaw; she marries Edgar Linton for status (‘I am Heathcliff’ yet marrying him would ‘degrade’ her).",
            "Heathcliff returns rich and takes revenge on Hindley, Edgar and their children; Catherine dies in childbirth; the second generation (Cathy and Hareton) find healing love.",
            "Themes: passion vs social constraint, women’s limited choices, nature vs culture. Methods: nested narration through Lockwood and Nelly Dean, Gothic setting."]),
        ("Tess of the d’Urbervilles (Hardy, 1891)", [
            "Tess Durbeyfield is sent to claim kinship with the rich d’Urbervilles; Alec violates her at The Chase and her baby, Sorrow, dies.",
            "At Talbothays dairy she marries Angel Clare, who abandons her on their wedding night when she confesses her past, though he has confessed his own.",
            "Destitute, she returns to Alec; when Angel comes back she kills Alec and is hanged at Wintoncester. The subtitle ‘A Pure Woman’ challenges sexual double standards. Methods: fate, nature imagery, rural decline."]),
        ("Mrs Dalloway (Virginia Woolf, 1925)", [
            "One June day in 1923 London: Clarissa Dalloway prepares for her party, remembering Peter Walsh and Sally Seton and her choice of a safe marriage to Richard.",
            "In parallel, shell-shocked veteran Septimus Warren Smith is failed by doctors and kills himself; Clarissa hears of his death at the party and feels a kinship.",
            "Themes: women’s constrained lives, war trauma, time and memory, repressed desire. Methods: free indirect discourse, stream of consciousness, Big Ben marking time."]),
        ("A Thousand Splendid Suns (Khaled Hosseini, 2007)", [
            "Mariam, illegitimate daughter of a wealthy man, is married at 15 to the brutal Rasheed in Kabul. Years later the orphaned Laila also becomes his wife.",
            "The women move from rivalry to deep friendship under civil war and the Taliban; Mariam kills Rasheed to save Laila and is executed; Laila rebuilds her life.",
            "Themes: gender oppression, female solidarity, war, sacrifice. Methods: dual protagonists, chronological sweep across Afghan history."]),
        ("Comparing texts", ["Compare marriage, freedom and constraint, women’s voices, and narrative methods."])]),
    # ================================================================ poetry
    D("potd", [("The twenty poems", [
        "**Eat Me (Agbabi)**: dramatic monologue of a woman fattened by a partner who fetishises her size; she kills him. Control and appetite.",
        "**Chainsaw Versus the Pampas Grass (Armitage)**: a man’s violence against nature; ambiguity of power.",
        "**Material (Barber)**: memories of her mother and handkerchiefs; change in family life.",
        "**History (Burnside)**: written after 9/11, the speaker on a beach with his son feels uncertainty and fragility.",
        "**An Easy Passage (Copus)**: a girl climbing through a window watched by a secretary; adolescence.",
        "**The Deliverer (Doshi)**: adoption of abandoned Indian girls; gender violence.",
        "**The Lammas Hireling (Duhig)**: a farmer shoots his hireling who he believes is a witch; guilt and confession.",
        "**To My Nine-Year-Old Self (Dunmore)**: addressing her younger self; loss of childhood.",
        "**A Minor Role (Fanthorpe)**: illness and the ‘bit part’ of a patient’s companion.",
        "**The Gun (Feaver)**: a gun brought into the house changes domestic life; power and death.",
        "**The Furthest Distances I’ve Travelled (Flynn)**: travel and settling down.",
        "**Giuseppe (Ford)**: a mermaid killed and eaten in wartime Sicily; cruelty.",
        "**Out of the Bag (Heaney)**: childhood belief that the doctor brought babies in his bag.",
        "**Effects (Jenkins)**: the death of the speaker’s mother; regret.",
        "**Genetics (Morrissey)**: villanelle on inherited features from divorced parents.",
        "**From the Journal of a Disappointed Man (Motion)**: men working on a pier; masculinity and inaction.",
        "**Look We Have Coming to Dover! (Nagra)**: immigrants arriving in Britain; reworks Arnold’s Dover Beach.",
        "**Please Hold (O’Driscoll)**: frustration with automated phone systems; technology.",
        "**On Her Blindness (Thorpe)**: his mother’s blindness; reworks Milton.",
        "**Ode on a Grayson Perry Urn (Turnbull)**: modern art and youth culture; reworks Keats."]),
        ("Comparing poems", ["The exam gives one unseen modern poem to compare with one named anthology poem: compare ideas, form, structure and language with precise quotation."])]),
    D("medieval-drama", [("In depth", [
        "Mystery plays were performed by trade guilds on pageant wagons, retelling Bible stories from Creation to Judgement.",
        "Morality plays such as Everyman allegorise the soul’s journey: Everyman is summoned by Death and abandoned by Fellowship, Kindred and Goods; only Good Deeds goes with him.",
        "Comic elements (Noah’s wife, Mak the sheep-stealer in the Second Shepherds’ Play) mix with religious teaching."])]),
    D("chaucer", [("The Wife of Bath’s Prologue and Tale in depth", [
        "**Prologue:** Alisoun of Bath defends marriage and female experience against clerical authority (‘Experience, though noon auctoritee’), describing her five husbands — three old and rich, two young — and her battles for ‘maistrie’.",
        "Her fifth husband, Jankyn, reads from a book of wicked wives; she tears pages out, he strikes her deaf, and she wins sovereignty.",
        "**Tale:** a knight of Arthur’s court rapes a maiden and must discover ‘what women most desire’ within a year. An old hag gives the answer — sovereignty — in exchange for marriage. On their wedding night she lectures him on ‘gentillesse’ and offers a choice; he yields to her and she becomes young and faithful.",
        "**Methods:** dramatic monologue, irony, satire of anti-feminist texts, Middle English iambic pentameter couplets."])]),
    D("metaphysicals", [("In depth", [
        "Metaphysical poetry (Donne, Herbert, Marvell, Vaughan, Philips) uses conceits, argument, wit, colloquial openings and religious or erotic themes.",
        "**Herbert ‘The Collar’**: rebellion against God, ending in submission (‘Child!’ / ‘My Lord’).",
        "**Marvell ‘To His Coy Mistress’**: carpe diem argument in three stages.",
        "**Katherine Philips**: poems of female friendship (‘To Mrs M. A. at Parting’) using the language of love.",
        "**Vaughan ‘The World’**: vision of eternity ‘like a great ring of pure and endless light’.",
        "**Carew** and **Lovelace**: Cavalier lyrics with lighter wit.",
        "**Key terms:** conceit (an extended, surprising comparison), paradox, argument structure, dramatic opening.",
        "**Context:** the Reformation and religious conflict, new science and exploration (maps, compasses), and patronage."])]),
    D("donne", [("Poems in depth", [
        "**The Flea**: seduction argument using the flea as a conceit for union.",
        "**The Sun Rising**: lovers command the sun; their bed is the world.",
        "**A Valediction: Forbidding Mourning**: compass conceit for lovers’ souls.",
        "**Holy Sonnets (‘Batter my heart’, ‘Death be not proud’)**: violent, paradoxical religious devotion; Death is personified and defeated: ‘Death, thou shalt die’.",
        "**The Canonization**: the lovers will be ‘canonized for love’; sacred and profane mixed.",
        "**The Good-Morrow**: lovers’ ‘one little room’ as ‘an everywhere’; discovery imagery.",
        "**Context:** Donne’s Catholic family, conversion to Anglicanism, secret marriage to Ann More, later Dean of St Paul’s.",
        "**Methods:** dramatic, colloquial openings; syllogistic argument; metrical roughness to mimic speech."])]),
    D("romantics", [("In depth", [
        "Romanticism (1789–1830) valued imagination, nature, emotion, the individual and political revolution.",
        "**Blake**: Songs of Innocence and Experience; ‘London’ condemns ‘mind-forg’d manacles’ and institutional cruelty; ‘The Tyger’ questions creation.",
        "**Wordsworth**: ‘Tintern Abbey’ explores memory and nature as moral guide; Preface to Lyrical Ballads: poetry as ‘the spontaneous overflow of powerful feelings’.",
        "**Coleridge**: ‘Frost at Midnight’ conversation poem hoping his son will grow up in nature; ‘Kubla Khan’ on imagination.",
        "**Byron**: ‘She Walks in Beauty’; Byronic hero; satire in Don Juan.",
        "**Shelley**: ‘Ozymandias’ on the fall of tyrants; ‘England in 1819’ attacks the monarchy; ‘Ode to the West Wind’ on revolution.",
        "**Context:** French Revolution, industrialisation, the sublime, reaction against Enlightenment rationalism."])]),
    D("keats", [("Poems in depth", [
        "**Ode to a Nightingale**: desire to escape mortality through the bird’s song.",
        "**Ode on a Grecian Urn**: art’s permanence vs life’s transience; ‘Beauty is truth, truth beauty’.",
        "**To Autumn**: sensuous celebration of ripeness and acceptance of mortality.",
        "**La Belle Dame sans Merci**: ballad of a knight enthralled by a fairy woman and left ‘alone and palely loitering’.",
        "**Ode on Melancholy**: melancholy dwells with beauty and joy.",
        "**Bright Star** and **When I have fears that I may cease to be**: love and death in sonnets.",
        "**The Eve of St Agnes**: Spenserian-stanza narrative of rich sensuous detail.",
        "**Context:** Keats trained as a surgeon, nursed his brother Tom through tuberculosis, loved Fanny Brawne and died at 25. ‘Negative capability’: accepting uncertainty.",
        "**Methods:** synaesthesia, rich sensory imagery, odal stanza, apostrophe."])]),
    D("victorians", [("In depth", [
        "**Faith and doubt**: Arnold’s ‘Dover Beach’ hears the ‘melancholy, long, withdrawing roar’ of the Sea of Faith after Darwin and geology.",
        "**Dramatic monologue**: Browning’s ‘My Last Duchess’ (the Duke reveals he had his wife killed) and ‘Porphyria’s Lover’.",
        "**Grief**: Tennyson’s In Memoriam for Arthur Hallam; ‘Ulysses’ on striving.",
        "**Women’s voices**: Elizabeth Barrett Browning’s Sonnets from the Portuguese; Christina Rossetti.",
        "**War and loss**: Hardy’s ‘Drummer Hodge’, buried in an alien South African landscape.",
        "**Context:** empire, industrialisation, the Woman Question, scientific challenges to faith."])]),
    D("rossetti", [("Poems in depth", [
        "**Goblin Market**: two sisters, Laura and Lizzie; temptation and redemption through sisterly love.",
        "**Remember**: sonnet asking a lover to forget rather than grieve.",
        "**Echo, Song (‘When I am dead, my dearest’)**: love and death; longing for a lost lover; calm indifference to remembrance.",
        "**A Birthday**: ecstatic love lyric ‘My heart is like a singing bird’.",
        "**Cousin Kate**: a seduced woman condemns her rival; sexual double standards.",
        "**In an Artist’s Studio**: Dante Gabriel’s idealised female model, ‘not as she is, but as she fills his dream’.",
        "**Context:** Pre-Raphaelites, Anglo-Catholic faith, work with ‘fallen women’ at Highgate Penitentiary.",
        "**Methods:** simple diction, song-like rhythms, religious imagery, renunciation."])]),
    D("modernism", [("In depth", [
        "Modernism (1900–1940) broke with tradition: fragmentation, free verse, imagism, allusion.",
        "**Frost**: ‘Mending Wall’ (‘Good fences make good neighbors’), ‘Mowing’, ‘The Road Not Taken’: rural New England, conversational blank verse, irony.",
        "**Pound**: Imagism; ‘In a Station of the Metro’ compresses an image into two lines.",
        "**Auden**: ‘Funeral Blues’, ‘Musée des Beaux Arts’ (suffering happens while others carry on), political 1930s verse.",
        "**cummings**: playful typography and syntax.",
        "**Millay**: sonnets of female independence.",
        "**Context:** First World War, urbanisation, Freud, loss of faith."])]),
    D("eliot", [("Poems in depth", [
        "**The Love Song of J. Alfred Prufrock**: hesitant modern man; fragmented monologue.",
        "**The Waste Land**: fragmented post-war spiritual desolation with allusions.",
        "**The Hollow Men**: ‘This is the way the world ends / Not with a bang but a whimper’.",
        "**Preludes** and **Rhapsody on a Windy Night**: urban squalor and fragmented consciousness.",
        "**Journey of the Magi**: after Eliot’s conversion, a Magus questions ‘Birth or Death?’.",
        "**Context:** American-born, settled in England, worked at Lloyds bank, Anglican conversion 1927.",
        "**Methods:** objective correlative, allusion, collage, shifting voices."])]),
    D("movement", [("In depth", [
        "The Movement (1950s) rejected Modernist obscurity and Romantic excess for clarity, irony and everyday experience.",
        "**Elizabeth Jennings**: ‘Answers’, ‘One Flesh’ (her parents’ separate beds): restrained religious and emotional lyric.",
        "**John Wain**, **Peter Porter**, **D. J. Enright**, **Kingsley Amis**: wit and scepticism.",
        "**Context:** post-war austerity, welfare state, end of empire; reaction against Dylan Thomas’s rhetoric.",
        "**Methods:** traditional forms, plain speech, irony."])]),
    D("larkin", [("Poems in depth", [
        "**The Whitsun Weddings**: train journey observing weddings; ‘an arrow-shower’.",
        "**Church Going**: agnostic visit to a church; value of ritual.",
        "**An Arundel Tomb**: ‘What will survive of us is love’.",
        "**This Be The Verse**, **High Windows**, **Aubade**: mortality and disillusionment; ‘Aubade’ on the dread of death.",
        "**Mr Bleaney**: the speaker rents a dead man’s room; a judged life.",
        "**Ambulances**, **Here**, **Days**: everyday scenes yielding existential questions.",
        "**Methods:** conversational tone, tight rhyme and stanza, ironic endings that open out to transcendence.",
        "**Context:** Hull University librarian, never married, ambivalence about modern England."])]),
    D("coursework", [("In depth", [
        "**Non-examined assessment:** a comparative essay of 2500–3000 words on two texts, 20 % of the A-level.",
        "**Assessment objectives:** AO1 argument and terminology, AO2 methods, AO3 context, AO4 connections, AO5 interpretations.",
        "**Choose** a focused question allowing comparison, use critics and context, and integrate quotations."])]),
]
