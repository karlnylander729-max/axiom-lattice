# Review round 2 (2026-11-25/26)

Seven independent reviewers, 15 clusters each, read-only. 166 findings;
the lead accepted all. Severity H = an error a philosopher would call wrong,
M = imprecise or misleading, L = nit. Fix agents work through the sections
in order; each finding states the fix to apply unless a better fix keeps
the same meaning.

## Lead decisions (apply everywhere)
- **Label rule.** A single-response label (one dropped axiom) describes only
  what that drop says. Doctrine names and people go only on labels keyed to
  an exact set of drops. Several findings (mind #4, identity #5, reference
  #1, justice #3, abortion #3) are this one error: the namer joined doctrine
  labels into contradictory names. While fixing a cluster, check its
  composite names for the same problem. — done (every cluster touched in this pass)
- **God (theology #2).** "God"/"perfect God" mean omnipotent, omniscient,
  wholly good. Remove their Lean pointer; Creation.Perfect is the formal
  content of BESTCREATION (point the "feasible"/BESTCREATION notes there). — done
- **Gratuitous evil (theology #4).** Strengthen lean/Theology.lean:
  `Gratuitous C := C.evil C.actual ∧ ∃ v, C.feasible v ∧ C.better v C.actual ∧ ¬ C.evil v`
  (a better feasible world that lacks the evil); keep the theorem
  perfect_no_gratuitous (it still holds) and re-check. — done
- **McKinsey (epistemology #3).** Restate APRIORIWATER as: a priori knowledge
  of the water conditional + privileged access → Aw (that is what
  lean/Apriori.lean `mckinsey` proves); make Ea → (a priori water
  conditional) a separate droppable bridge (Dry Earth: Boghossian 1997;
  McLaughlin & Tye; Brown); note that transmission failure (Wright, Davies)
  needs a non-closure semantics (closure is built into the relational model). — done differently: APCLOSURE/atom Cl merged into APRIORIWATER (Wright, Davies label its drop)

## A. Free will, political, legal (reviewer 1)
1 H libet: remove "Libet" from CONSCIOUSWILL label; make the veto view reachable (assert S via import SOURCE, or add a premise conflicting with ¬Vt). — done
2 H molinism TRANSWORLD: Plantinga claims only possibility; reword "possibly, transworld depravity holds" (modal reading) or mark stronger than Plantinga. — done (marked stronger than Plantinga; the modal reading would break CCFINFEAS)
3 H justice: Rawls's background-justice reply = drop LIBERTYUPSETS; move label; VEILPATTERN drop gets a neutral label. — done
4 H capital: Cs never asserted, so DETERRENT never dropped; assert Cs (import from punishment or premise) so denying deterrence is a real response. — done (new premise CONSEQPUNISH: Cs)
5 M Rr atom / SOURCERR / term "respond to reasons": moderate reasons-responsiveness + ownership (Fischer & Ravizza), not strong reactivity. — done differently: Rr text now weak reactivity (what Agent.ReasonsResponsive defines); receptivity in the term, ownership noted in SOURCERR
6 M vocabulary "justice"/"fair": neutral gloss of justice; add moral sense of fair (one sense: "treating people as they are due, without bias"), coin sense → "fair coin" wording. — done (also closes G23)
7 M vocabulary "value" (also C1, D10): neutral gloss "worth: how good or important something is"; add to LOADED; Xp uses a TERM "economic value". — done (also closes C1, D10)
8 M vocabulary "deserve"/"merit": gloss deserve without merit ("to be fittingly the subject of good or bad treatment because of what one is or did"). — done
9 M atom Ca: "the distribution of natural talents is a common asset" (Rawls 1999/2001). — done
10 M Rg/PRIORITYRIGHT: "comprehensive view of the good life". — done (new term "comprehensive view")
11 M justice Nozick position keeps MERIT: label MERIT drop "income is not a matter of desert (Rawls; Nozick: entitlement)"; name Nozick on drop {MERIT, PATTERNED, VEIL}. — done differently: names moved off the single-drop MERIT label (label rule); Nozick on {MERIT, PATTERNED, VEIL}, Rawls on {MERIT, LIBERTYUPSETS}
12 M laws Gv "(necessitation)": cite Armstrong only, or drop "(necessitation)" (Maudlin: primitive laws). — done ("(necessitation)" dropped; Armstrong and Maudlin in sources)
13 M politics anarchism label: "(Wolff; a posteriori: Simmons)". — done differently: "(a priori: Wolff 1970; a posteriori: Simmons 1979)", since the given form displays as "(a posteriori)" only
14 L politics Raz label: "authority helps us act on our reasons (Raz: service conception)". — done
15 M capitalism CONSENTINGADULTS modifier: Cohen 1995 ch. 4 for self-ownership + joint world ownership. — done
16 L punishment PUNISH label: "no punishment is justified; quarantine instead (Pereboom, Caruso)". — done
17 L TERM "exploits": "appropriates surplus value: labour beyond what wages pay for (Marx 1867)". — done (new term "economic value")
18 L time_fatalism PASTTRUTH label: replace Sider with Adams 1967. — done
19 L libet SOURCEWILL, laws GOVKEEP: mark "(contested)" + source/opponent. — done
20 L unnamed/unreachable: name moral_luck drop CPBLAME, punishment drop CONTROLDESERT; make BASICINCOME, CPSOURCE, VETONEURO, DETERRENT reachable where natural. — done: CPBLAME, CONTROLDESERT named; VETONEURO (libet) and DETERRENT (capital) reachable; BASICINCOME, CPSOURCE skipped: reachable only jointly (need ¬De / ¬S), no natural in-cluster premise
21 L freewill P.F. Strawson position: add "(neutral on determinism)". — done
22 L vocabulary "community": one human sense; reword "ecosystem". — done

## B. Mind and consciousness (reviewer 2)
1 H intentionality SWAMPMAN: Davidson 1987 denies Swampman thinks; source "case from Davidson 1987, who denies it". — done
2 H lucas_penrose NOIGNORABIMUS label: remove "(Gödel)". — done
3 H interlevel IDENTITYREDUCES label: not token identity; relabel "identity despite multiple realization (disjunctive or local properties)". — done
4 H mind composite labels (illusionism + dualism): apply the label rule; exact labels for {QUALIA, CLOSURE}, {QUALIA, NOOVER}, {QUALIA, MENTCAUSE}. — done (exact labels; CLOSURE/NOOVER single labels now neutral; dualism names moved to the NATONLY/MINDNAT modifiers)
5 M identity ANIMAL label: plain "we are not animals"; constitution view (Baker) only on {ANIMAL, SOUL}. — done
6 M other_minds BIOLOGICALVIEW: "computation alone does not make a digital computer conscious" (cf. Searle 1980, 1992), or cite a real holder of ¬Kd. — done differently: atom Kd sharpened to "conscious by running the right program", so ¬Kd is Searle's view; four claims updated
7 M mind MENTCAUSE label: "epiphenomenalism" (C covers all mental states). — done
8 M hard_problem Qm/METAPROBLEM/DEBUNKING: flag Qm contested; split DEBUNKING into Qm → no justification, and no justification → ¬Q. — done (new atom Qj, new axiom NOREASONNOQ)
9 M extended_mind Xm: "Otto's notebook entries are part of his belief". — done (atom Xm and two claims)
10 M perception: add Nk → ¬Sj (naive realism excludes sense data). — done (new axiom NAIVENOSENSEDATA)
11 M action WANTMOST: Holton 2003 or 2009, not 1999. — done (Holton 2009)
12 M vocabulary "memory": "a mental capacity or state that keeps information or past experience". — done differently: "ability" for "capacity" (banned word)
13 L machine_minds ZOMBIE: Aq as "a zombie world" or note local/global gap in proof field. — done (Aq now a zombie world; new term "zombie world" carries the Lean pointer)
14 L panpsychism label: "cf. Chalmers 2017"; Goff 2017 / Roelofs 2019. — done
15 L attitudes label: Strawson 1994 + Kriegel 2011; Pitt as cf. — done
16 L vocabulary "behaviour": "what a thing (animal, person or machine) does in response to its surroundings". — done
17 L vocabulary "animal" (also D23): "a many-celled living being that eats other organisms and can usually move". — done differently: "as a rule" for "usually" (banned word); also closes D23
18 L vocabulary "brain": "the organ in the head at the centre of the nervous system". — done
19 L perception NOSENSEDATA text: atom wording. — done
20 L identity FISSIONGOOD label: "fission is worse than ordinary survival". — done
21 L mind NOIDENTITY label: "(Smart 1959; Place 1956; cf. Kim 2005)". — done
22 L conscious_beings NERVOUSSYSTEM: drop Searle cite. — done
23 L lucas_penrose FUNCCOMP note: "and consistent: contested". — done
24 L TERM "externalism": add "motivational externalism" term if labels need it. — done differently: label now says "moral judgments do not necessarily motivate (motivational externalism)"; no term needed

## C. Theology and ethics (reviewer 3)
1 H vocabulary "value": see A7. — done (via A7)
2 H God/perfect God: see lead decision. — done (lead decision)
3 H theology: add Ne → V (natural evil is evil). — done (new axiom NATURALISEVIL)
4 M-H Gratuitous: see lead decision. — done (lead decision)
5 M meaning_of_life: Kahane 2014 → COSMIC label. — done
6 M particularism HOLISMPART: "cf. Dancy 2004 (holism supports, not entails, particularism)". — done (in sources)
7 M double_effect: Foot 1967 as critic of DDE; add negative/positive duties answer to TROLLEYPROBLEM drop label; TERM DDE sources. — done (TERM sources: Aquinas; Quinn 1989; criticized by Foot 1967)
8 M ontological POSSIBLENOGREAT label: Plantinga 1974 only "rationally acceptable". — done ("cf. Plantinga 1974" on the label; the rational-acceptability note in MODALONTOLOGICAL sources)
9 M virtue label: Hursthouse 1999; Anscombe 1958 only as revival. — done ("Hursthouse 1999; cf. Anscombe 1958")
10 M finetuning DESIGNGOD sources: "denied by Hume 1779, Dialogues V, XI (Philo)". — done
11 M theology NATFREE drop label: "natural evil serves other goods (stable laws: Swinburne; soul-making: Hick)"; mark NATFREE as what the FWD needs for natural evil. — done (mark in NATFREE sources)
12 M sufficient_reason label: drop Hume/Edwards names (Hume–Edwards principle is an objection). — done
13 M wager: split Bg into epistemic vs practical rationality, or make Ee "in any sense"; coordinate with E9. — done: Ee "practical reasons for a belief never make it rational in any way, epistemic or practical" (also narrows it as E9 asks); Bg "rational in some way, epistemic or practical"; EVIDENCEONLY now a premise (reformed epistemology denies it); also closes E9
14 M vocabulary "great/greater/greatest": "better, more excellent". — done (great = excellent; amount uses reworded: "much suffering", "larger expected value")
15 M TERM "meaningful life": drop "for the one who lives it". — done
16 L theology NOANGELS: possibility, or drop attribution. — done (attribution dropped from the label; NOANGELS sources note Plantinga claims only possibility)
17 L double_effect Sf: "a bystander who would not turn the trolley onto himself may not turn it onto the one". — done differently: Sf takes that text, so SELFCOST becomes `Sf` and NOSACRIFICE `Sf → ¬Sw` (same conflict set)
18 L practical_reason: drop Velleman from the moral-law label. — done
19 L metaethics: T atom add "(robust)" so quasi-realists can affirm minimal moral facts. — done ("robust moral facts exist: ..."; new term "robust")
20 L TERMS switch case/footbridge: Thomson 1985 (driver: Foot 1967); footbridge Thomson 1976. — done
21 L theology GRATUITOUS: drop "Probably" or note simplification. — done (dropped; sources note Rowe argues only probability)
22 L normative: Schroeder 2021 for reasons-first. — done
23 L TERM "agent-relative constraints": remove clause that makes CONSTRMIN definitional. — done (CONSTRMIN now a premise in depth.py)
24 L euthyphro docstring (no T); theology LOVENOHIDING source Schellenberg 1993. — done
25 L vocabulary "love": one sense. — done ("to have a strong positive feeling for (a person, thing or activity)")

## D. Value, applied, social (reviewer 4)
1 H law AUTHORITYSOURCES: new atom Lc "law claims legitimate authority"; Lc → ¬Pl; unlink from Ah. — done (atom Lc "every legal system says of itself that it has legitimate authority", since "claim" is banned; new premise LAWAUTHORITY)
2 H abortion: limit Rn/PEOPLESEEDS to sex with contraception; conclusion "some first-trimester abortions are permissible", or cite "cf. Thomson 1971; Boonin 2003". — done (Rn and PEOPLESEEDS limited to contraception; BODYRIGHTS cites "cf. Thomson 1971; Boonin 2003"; Bp unchanged)
3 H abortion FLOFETUS label: McMahan rejects animalism; move him to ANIMAL drop ("embodied minds: McMahan 2002; constitution: Baker 2000"). — done
4 H gender SEXGENDER: cut to the contested step ("'woman' names a gender, not a sex"); Byrne/Stock keep the sex/gender distinction. — done (sources note Byrne and Stock)
5 M-H animals Carruthers: move to {SUFFERCOUNTS, MARGINALCASES}. — done
6 M abortion PERSONINFANT label: "killing newborns is wrong for reasons other than a right to life (Warren 1973, postscript)". — done
7 M aesthetics BETTERFACT: "mind-independent" in text; label "better taste without mind-independent facts (Hume)". — done
8 M environment LASTMANVALUE: "cf. Hill 1983" or an anthropocentrist (Passmore). — done (cf. Hill 1983)
9 M animals FLOANIMALS: "if the wrong of killing is the loss of a valuable future, killing animals for meat is wrong"; note shift. — done
10 M vocabulary "value": see A7. — done (via A7)
11 M vocabulary "woman"/"gender": neutral glosses (category opposed to man; what fixes it is disputed). — done (also "man")
12 M race: Andreasen → "both biological and social" position (with Hardimon), or cf. — done
13 M death MORELIFE: claim matches formula or "cf." + bridge note. — done (claim matches formula; bridge note in sources)
14 M-L population NONIDENTITY label: "the choice is wrong though worse for no one (wide person-affecting: Parfit 2017; contractualist: Kumar 2003)". — done
15 M-L Hd atom: "only experiences matter (experientialism, including hedonism)". — done (new term "experientialism"; term "hedonism" now pleasure and pain only)
16 L aesthetic_experience TRAGEDY: Hume's conversion theory. — done
17 L enhancement BENEFICENCEENH: Savulescu 2005, or cf. + bridge note. — done (Savulescu 2005 + bridge note)
18 L death NOSUBJECT label: "eternal, or before death (Feldman 1991; Pitcher 1984)". — done
19 L law LEXINIUSTA: "on the strong reading; cf. Finnis 1980". — done (label and sources)
20 L TERM "intrinsic value": "value a thing has because of its intrinsic properties" (cf. Korsgaard 1983). — done
21 L animals "(speciesism)": "only human suffering counts directly (human-kind view: Cohen 1986; cf. Williams 2006)". — done
22 L vocabulary "female"/"male": gamete organization, not current production. — done
23 L vocabulary "animal": see B17. — done (via B17)
24 L race CLUSTERS: "cf. Rosenberg et al. 2002; Spencer 2014". — done

## E. Epistemology (reviewer 5)
1 H reference DESCRIPT label: "anti-descriptivism (Kripke 1980)" (label rule). — done
2 H reference Ds: "a name means the same as a description speakers associate with it" (Kripke allows reference-fixing descriptions). — done (atom Ds and the DESCRIPT claim)
3 H language APRIORIWATER/Lean: see lead decision. — done (lead decision)
4 M-H apriori REVISABLE label: Carnap, Grice & Strawson → ANALYTICFIXED drop; Putnam 1978 for REVISABLE drop. — done (Carnap 1950 and Grice & Strawson 1956 on the ANALYTICFIXED drop, "by a change of language"; Putnam 1978 on REVISABLE; apriori's MATHKNOW label now bare, as F5)
5 M-H metaphilosophy VARIATION label: Nagel 2012 / Nagel, San Juan & Mar 2013; Machery et al. only as contested note. — done
6 M regress ONLYBELIEFS label: "experiential foundationalism"; classical (Fumerton 1995) vs modest (Pryor 2000). — done differently: "experiential foundationalism, classical or modest" (Fumerton 1995; Pryor 2000), since lowercase tags inside the brackets display
7 M vocabulary "know": "to be aware that something is so, where it is so". — done differently: "to be conscious that something is so, where it is so" ("aware" is banned)
8 M skeptic_responses pragmatic label: Rinard 2018; Wright 2004 as cf. (epistemic entitlement, acceptance). — done (Rinard 2018; cf. Wright 2004; Hume 1739)
9 M skeptic_responses externalism + EVIDENTIALISM: narrow Ee to "practical reasons never make a belief rational" (coordinate C13; check wager). — done (with C13)
10 M skeptic_responses Xe: "our experiences alone (not our perceptual beliefs) favour...". — done (atom Xe and four claims)
11 M contextualism invariantists forced to NOBIV: add link (e.g. Bl ∧ Ns → X) or leave X open. — done: new premise INVARIANTANSWER `Bl ∧ ¬Cx ∧ ¬Rx → X` (low-stakes knowledge plus closure); invariantists may now answer the skeptic, and closure deniers drop it (Dretske, Nozick)
12 M justification Rl: "reliability of the producing process is the core of justification"; sufficiency separate. — done (Rl: reliable production "is what mainly makes it justified"; sufficiency is now stated in CLAIRVOYREL)
13 M TERM "warrant": "what gives a belief positive epistemic standing (justification or entitlement)" (Wright 2000; Burge 1993). — done (new term "entitlement")
14 M-L metaphilosophy INTUITIONEVIDENCE label: restrictionism (Alexander & Weinberg 2007); drop Quine 1969 or general only. — done
15 L-M knowledge_analysis label: "(no false lemmas: Clark 1963)", no barn-case holder. — done differently: "(cf. Clark 1963)", since "(no false lemmas: Clark 1963)" displays the tag twice
16 L-M vocabulary "innate": "not learned from experience (possibly triggered later)". — done
17 L vocabulary "idea": Locke's sense. — done ("whatever the mind is directly conscious of when it thinks or perceives")
18 L vocabulary "experience": "perceptual or other conscious awareness of the world through the senses". — done differently: "a conscious episode of a subject, such as perceiving through the senses, feeling or imagining"; the given gloss would exclude non-perceptual uses (Hd, Lj, panpsychism)
19 L vocabulary "justify": "to make (a belief or act) right or proper to hold or do". — done
20 L regress label: "(cf. Sextus Empiricus, who suspends judgment)". — done
21 L TERM "sense data": "objects of direct awareness that, on most theories, depend on the perceiver". — done ("conscious" for "awareness"; "the one who perceives them")
22 L knowledge_analysis label: Hetherington 2001 (Weatherson only cf.). — done
23 L induction/science IBE label: "inference to the best explanation is not a rational rule (van Fraassen 1989)". — done (induction and science)
24 L knowledge_analysis id PRIME: rename NOCONJANALYSIS (update all references and depth.py). — done (knowledge_analysis, depth.py; no other references)

## F. Logic, language, metaphysics (reviewer 6)
1 H foundations: make foundational views rivals (FORMALISM no longer forced on intuitionists/structuralists): e.g. La ∨ Fg ∨ Ko ∨ St + pairwise exclusions, or Ko → ¬Fg and structuralism ⟂ Fg. — done differently: FORMALISM `Fg ∧ ¬Nt ∧ ¬Us`, INTUITIONISM `Ko ∧ ¬Fg` (each formula now matches its claim), new premise STRUCTURALISM `¬Nt → Us` (new atom Us); pure formalism is now its own position
2 H continuum: weaken PLATONISMUNIVERSE to "Ao ∧ ¬Mw → Uw", or let pluralists drop it with Hamkins attached. — done (`Ao ∧ ¬Mw → Uw`; pluralists keep abstract objects)
3 H rules: primitivism label → FINITESTATE drop; PRIMITIVEFINITE drop unnamed-neutral. — done
4 H metaontology VERIFICATION: restrict to Ev → ¬Hv, or cite Ayer 1936; move Carnap 1950 to easy ontology / external-questions variant. — done differently: formula kept, source now Ayer 1936; Carnap 1950 on the easy-answers label (internal questions); anti-realism label Ayer 1936, cf. Chalmers 2009
5 H mathematics MATHKNOW label: bare "no mathematical knowledge"; "fictionalism (Field 1980)" on {MATHKNOW, INDISP} or ¬Ao positions. — done (also in apriori)
6 H properties Cy: "properties are classes of their instances"; possibilia only in CLASSPOSSIBLE. — done ("sets of their instances": "class" is not in the vocabulary)
7 H TERM "vague": "Having borderline cases" (Williamson 1994; Fine 1975). — done
8 M-H vagueness GENBIV label: "truth-value gaps or degrees of truth (supervaluationism: Fine 1975; degree theory: Machina 1976; Smith 2008)". — done
9 M-H vocabulary "sense": TERM "sense (of a sentence)" (Wittgenstein 1921) or mark LOADED; fix saying_showing. — done: new term "has sense" (Wittgenstein 1921); Fh now "some sentence about logical form has sense"
10 M-H rules COMMUNITYISOLATED: cite Malcolm 1986; "denied by Kripke 1982, p. 110". — done
11 M vocabulary "transparent": "of truth: 'S is true' and S can replace each other". — done
12 M truth LIAR text: "...are not all true". — done
13 M logic SORITESLEM label: drop supervaluationism pointer (or reword Sh). — done
14 M logic ANTIEXCEPTIONALISM: derive only from Im (REVISABLELOGIC), not a bare axiom. — done: ANTIEXCEPTIONALISM removed; logic imports REVISABLE (Im), so Xl follows only by REVISABLELOGIC
15 M saying_showing INSIGHT label: "the theory is true but senseless and conveys nothing" (resolute readers deny the doctrines). — done ("the theory conveys no insight: it is plain nonsense ..."; resolute reading denies doctrines)
16 M propositions: Stalnaker 1984 → COARSEWORLDS drop. — done
17 M foundations FORMALISM sources: Heine 1872, Thomae 1898 (as attacked by Frege 1903); Curry as cf. — done
18 M foundations INTUITIONISM: "mental constructions" to Brouwer, Heyting; Dummett only on Ko/¬El. — done
19 M foundations Maddy 1997: cite Zermelo 1908 / Quine 1960 for free-choice; Maddy cf. — done (on the WHICHSETS label)
20 M-L truth GENBIV label: "(Kripke 1975; cf. Field 2008, paracomplete)". — done
21 M-L truth_theories: Armstrong 2004 → CORRESPONDNEGATIVE. — done
22 L-M vocabulary "know": see E7. — done (via E7)

## G. Science, time, metaphysics (reviewer 7)
1 H necessity NOIMPRESSION label: Anscombe denies necessitation; cite Fales 1990 or move Anscombe to a non-necessitarian position. — done (Fales 1990)
2 H necessity CAUSALNECESSITY sources: Bird 2007 / Ellis 2001, not Mumford & Anjum 2011; keep Armstrong 1983. — done
3 H quantum many-worlds labels: BRANCHPROBABILITY drop "subjective uncertainty about which branch (Saunders 1998; Vaidman 1998; Wallace 2012)"; PROBRULE drop "rational weights over branches, not probabilities (Deutsch 1999; Greaves 2004)". — done
4 H selection SOMEUNIT label: drop Sober & Wilson, or allow groups in addition to genes/organisms. — done (citation dropped)
5 M science PMI text: "probably not even approximately true either". — done
6 M science PMI label: "the induction fails: past failures do not transfer to current theories"; Worrall not here. — done
7 M survival DUPLICATION: Williams 1956-57. — done
8 M quantum QBism label: drop Healey or label him separately (pragmatism, no ¬Os). — done
9 M mctaggart APRESENT: "the future is not as real as the present (presentism or growing block)". — done
10 M vocabulary "time": "the dimension in which events happen and things change". — done
11 M transcendental rationalism label: remove Leibniz/Wolff or note "Kantian forms + intellectual knowledge of things in themselves". — done (names removed; label notes Kantian forms plus intellectual knowledge)
12 M transcendental realism labels: citations only on the clause held ("geometry: Reichenbach 1928"; "the thesis argument fails"). — done differently: clause reworded to "the thesis argument fails" (Russell 1914) beside geometry (Reichenbach 1928); per-clause tags display badly
13 M coincidence OVERLAPPINGWORMS: Lewis 1986 §4.4-4.5; "worm theory, not Sider's stage view". — done
14 M coincidence NOCOINCIDENCE: Olson 2001 / Burke 1992; "named in Bennett 2004, who resists it". — done
15 M coincidence Gibbard label: sortal-relative modality, or move to DERE. — done (moved to DERE)
16 M quantum FOLIATION: "Maudlin 2011; cf. Bell 1964 (nonlocality)". — done
17 L-M quantum PSIONTIC label: "Spekkens 2007; Leifer 2014". — done
18 L-M newcomb DOMINANCE label: Ahmed 2014; Horgan as backtracking note. — done
19 L-M spacetime BUCKET: "Newton 1687; cf. Earman 1989 (structure, not substance)". — done
20 L spacetime Barbour & Bertotti → Mach label. — done
21 L-M science_values: Rudner 1953 on the label; Douglas 2009 on INDUCTIVERISK / "can be either". — done
22 L necessity regularity label: "(Hume 1748, on the traditional reading)". — done ("traditional reading: Hume 1748")
23 L vocabulary "fair": see A6. — done (via A6)
24 L TERM "meiotic drive": "...of a carrier that has one copy". — done
25 L vocabulary "chance": "an objective probability of an event"; indeterminism stays in Qr. — done

## Follow-ups (accepted by the lead after pass 2)
F+1 M wager encoding: VALUERATIONAL said practical reasons can make belief rational, but its formula did not clash with Ee. — done: VALUERATIONAL `Wa → Bg` → `Wa → Bg ∧ ¬Ee`. New conflict {NOEVIDENCEEITHERWAY, WAGERVALUE, VALUERATIONAL, EVIDENTIALISM}; the position "the wager succeeds + evidentialism + properly basic belief" now also drops VALUERATIONAL.
F+2 H abortion (D2 completion): Thomson's premises must not yield general permissibility. — done: new atom Bf (permissible after rape or failed contraception); BODYRIGHTS `Bo ∧ ¬Rn → Bp` → `Bo ∧ ¬Rn → Bf`; PERMISSIBLE `Bp` → `Bp ∧ Bf` (permissible in general, so also in these cases); new premise KILLWRONGCASES `Kf → ¬Bf`. Thomson's position is the exact drop {PERMISSIBLE, KILLWRONGCASES}: "permissible after rape or failed contraception, even if killing the fetus is seriously wrong, though not in general"; {KILLWRONG, KILLWRONGCASES} is general permissibility (cf. Boonin 2003).
