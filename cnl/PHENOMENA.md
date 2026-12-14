# Semantic phenomena in the atlas claims (2026-12-13)

Empirical requirements for Atlas English. This file lists what the current
claim texts do. It does not choose a framework.

## Corpus and method

- Source: `cnl/corpus.json`, written by `cnl/extract_corpus.py`.
  Run: `uv run python -m cnl.extract_corpus`.
- 1,333 axiom entries over the 138 modules in `joint.CLUSTERS`. 72 ids occur in
  more than one cluster. **1,219 unique claim texts.**
- 717 atom texts (`dictionary.ATOMS`). 423 have a FOL definition
  (`engine.atoms.DEFS`). 294 are in `SKIPPED`.
- Lift coverage of the unique claims: 656 claims have all their atoms defined. 134 have
  some atoms defined. 429 have no defined atom.
- Reading: I read all 1,219 unique claim texts and all 717 atom texts (no sample).
- Counting: `cnl/scan_phenomena.py` matches surface cues per category. Run
  `uv run python -m cnl.scan_phenomena <category>` to list matches. Run it
  with `--subfields` to get the per-subfield table.
  - **Cue hits** are raw regex matches on unique claims and on atoms.
  - **Est.** is my estimate after I read the matches. It corrects for false
    hits (for example, expletive "it") and for cases the regex misses.
    Treat est. as ±20 %.
- Engine verdicts refer to `engine/` as it is now:
  - single-sorted FOL with `=`, 852 predicates and 10 function terms;
  - Kripke modality inside the object language (`world`, `accessible`,
    `holds_at`, `exists_at`, `the_actual_world`);
  - propositions as things, built only by named constants or by `that_*`
    functions.
  - **Faithful** means the engine can state the reading. **Partial** means
    it can state a part or an approximation. **None** means it cannot state it.

## Atom-layer facts that bear on the design

- 587 of 1,219 claims compile to a material conditional (`→`). 439 of the
  450 claims that start with "If" do so. Every "needs", "requires",
  "suffices", "only if" and "rules out" claim is also `→`, or `→` with `¬`.
- 591 claims are one atom. 473 are two atoms. 155 are three to six atoms.
- Words per claim: mean 19.1, median 17, max 71. 281 claims have more
  than 25 words. 63 claims have more than 40 words.
- `SKIPPED` reasons, by cue (one reason can hit more than one cue):

| Skip reason cites | Atoms |
|---|---|
| quantity, proportion, degree, numbers, "most", "many", comparison | 97 |
| deontic (ought, may, right, duty, permissible) | 75 |
| counterfactual, prediction, policy effect ("would") | 39 |
| time, tense | 19 |
| dependence, grounding, explanation | 18 |
| modal (possibility, necessity) | 16 |
| words, sentences, context, concepts | 13 |
| probability, chance, credence | 6 |
| other: "no primitive" for a thesis-specific notion (content theories, sense data, intuition, approximate truth, frames, institutions) | 82 |

## Inventory

Counts are over 1,219 unique claims. Atom counts are in the cue column.

### A. Quantification

| Phenomenon | Est. claims | Cue hits (claims / atoms) | Examples (verbatim) | Engine | Where it clusters |
|---|---|---|---|---|---|
| Universal quantifiers (every, all, each, any, no, never, whatever) | 380 | 401 / 156 | CLOSURE: "Every physical effect has a sufficient physical cause." GENBIV: "Every meaningful statement is true or false." COLOURBLIND: "Giving any weight to an applicant's race in admissions or hiring is never permissible: fair rules are colour-blind." | Faithful | All subfields (25–53 %). Highest in Language & logic and Theology. |
| Existential quantifiers (some, exists, there is, sometimes) | 300 | 311 / 182 | RESP: "We are morally responsible for some acts." GRATUITOUS: "Some evil is gratuitous: a better feasible world lacks it (e.g. a fawn dying slowly in a forest fire)." UNINSTANTIATED: "Universals exist, and some have no instances, e.g. a perfect equality that no pair of sticks or stones ever has." | Faithful | Theology 56 %. Metaphysics, Science & maths 31 %. |
| Quantifier scope interactions (∀∃ against ∃∀; a quantifier under negation, a modal or an attitude) | 90 | 38 / 10 (narrow cue) | PRODUCTION: "If an effect has a sufficient cause, every other cause of it is also a sufficient cause of it." PERCEIVERISGOD: "If a mind that is not a creature perceives every object that no creature perceives, that mind is God, so God exists: only an omniscient mind could perceive them all." BIVSHARP / TOLERANCE (∃n against ∀n over the same open sentence). DUTYTOOBEY: "Citizens of a democracy have a moral duty to obey every one of its laws, even an unjust law, …" | Faithful in FOL. The atom layer loses it (Berkeley test). English scope is ambiguous in about half the cases. | Metaphysics, Theology, Political (6 %). |
| Negation and negative quantifiers (not, no, never, nothing, none, without, cannot) | 500 | 584 / 184 | COMMONALITY: "Not all women share a single social position that makes them women." PARITY: "No moral facts means no epistemic reasons (companions in guilt)." NOPERCEIVER: "No mind that is not a creature perceives the objects that no creature perceives." | Faithful. English scope of "not" against "all" and "can" needs a rule. | Uniform (42–56 %). |
| Proportional generalized quantifiers (most, many, few, much, little) | 130 | 137 / 67 | DEMAND: "Act consequentialism demands giving most things away." PASTFALSE: "Many successful past theories were not even approximately true." SMALLEFFECT: "Advantages in tax or benefits for married couples lead few couples to marry, or to stay married, who would not have done so without them." KILLWRONGMOST: "…abortion in the first trimester is impermissible in most cases." | **None.** "Most" is not first-order definable. SKIPPED says so (Dm, By, Xf, Zw, Ei). | Economics 51 %. Political 16 %. Science 18 % ("many past theories"). |
| Cardinal and numeric quantifiers (exactly one, two distinct, both, more than one, n + 1, one half, forty hours, 2050) | 70 | 27 + 24 + 38 (overlapping cues) | ONEORIGINAL: "In fission, exactly one person exists before the fission: the original." BIVSHARP: "…for some number n, 'n grains make a heap' is false and 'n + 1 grains make a heap' is true." MONDAYHALF: "If told that it is Monday, her credence in heads ought to be one half: …" DECENTPAY: "Anyone who works forty hours a week ought to have enough money to meet the basic costs of living." | Partial. "Exactly one" and "two distinct" work with `=`. No arithmetic, no numerals: numbers are `_NUMERIC` in NOT_PREDICATES. | Identity, vagueness, Sleeping Beauty, Economics. |
| Bare plurals and generics | 200 (sentence-initial cue is a lower bound) | 54 / 62 | MENTCAUSE: "Mental states cause behaviour." CATS: "Cats are conscious." FISHPAIN: "Fish respond to injury as we do in pain: they trade pain against reward, and painkillers change their behaviour." MERIT: "People deserve their market income." | Partial. Each definition picks ∀, ∃ or "systematically" by hand. A generic that tolerates exceptions has no reading. | Mind, Metaphysics, conscious_beings. Policy debates use them in conditionals. |
| Adverbial quantification and tendency (sometimes, always, never, in most cases, tend, mainly, systematically, on average) | 90 | 77 + 19 / 34 + 11 | PUNISH: "Punishment is sometimes justified." MARKETPLACE: "In open debate, true views tend in time to win out over false ones (the marketplace of ideas)." KNOWLESS: "…know less about politics, on average, than citizens who vote freely." EXCLUSION / GENUINEOVER ("behaviour systematically has two distinct sufficient causes") | Partial. "Sometimes" and "always" map to ∃ and ∀ over cases if a case sort exists. "Tend", "mainly" and "on average" have no reading. | Ethics, Political, Economics. |
| Collective against distributive plurals | 40 | 43 / 20 | COMMONASSET: "The distribution of natural talents is a common asset, whose benefits all members of society may share." TRADEGAINS: "Free trade makes each country that takes part in it richer as a whole, even though some of its people lose." CONSISTENT: "Rational beliefs are consistent: they can all be true together." THIRDMAN: "…largeness and the large things together are many large things, …" | Partial. `group` and `member` reify a collection. There are no plural terms and no sums. | Political 8 %. Economics 5 %. |
| Mass nouns (evil, suffering, wealth, knowledge, consciousness, money, evidence) | 90 where they are quantified, measured or asserted to exist | 62 quantified + 31 bare / 56 | EVIL: "Evil exists." INSCRUTABLE: "For some evil, we know of no good that would justify God in allowing it." FACTORYFARMS: "Most meat comes from farms that cause animals much suffering." TAXEDBEFORE: "Most of the wealth of the very rich comes from income that has already been taxed." | Partial. A mass is a thing or a property. There is no part–whole measure and no "much". | Theology, Economics, animals. |

### B. Reference, presupposition, discourse

| Phenomenon | Est. claims | Cue hits | Examples | Engine | Where |
|---|---|---|---|---|---|
| Definite descriptions | 260 | 264 / 121 | MODALDIFFERENCE: "The lump of clay could survive being squashed into a ball, but the statue could not." RELIABLEPREDICTOR: "The predictor is highly reliable, and the one who chooses knows it." NONIDENTITY: "The worse-off child is not worse off than if not conceived, …" BESTCREATION: "If God exists, God creates a world that no feasible world beats." | Partial. Named cases are constants. Russell's analysis works with `=`. "God" is a quantified description (defs_being). The logic is bivalent, so presupposition failure has no third value. | Political 39 %. Economics 44 % ("the government", "the law"). Thought experiments. |
| Presupposition triggers (still, again, already, stop, keep, even, too, another, remain, lose) | 140 | 146 / 62 | SELFDISABLED: "Someone who has made himself unable to keep a promise still ought to keep it." NODOUBLETAX: "Money that has already been taxed as income ought not be taxed again just because its owner keeps it." GROWINGSHARE: "Without a wealth tax, the part of all wealth that the very rich own keeps growing." | None as presupposition. The content can be flattened into a conjunction. | Economics 35 %. Political 28 %. |
| Pronoun anaphora inside a claim | 400 | 494 / 234 (includes expletive "it") | GENUINEOVER: "…each cause could happen without the other and would then still bring it about." SELFCOST: "A bystander who would not turn the trolley onto himself, were that an option, may not turn it onto the one." UNJUSTLAW: "A seriously unjust law gives no one a moral duty to obey it." | Faithful once resolved: pronouns become bound variables. A resolver must handle donkey pronouns ("a law … obey it"). | Political 69 %. Economics 63 %. |
| Anaphora across claims and ellipsis ("If so", "such", "these two", "the two drivers", "so is X", "neither does") | 95 | 84 + 15 / 5 | FUNCAI: "If so, the right program has genuine understanding (contested: psychofunctionalists need not accept)." THIRDER: "Updating on 'it is Monday' by conditionalization, these two give heads a credence of one third on waking, not one half." SAMECONTROL: "The two drivers controlled the same things." VEGANBRIDGE: "…so if eating meat is wrong, so is eating eggs and dairy." | None. The engine has no discourse context. The atom layer fills it by reusing the antecedent atom. 45 claims begin with or contain "If so". | Science & maths 12 %. Mind 10 %. Epistemology 9 %. |
| Indexicals and speaker-relative terms (we, our, I, one, now, today) | 170 | we/our/us 144; I/my 7; generic "one" 25 | LEEWAY: "We could have done otherwise." LOWBANK: "When little is at stake, 'I know the bank will be open' is true." OIC: "Ought implies can: one ought to do something only if one can do it." | Partial. `we` and `now` are constants. Generic "one" is a universal, not a constant. Context-relative truth is skipped (Rx). | Metaphysics 34 %. Epistemology 39 %. |
| Scenario and theory frames ("In fission", "Behind the veil", "On the hierarchy analysis", "Under the control principle", "Given tails", "On divine command theory") | 50 | 48 / 32 | ONEORIGINAL: "In fission, exactly one person exists before the fission: the original." DCTKNOW: "On divine command theory, moral knowledge needs knowing God's commands." CENTERED: "Given tails, she ought to give equal credence to its being Monday and its being Tuesday." | Partial. A frame is a restrictor (∀ cases), a condition, or "according to theory T". The text does not say which. | Thought experiments; Ethics; credence. |

### C. Time, events, aspect

| Phenomenon | Est. claims | Cue hits | Examples | Engine | Where |
|---|---|---|---|---|---|
| Tense and time reference (past, future, before, already, will, 2050) | 190 | 194 / 96 | TRUTHFIX: "If it was already true that I will do A, that truth is wholly about the past, and the past is kept, A is fixed (sea battle)." INTIME: "If God exists, God's knowledge is in time: God holds beliefs about our acts before we do them." NOINHERITEDGUILT: "No person owes repair for a wrong that was done before they were born." | Partial. `time`, `before` and `exists_at` exist. There are no tense operators. `now` is a constant. 19 SKIPPED reasons cite time. | Metaphysics 35 % (time_fatalism, mctaggart, persistence). Economics 30 %. |
| Aspect, events and change (start, end, keep growing, one at a time, persist) | 120 | 123 / 57 | CHANGE: "Objects change their intrinsic properties (bent, then straight)." GRADUAL: "…computer parts replace the neurons one at a time: no single step ends the person." RPPRECEDES: "The readiness-potential starts before the reported time of conscious choice." | Partial. `event` and `holds_at` exist. There are no event arguments, no thematic roles and no stages. | Metaphysics, Economics 25 %, libet, survival. |

### D. Modality and conditionals

| Phenomenon | Est. claims | Cue hits | Examples | Engine | Where |
|---|---|---|---|---|---|
| Alethic modality (possible, necessary, can, could, must, contingent, feasible) | 230 | 250 / 124 | POSSIBLEGREAT: "Possibly a maximally great being exists." NECESSITATION: "An explanation of a fact always necessitates it: given the explanation, the fact could not have failed to hold." NOBOTH: "No one both can and cannot do the same thing: 'can' is not relative to which facts are held fixed." TRANSWORLD (atom note: "possibly Tw" not stated). | Faithful for metaphysical modality over worlds. Partial for "can": the text mixes ability, possibility, permission and "held fixed" readings. The atom layer cannot say "possibly". | Theology 37 %. Language & logic 35 %. Metaphysics 27 %. |
| Epistemic modality and probability | 50 | 55 / 29 | LOTTERYPARADOX (below). EVIDENTIALTHEORY: "The rational choice is the one with the most expected value, with the probabilities of states taken given each option." MARRIAGECAUSE: "Marriage itself makes parents more likely to stay together, …" | Partial. `credence(x,p,r)`, `probability(p,r)` and `chance(p,r)` exist. There is no arithmetic, no conditional probability and no expectation. | Epistemology 14 % (credence, Sleeping Beauty, wager, newcomb). |
| — note | | | Epistemic adverbs are nearly absent. "Likely" occurs once (MARRIAGECAUSE). "Might" occurs once and is metaphysical (MODALINTUIT). "Probably" never occurs. Probability is object-level talk: credence, chance, expected value, reliability. | | |
| Counterfactuals and subjunctives (would, had … would, were that, even if, otherwise) | 110 | 116 / 50 | SIMPLEDEP: "Causation is simple counterfactual dependence: c causes e exactly when, had c not happened, e would not have happened." NOGODVALUE: "Objective value does not need God: some things would have objective value even if God did not exist." VIRTUERIGHT: "An act is right if and only if a virtuous agent would do it in the circumstances." VOUCHERGAINS: "Pupils who use school vouchers … learn more, on average, than they would have learned if they had stayed in the public schools." | **None.** There is no selection function and no similarity relation. "Would" claims are read as material, as possibility, or skipped (Sy, Vo, Ar, Jm, Uh, Yb). | Economics 18 % (policy effects). Political 11 %. Metaphysics 10 %. |
| Conditionals that are not plain material | 590 conditionals in total; about 200 are not material in meaning | "if" 510; "If" first 450; needs/requires 101; only if 32; suffices 14; even if 12; rules out or incompatible 13; unless 6; iff or exactly when 3 | PAP: "Responsibility needs leeway." (`R → L`) MAKESDIFF: "Eating meat is wrong only if one's buying makes a difference to how many animals suffer." GODNEED: "A meaningful life needs God." (Mj SKIPPED: "a material conditional would make its denial assert that God does not exist") RIVALS: "Laws do not both merely summarize and govern." | Partial. `→` and strict conditionals (∀ worlds) are available. Dependence, relevance and "needs" have no reading. | Uniform (about 50 % have "if"). "Needs" is highest in Political (19 %) and Metaphysics (12 %). |

### E. Normativity

| Phenomenon | Est. claims | Cue hits | Examples | Engine | Where |
|---|---|---|---|---|---|
| Deontic (ought, may, permissible, duty, right to, wrong, deserve, owe, need not) | 390 | 387 / 168 (ought 141, permissible 73, may 62, wrong 60, right to 45, duty 36, deserve 22) | HARSHER: "Completed crimes ought to be punished more than failed attempts." CENTERED: "Given tails, she ought to give equal credence to its being Monday and its being Tuesday." HARMPRINCIPLE: "The government may limit the liberty of adults only to prevent harm to others (the harm principle)." SHAREDCOST: "The cost of raising children ought to be shared by all citizens, not carried by parents alone, …" | Partial. `ought(x,a)`, `duty(x,a)`, `permissible(a)`, `wrong(a)`, `right(a)`, `forbids`, `owes` exist. "It ought to be that p", ought over credences (Ic), passive and agentless oughts, institutional "may" and rights held by groups are not available. 75 SKIPPED reasons. | Economics 71 %. Political 66 %. Ethics 50 %. Epistemology 37 %. |
| Epistemic normativity (justified, rational, reason to believe, evidence) | 85 | 87 / 49 | NEWDEMON: "A victim of a deceiving demon, with experiences just like ours, has beliefs as justified as ours (new evil demon)." EVIDENTIALISM: "Practical reasons for a belief never make it rational in any way, epistemic or practical." UNDERDETERMINATION: "Our experiences alone do not favour the hypothesis that we are not brains in vats: they would be just the same if we were." | Partial. `justifies(j,p)` and `rational(x)` exist. There is no rationality relative to evidence (Un, Lu skipped) and no favouring relation. "Justified" is ambiguous between the epistemic and the moral sense (PUNISH, INSCRUTABLE). | Epistemology. |

### F. Attitudes and content

| Phenomenon | Est. claims | Cue hits | Examples | Engine | Where |
|---|---|---|---|---|---|
| Propositional attitudes (know, believe, desire, judge, intend, perceive, accept, understand) | 220 | 223 / 132 | KCLOSURE: "If we know ordinary facts about the external world, we know we are not brains in vats." WANTMOST: "When free, we always do what we most desire." CHESSPROGRAM: "A chess program can believe that it ought to move its queen out early without storing any representation with that content." | Partial. `believes(x,p)` and `knows(x,p)` take a thing p. p must be a constant or a `that_*` term. No general "that"-clause builder exists. | Epistemology 45 %. Language 37 %. Theology 26 %. |
| That-clauses and interrogative complements (that …, whether …, which …, what …, how much …) | 140 | 88 + 60 / 51 + 38 | GEOMETRY: "We know a priori which geometry space has." ACCESSJ: "Whether a belief is justified depends only on what the subject can know by reflection." TOXICOLOGY: "In toxicology, how much evidence is enough to call a chemical safe depends on how bad it would be to call it safe wrongly." | Partial for "that" (only fixed `that_*` functions). None for interrogatives. | Epistemology, Language, Political. |
| De re / de dicto and quantifying in | 30 | 33 / 13 | DERE: "'Humphrey could have won' is about Humphrey himself." QUANTIFIEDBELIEF: "From 'she believes everything he says' and 'he says that snow is white' it follows that she believes that snow is white." INSCRUTABLE: "For some evil, we know of no good that would justify God in allowing it." | None in general. The engine cannot form "the proposition that o loses" for a bound o. `that_knows(x,p)` is the only pattern. | Epistemology, propositions, modality, theology. |
| Hyperintensional contexts (in virtue of, constitutes, just is, consists in, essence, informative, what makes) | 45 | 45 / 22 | HYPERINTENSIONAL: "One can believe one necessary truth without believing every other." INFORMATIVE: "'Hesperus is Phosphorus' is informative; 'Hesperus is Hesperus' is not." CAUSALANALYSIS: "Acting for a reason just is being caused by it." | Partial. Propositions are opaque things, so belief is not closed under entailment. Relations take only constants: there is no structure and no operator. | Language & logic 10 %. interlevel, race, law. |
| Quotation and mention | 36 | 36 / 20 | BIVSHARP (quantifies into a quotation: "'n grains make a heap'"). CONTEXTSHIFT: "Some sentences with no obvious indexical, such as 'the leaves are green', say something true in one context and false in another." CIRCULARITY: "Being a woman cannot be having the gender identity of a woman: that would use 'woman' to say what a woman is (circularity objection)." | Partial. `sentence`, `word` and constants such as `know_word` exist. There is no quotation operator and no syntax for quoted expressions. | Language & logic 20 %. contextualism, vagueness, truth. |
| Self-reference and reflexive content | 25 | 25 / 8 | LIARMEANS: "The liar sentence, 'this sentence is false', is meaningful." SELFUNDERMINE: "If peers disagree about conciliationism, applied to itself it tells us to give it up, so it cannot be correct." KNOWOWNGODEL: "We can know that our own Gödel sentence is true." | Partial. `godel_sentence(s)` exists. The liar is a constant. A general T-schema cannot be stated: `true` is one-place on things, with no disquotation. | Language & logic, lucas_penrose, disagreement. |
| Truth predicate and semantic ascent (is true, true or false, says something true with) | 80 | 81 / 42 | TSCHEMA: "Truth is transparent: 'S is true' and S are intersubstitutable." CXANSWER: "…in an ordinary context a speaker says something true with 'we know we are not brains in vats'." | Partial. `true(p)` and `holds_at(p,w)` exist. There is no schematic S and no "says … with". | Language, contextualism, vagueness. |

### G. Cause, explanation, dependence

| Phenomenon | Est. claims | Cue hits | Examples | Engine | Where |
|---|---|---|---|---|---|
| Causal connectives (cause, lead to, prevent, bring about, make X do Y, one of the main causes) | 150 | causes 53; makes X Y 48; plus lead to and prevent | MOREGUNS: "More guns in private hands lead to more deaths from guns, by murder, suicide and accident." MEDIAHARM: "Heavy use of social media is one of the main causes of the rise in anxiety and depression among teenagers since about 2012." DEVIANT: "Deviant causal chains happen (e.g. a climber so unnerved by a desire that he lets go)." | Partial. `causes(x,y)` and `prevents(x,y)` relate things. There is no sufficient or partial causation, no causal strength and no effects of a policy (`_EFFECT` skip). | Metaphysics 34 %. Economics, Political. |
| Explanation, grounding, constitution, dependence (because, explains, grounds, in virtue of, depends on, fixes, constituted by, rests on, supervenes) | 160 | depends 48; fixes 35; in virtue/rests on/comes from 28; because 23; constitut/consists/just is 19; explains 19; grounds 7; supervene 5 | DCT: "Moral obligations are constituted by God's commands." POSITIVISM: "What the law is depends at bottom on social facts alone: …" RELIABILISM: "That a reliable process produced a belief is what mainly makes it justified." PSR: "Every fact has an explanation: a reason why it holds and not otherwise." | Partial. `explains`, `grounds`, `depends`, `constitutes`, `realizes` and `reason` are binary relations on things. There is no sentential "because", no "makes it the case that" and no logic of grounding. | Metaphysics, Mind, interlevel, law, intentionality. |
| Focus and exclusion ("only", "alone", "just", "merely", "even") | 170 | only/alone 144; even 38 | LOGICNOEXISTENCE: "Logic alone does not prove that infinitely many things exist." CHINESEROOM: "Running a program is not enough for understanding." BIOLOGICALVIEW: "Running a program alone does not make a digital computer conscious: …" HEDONISM: "Only experiences are intrinsically good or bad for us." | Partial. "Only Fs are G" is ∀. "X alone does Y" is sufficiency of a restricted source and has no reading. | Epistemology 33 %. Political 26 %. |

### H. Degrees, comparison, vagueness

| Phenomenon | Est. claims | Cue hits | Examples | Engine | Where |
|---|---|---|---|---|---|
| Comparatives, superlatives, equatives, degree modifiers | 230 | 229 / 117 (more/less than 60; superlatives 89; as X as 17) | BETTERNOEVIL: "Some possible world without evil beats every world with evil." CITIZENSFIRST: "A country ought to give more weight to the interests of its own citizens than to the interests of foreigners." ITERATE: "…a duty to keep giving until giving more would cost them as much as it helps others: that is, most of what they have." IMPARTIAL: "…the life of a stranger far away counts as much as the life of a stranger nearby." | Partial. `better(x,y)`, `larger(x,y)`, `better_off` and `lowers` exist. There are no degrees, no equatives, no differential comparison ("far more") and no comparison of amounts. 97 skip reasons cite quantity. | Economics 80 %. Political 34 %. Ethics 28 %. |
| Vagueness as topic and vague predicates in claims (heap, borderline, rich, serious, decent, enough, large, healthy) | 200 (about 12 are about vagueness itself) | 208 / 104 | HIGHERORDER: "The boundary between clear cases and borderline cases is not sharp." TOLERANCE: "For every number n: if n + 1 grains make a heap, then n grains make a heap too. …" PUBLICHEALTH: "The government has a duty to pay, from taxes, for at least a decent minimum of healthcare for everyone living in the country." | **None.** Classical bivalent logic. Sb is skipped. Vague predicates are treated as sharp. | Economics 74 %. Political 27 %. vagueness, composition. |

### I. Kinds, properties, act types

| Phenomenon | Est. claims | Cue hits | Examples | Engine | Where |
|---|---|---|---|---|---|
| Kind terms and properties as objects | 120 | 122 / 72 | COEXTENSION: "Some distinct properties have exactly the same actual instances: having a heart and having a kidney." SEXGENDER: "Being a woman or a man is not just being an adult human female or male." SELFPREDICATION: "Every transcendent universal has the property it is: largeness itself would be large." | Partial. `property`, `kind` and `instance(x,q)` reify properties. No property can be built from an open formula ("being an adult human female"). | Metaphysics 20 % (properties, forms). Mind 17 %. gender, race. |
| Act-type nominals as subjects ("Punishing the innocent …", "Giving any weight to race …", "It is permissible to …") | 120 | 66 / 50 (lower bound) | NOSCAPEGOAT: "Punishing the innocent is never justified." OMNIVORE: "Eating meat is permissible." PROPERTYVIOLENCE: "…damaging what people own harms them, and is violence too." | Partial. Acts are things. Kinds of act are constants with `instance`. No general gerund to act-type builder exists. | Ethics, Political, Economics. |
| Exhaustive classifications ("A, B or C"; "either … or") | 30 genuine (60 cue hits include plain lists) | 60 / 23 | SEMANTICVIEWS: "Every sentence's semantic content is fixed by obvious indexicals alone, or by a limited set of context-sensitive expressions, or by context throughout." THREEVIEWS: "Well-being is experience (hedonism), desire satisfaction, or having the things on an objective list." REGRESS: "If some beliefs are justified, chains of justifying reasons end in basic beliefs, go in a circle, or go on forever." | Faithful as disjunction. The logic does not mark it as a premise or check whether the options exclude each other. | Language & logic 8 %. Political 8 %. properties, intentionality, attitudes, truth_theories, skeptic_responses. |

Other genuine exhaustive claims: PROPKINDS, PROPOSITIONKINDS, BELIEFNATURE,
INTENTIONALITY, MEANINGFIXED, TRUTHTHEORIES, AESTHETICKINDS, TWOROUTES,
THREESOURCES, ONERELATION, GROUNDS, GOVERNING, EXPLAIN, TEMPINTR,
MORALGROUND, INCOMPLETE, NOINTRINSICNATURES, NOINTERFERE, GENDERREAL,
UNIVERSEDETERMINATE, BANKSHIFT, GENBIV, LEM.

### J. Text structure and wording

| Phenomenon | Est. claims | Cue hits | Examples | Engine | Where |
|---|---|---|---|---|---|
| Bundled or argumentative claims (colon gloss, "so", "since", "because", more than one sentence) | 400 | 406 / 94 (colon 224; so/since 161; 2+ sentences 27) | MODALCOLLAPSE (three sentences, below). NOSACRIFICE: "No one has a duty to give their life to save five strangers, so a bystander may refuse to turn the trolley onto himself; then, if he may not turn it onto the one, turning in the switch case is not permissible." AMELIORATE: "We ought to define gender terms so that they best help to end gender injustice (ameliorative project). Our present gender concepts do not, so we ought not to keep their present meaning." | The conjunction is faithful. "Since", "so" and "because" assert a link between the parts that the formula drops. This breaks "one sentence, one formula". | All subfields (25–40 %). |
| Parenthetical labels and glosses | 99 (atoms 120) | 99 / 120 | CONSEQ: "… (Consequence Argument)." FUNCAI: "(contested: psychofunctionalists need not accept)" | Not logic. It is metadata in the claim string. | Everywhere. |
| Examples inside a claim ("e.g.", "such as") | 40 | 43 / 34 | GRATUITOUS: "(e.g. a fawn dying slowly in a forest fire)". MOREGUNS: "by murder, suicide and accident". | Not logic. An example is an instance claim or illustration that the formula drops. | Mind, Political, Ethics. |
| Loaded, figurative or non-literal wording | 60 | 215 / 101 (broad cue) | SENSELESSEMPTY: "What has no sense conveys no insight: what we cannot say we cannot whistle either." EXPLOITATION: "Capitalism exploits workers: capitalists wrongly take part of the economic value that workers produce." JOINTS: "One meaning of 'there exists' carves reality at its joints better than every other, …" STOPWORKBAR: "…those who work would carry those who do not." | Not applicable. The words need a literal rewrite. "Wrongly" and "genuine" carry evaluative content that the formula drops. | Science & maths 37 % (broad cue). Language 25 %. Theology 23 %. |

## Subfield profile (percent of a subfield's claims with the cue)

The full table comes from `uv run python -m cnl.scan_phenomena --subfields`.
These are the main contrasts:

- **Economics (107 claims)** is the hardest for FOL. 80 % have comparatives,
  74 % have vague predicates, 71 % are deontic, 51 % have proportional
  quantifiers and 18 % are counterfactual. Most atoms are skipped.
- **Political & social (269)** is deontic (66 %) and full of descriptions (39 %)
  and anaphora (69 %). Nested quantifiers peak here (6 %). Collective
  plurals peak here ("a people", "citizens").
- **Ethics (228)** is deontic (50 %) and comparative (28 %). It uses
  thought-experiment descriptions and counterfactuals (10 %).
- **Epistemology (108)** has the most attitudes (45 %) and the most
  probability (14 %). It is the main home of "only", "alone" and "by
  reflection" (33 %) and of embedded "that" clauses.
- **Metaphysics (179)** has the most tense and time (35 %), causal and
  grounding talk (34 %), kinds and properties (20 %) and events (16 %).
- **Theology (64)** has the most existentials (56 %) and the most alethic
  modality (37 %). It has the S5 claims and definite descriptions of God.
- **Language & logic (67)** has the most quotation (20 %), hyperintensional
  talk (10 %) and self-reference (10 %). Its universal rate is high (44 %).
- **Mind (110)** has generics ("mental states", "cats") and the most mass
  nouns ("consciousness"). Attitudes reach 20 %.

## What the current engine cannot express at all

- Proportional quantifiers (most, many, few, much, little).
- Arithmetic and numerals (n + 1, one half, forty hours, 2050).
- Counterfactuals and subjunctive "would".
- Vagueness: borderline cases, tolerance and vague predicates.
- Presupposition as presupposition: the logic is bivalent and has no
  failure value.
- Anaphora and ellipsis across claims ("If so", "these two", "so is X").
- Interrogative complements (whether, which, how much).
- General that-clauses and quantifying into attitude contexts (de re).
- Exception-tolerant generics and "tend", "mainly", "on average".
- Sufficiency of a restricted source ("X alone", "is enough for").
- Degrees and amount comparison: equatives, "far more", "as much as".
- Explanatory "since", "so" and "because" between the parts of one claim.

## Hard sentences (each combines several phenomena)

1. MODALCOLLAPSE: "If every fact has an explanation that necessitates it,
   the conjunction of all contingent facts has one. A necessary explanation
   would make that conjunction necessary; a contingent one would be part of
   it and explain itself. So no fact is contingent."
   It combines quantification over facts, an infinite conjunction as one
   object, hyperintensional explanation, modality, "one" anaphora,
   subjunctive "would" and a three-sentence argument.
2. LOTTERYPARADOX: "In a large lottery where every ticket has the same
   chance, the threshold makes it rational to believe of each ticket that it
   loses; conjunction then gives the inconsistent belief that all lose and
   one wins."
   It combines de re belief (quantifying in), a vague "large", chance,
   rationality, a cross-claim definite ("the threshold"), a belief in a
   conjunction and nested quantifiers.
3. KNOWABILITY: "If every truth is knowable, every truth is known:
   otherwise 'p, and no finite knower knows p' would be a knowable truth,
   which it cannot be."
   It combines quotation with a schematic variable, possible knowledge,
   a negative quantifier inside a quoted sentence, "otherwise", a
   counterfactual and a relative-clause anaphor.
4. SELFCOST: "A bystander who would not turn the trolley onto himself, were
   that an option, may not turn it onto the one."
   It combines a generic indefinite, a counterfactual with an anaphoric
   "that", a reflexive, a donkey pronoun, deontic "may not" and a
   scenario definite ("the one").
5. BIVSHARP: "If every meaningful statement is true or false and heaps
   exist, then for some number n, 'n grains make a heap' is false and
   'n + 1 grains make a heap' is true."
   It combines a vague predicate, arithmetic, quantifying into quotation,
   a truth predicate on quoted sentences and a generic bare plural.

Runners-up:

- INSCRUTABLE: a mass noun, a scope of "no" under "know", "would justify"
  and an epistemic-against-moral "justify".
- ITERATE: aspect, "until", a counterfactual comparison and "most of what
  they have".
- QUANTIFIEDBELIEF: quantification over propositions and quoted inference.
- SIMPLEDEP: a counterfactual definition with schematic c and e.
- PERCEIVEDBYGOD and PERCEIVERISGOD: the ∀∃ against ∃∀ shift, which is the
  motivating case.
