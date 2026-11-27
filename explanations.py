"""Plain-language explanations of each debate, shown when a visitor opens it.

EXPLANATIONS maps each cluster module name to (question, summary).
"""

EXPLANATIONS = {
    "freewill": (
        "Can we act freely and be responsible if earlier events and the laws fix every event?",
        "Responsibility seems to need both the ability to do otherwise and being the true source of our acts. "
        "Determinism, a fixed past and fixed laws together remove both. "
        "Undetermined acts without agent causation seem to be mere luck, so indeterminism does not obviously help."),
    "mind": (
        "Are conscious mental states physical states?",
        "Zombie and knowledge arguments say that conscious states are not physical. "
        "Yet mental states cause behaviour, and every physical effect has a sufficient physical cause. "
        "Distinct mental causes that compete with physical ones would then make behaviour systematically overdetermined."),
    "metaethics": (
        "Are there moral facts, and do moral judgments state them?",
        "Moral judgments seem to be beliefs that necessarily motivate, yet no belief alone seems able to motivate. "
        "Moral knowledge needs mind-independent moral facts, but these facts seem not to be natural facts. "
        "That collides with the naturalist view that only natural facts exist."),
    "theology": (
        "Can an all-powerful, all-knowing and wholly good God exist in a world with evil and honest unbelief?",
        "Such a God would create a world that no feasible world beats. "
        "If every world is feasible and some evil-free world is better, no evil would exist. "
        "Gratuitous evil and nonresistant nonbelief press the same point, since a perfectly loving God would allow neither."),
    "epistemology": (
        "Do we know ordinary facts about the external world?",
        "We seem to know that we have hands. "
        "Knowledge seems closed under known entailment, yet we cannot know that we are not brains in vats. "
        "Epistemic reasons also seem real and non-natural, which conflicts with the view that only natural facts exist."),
    "time_fatalism": (
        "If truths about the future are already fixed, can anyone do otherwise?",
        "If statements about the future are already true, or God already knows them, those past facts seem to fix what we will do. "
        "With the past kept fixed, no one could then do otherwise. "
        "Blocking this means denying bivalence, the reality of the future, God's foreknowledge, or that such truths are wholly about the past."),
    "identity": (
        "What makes a person at one time the same person at a later time?",
        "Psychological continuity seems to suffice for survival, yet fission would then make one person identical to two. "
        "No one can be identical to two distinct people. "
        "Rival answers say that we are human animals that persist by biology, or immaterial souls, but not both."),
    "mathematics": (
        "Do abstract mathematical objects exist, and how could we know about them?",
        "Mathematical knowledge needs mathematical truth, and that truth seems to need abstract objects. "
        "Yet we seem unable to know truths about abstract objects. "
        "Science seems to need mathematics, but abstract objects clash with the view that only natural facts exist."),
    "punishment": (
        "What can justify punishing someone?",
        "Punishment needs retributive grounds, which need basic desert and source freedom, or consequentialist grounds. "
        "Consequentialist grounds sometimes justify punishing the innocent, which seems never justified. "
        "If responsibility tracks only control, desert cannot separate a failed attempt from a completed crime."),
    "ethics": (
        "May we harm one person to save many?",
        "Act consequentialism says to do whatever makes the outcome best. "
        "That allows pushing one person off a footbridge to save five, and it demands giving most things away. "
        "Agent-relative constraints against harming forbid the push, but such constraints do not fit act consequentialism."),
    "death": (
        "Is death bad for the one who dies?",
        "Death seems bad, but a harm seems to need a subject who exists when it happens. "
        "If we are not souls, death ends us and leaves no such subject. "
        "More pressure comes from symmetry with prenatal non-existence and from the thought that endless life would become tedious."),
    "laws": (
        "Do laws of nature govern what happens, or only summarize it?",
        "If laws only summarize what happens, we could act so that they would be different. "
        "If laws govern, no available act leads to a world where they fail. "
        "The free will debate uses the second statement, so this choice bears on whether determinism removes our freedom."),
    "moral_luck": (
        "Can luck outside our control change how much blame we deserve?",
        "The control principle says that we are responsible only for what we control. "
        "Two drivers control the same things, yet the one who kills seems more blameworthy. "
        "Under the control principle, constitutive luck also removes all responsibility if no one has source freedom."),
    "science": (
        "Do our best scientific theories tell us the approximate truth?",
        "Predictive success seems best explained by approximate truth, if inference to the best explanation is reliable. "
        "Yet many successful past theories were not even approximately true, which suggests that current ones are not either."),
    "language": (
        "If thought content depends on the environment, can we still know our own thoughts a priori?",
        "Externalism says that thought content depends on the environment, and we seem to know our own thoughts a priori. "
        "Together with a priori knowledge of externalism, these would give a priori knowledge that water exists, which seems impossible. "
        "The same pair would also let us know that we are not brains in vats."),
    "justice": (
        "What makes a distribution of income and goods just?",
        "If deserving income needs deserving its bases, no one deserves market income, since no one deserves their talents. "
        "Justice may need a pattern of distribution, such as the one chosen behind a veil of ignorance. "
        "But free transfers upset any pattern, so keeping one needs continual interference in people's lives."),
    "politics": (
        "Can any state have legitimate authority over its citizens?",
        "A duty to act on our own moral judgment seems to rule out a duty to obey. "
        "Authority also seems to need consent, yet most citizens never consented."),
    "action": (
        "Can we freely act against our own best judgment?",
        "Weakness of will seems to happen. "
        "Yet if we always do what we most desire, and judging an act better means desiring it more, it cannot happen. "
        "A related question asks whether acting for a reason is just being caused by it, since deviant causal chains suggest otherwise."),
    "composition": (
        "When do many objects make up one further object?",
        "Composite objects seem to exist, but arbitrary sums such as a nose plus a distant tower do not. "
        "If composition is restricted, it must sometimes be vague. "
        "Yet existence, and so composition, seems unable to be vague."),
    "vagueness": (
        "Do vague words like 'heap' have sharp boundaries?",
        "If every statement is true or false, 'heap' has a sharp cutoff. "
        "Yet one grain never seems to make the difference between a heap and no heap. "
        "Allowing borderline cases with no truth value only moves the problem, since the line around them would then be sharp."),
    "aesthetics": (
        "Are some judgments of taste better than others?",
        "Some judgments of taste seem better than others, and that needs mind-independent aesthetic facts. "
        "Yet if all aesthetic disagreement is faultless, no such facts exist. "
        "Such facts would also not be natural, which clashes with the view that only natural facts exist."),
    "finetuning": (
        "Does the fine-tuning of physical constants for life point to a designer?",
        "The constants of physics seem fine-tuned for life, and that seems to need design or a multiverse to explain it. "
        "Without a multiverse, design follows, and a designer seems to be God. "
        "A God who is not a natural being clashes with the view that only natural facts exist."),
    "truth": (
        "What is the truth value of a liar sentence, which says of itself that it is not true?",
        "A meaningful liar sentence, transparent truth and bivalence cannot all hold together. "
        "Dropping bivalence for a truth-value gap invites a strengthened liar, if the language can say that a gappy sentence is not true."),
    "causation": (
        "Is causation production or difference-making?",
        "On the production view, a sufficient cause leaves no causal work for another cause. "
        "On the difference-making view, sufficient causes need not compete. "
        "But a preempting cause brings about the effect without making a difference, which suggests causation is more than difference-making."),
    "population": (
        "How do we compare outcomes that contain different people or different numbers of people?",
        "If an outcome is worse only when it is worse for someone, choosing to conceive a worse-off child seems not wrong. "
        "Yet that choice seems wrong. "
        "Every way of ranking outcomes implies that a vast population of barely worthwhile lives beats a smaller happy one, or breaks another plausible condition."),
    "persistence": (
        "How do objects persist through change?",
        "Objects change their intrinsic properties, as when something is bent and then straight. "
        "That change seems to need either temporal parts or the view that only the present exists. "
        "Yet if only temporal parts have each property, no single object has both and so nothing truly changes."),
    "machine_minds": (
        "Can a machine running the right program have a mind?",
        "If mental states are functional roles, the right program would have genuine understanding. "
        "Yet running a program seems not enough for understanding. "
        "If a physical copy of our world without consciousness is possible, consciousness is neither a functional role nor physical."),
    "euthyphro": (
        "Does morality depend on God's commands?",
        "If God's commands make acts right, morality seems arbitrary, yet morality is not arbitrary. "
        "The theory also needs God to exist and makes moral knowledge depend on knowing God's commands. "
        "Yet atheists seem to have moral knowledge."),
    "libet": (
        "Do conscious choices start our acts, or does earlier brain activity start them?",
        "Brain activity called the readiness potential starts before people report a conscious choice. "
        "If that activity, not the choice, starts our acts, conscious will seems idle. "
        "Source freedom seems to need conscious will to start or veto acts, yet unconscious activity comes before the veto too."),
    "lucas_penrose": (
        "Does Gödel's theorem show that the human mind is not a machine?",
        "We seem able to know that our own Gödel sentence is true. "
        "A consistent formal system cannot prove its own Gödel sentence, and functionalism seems to make our reasoning such a system. "
        "Such a system would also face absolutely undecidable truths, though some deny that any exist."),
    "veil": (
        "What principles of justice would rational people choose behind a veil of ignorance?",
        "If maximin is the rational rule behind the veil, the parties choose to raise the worst-off position, not total well-being. "
        "Act consequentialism with total well-being as the good says that justice maximizes that total. "
        "Maximin is rational only if probabilities are unknown, yet the parties can assign equal probabilities."),
    "hedonism": (
        "Is experience the only thing that is good or bad for us?",
        "On the hedonist view, only experiences are good or bad for us. "
        "Yet we seem to have reason not to plug into a machine that gives any experience we desire, so something else matters. "
        "The view also implies that death, which no one experiences, is not bad, though death seems bad."),
    "reference": (
        "Do proper names mean the same as descriptions?",
        "If a name meant a description, its bearer could not have lacked the described feature, yet bearers often might have. "
        "Names then seem to refer through causal chains, which suggests that a name means just its bearer. "
        "But then two names for the same planet would make identity statements equally uninformative, which they are not."),
    "modality": (
        "What are possible worlds?",
        "Talk of possible worlds seems indispensable, and abstract substitutes seem unable to do the work. "
        "So worlds would be concrete universes, a multiverse, whose individuals exist in one world only and have counterparts elsewhere. "
        "Yet statements about what someone could have done seem to be about that individual itself, not a counterpart."),
    "induction": (
        "Is inductive inference justified?",
        "Induction seems justified only if it has a non-circular justification, and none seems to exist. "
        "If induction falls, inference to the best explanation seems to fall with it."),
    "mctaggart": (
        "Is time real, and is there an objective present?",
        "Real time seems to need change, and change seems to need properties such as being past, present or future. "
        "Yet those properties seem contradictory, and without them all times are equally real. "
        "Relief that a pain is over seems rational and seems to need pastness to be real."),
    "molinism": (
        "Can God know what free creatures would do in any situation?",
        "Middle knowledge needs true counterfactuals of creaturely freedom, which can make some worlds infeasible for God. "
        "Yet true counterfactuals seem to need grounds, and nothing seems to ground free choices. "
        "If they are hard facts fixed before creation, they leave no one able to do otherwise."),
    "knowledge_analysis": (
        "Is knowledge justified true belief, or does it have any analysis at all?",
        "If justification can be fallible, some justified true beliefs are true only by luck. "
        "Lucky true belief is not knowledge, so such cases refute the justified true belief analysis and some repairs. "
        "Infallible justification avoids luck but leaves little knowledge of the external world."),
    "justification": (
        "Does justification depend on what the believer can reflect on, or on reliable processes?",
        "Justification may depend on what reflection can show, or on whether a reliable process produced the belief. "
        "A deceived victim with experiences like ours seems justified, and a reliable clairvoyant without reasons seems not. "
        "Yet young children seem to have justified beliefs without the ability to reflect."),
    "regress": (
        "How can chains of justifying reasons end?",
        "If some beliefs are justified, chains of reasons end in basic beliefs, go in a circle, or go on forever. "
        "Basic beliefs seem impossible if only beliefs can be reasons, and circles seem cut off from the world. "
        "Finite minds cannot hold an infinite chain, so knowledge of ordinary facts seems lost."),
    "contextualism": (
        "Does whether someone knows depend on the context or on what is at stake?",
        "With the same evidence, 'I know the bank will be open' seems true when little is at stake and false when much is. "
        "Both verdicts hold only if knowledge depends on stakes or 'knows' shifts with context. "
        "Yet stakes seem irrelevant to knowing, and speakers in different contexts seem to disagree."),
    "apriori": (
        "What can we know independently of experience, and where do our concepts come from?",
        "Mathematics seems known a priori, yet moderate empiricism allows a priori knowledge only of analytic truths. "
        "If experience could rationally revise any statement, no truth is immune to revision, though a priori and analytic truths seem to be. "
        "If learning a concept needs that concept already, basic concepts are innate, which conflicts with concept empiricism."),
    "credence": (
        "Which is more basic, all-or-nothing belief or degrees of belief?",
        "If belief is credence above a threshold, a large fair lottery makes it rational to believe of each ticket that it loses. "
        "Closing belief under conjunction then gives an inconsistent set of rational beliefs. "
        "Treating credence as belief about probability fails, since agents can have credences without such beliefs."),
    "disagreement": (
        "How ought we to respond when an equally informed peer disagrees?",
        "If peers with the same evidence can rationally disagree, luck alone can fix which rational view someone holds. "
        "Giving a peer's view equal weight seems right, yet peers disagree about that very rule, which then tells us to give it up."),
    "sleeping_beauty": (
        "On waking, how confident ought a sleeper to be that a fair coin landed heads, when tails brings an extra waking?",
        "Waking gives no new evidence, so her credence in heads seems to stay at one half. "
        "Yet equal credence in the two tails wakings, and one half for heads once told it is the first waking, give one third."),
    "double_effect": (
        "Is it worse to harm someone as a means than as a side effect?",
        "Turning a trolley onto one person to save five seems permissible, while pushing one off a footbridge seems wrong. "
        "The doctrine of double effect explains this, since pushing uses the one as a means. "
        "Yet a loop case also uses the one as a means and still seems permissible."),
    "virtue": (
        "Is a right act what a virtuous person would do?",
        "Virtue ethics says an act is right if a virtuous agent would characteristically do it, against deontology and act consequentialism. "
        "A true theory of right acts seems able to guide agents who are not yet virtuous, which virtue ethics cannot. "
        "Some acts, such as fighting one's own vices, seem right for the non-virtuous though a virtuous agent would never do them."),
    "particularism": (
        "Do moral facts follow from learnable moral principles?",
        "If a feature can be a reason in one case and not in another, no learnable principles fix the moral facts. "
        "Yet the moral supervenes on the natural, and we can learn moral concepts and apply them to new cases. "
        "Together these suggest a learnable pattern from natural to moral properties, which would be a principle."),
    "ought_can": (
        "Does having a duty imply being able to do it?",
        "An ought seems to need the power to guide choice, so ought seems to imply can. "
        "Yet someone who made himself unable to keep a promise still seems obliged to keep it. "
        "If oughts combine, ought implies can also rules out genuine moral dilemmas."),
    "normative": (
        "Which normative concept is most basic: reason, value, ought or fit?",
        "Each candidate seems explained by another: value by reasons, ought by reasons, and reasons by ought. "
        "Reasons of the wrong kind, such as a demon's threat, suggest that fit marks out the reasons that matter. "
        "Yet fit concerns attitudes, not acts, so it seems unable to ground what we ought to do."),
    "meaning_of_life": (
        "What, if anything, makes a life meaningful?",
        "If meaning needs no objective value, a man who loves endlessly rolling a stone uphill lives a meaningful life, which seems false. "
        "If meaning needs objective value, no life is meaningful, since nothing has such value. "
        "Meaning may also seem to need cosmic significance or God."),
    "wellbeing": (
        "What makes a life go well for the one who lives it?",
        "Well-being may be experience, desire satisfaction, or the goods on an objective list. "
        "A reason not to plug into the experience machine counts against the first view. "
        "An unknown recovery of a stranger counts against the second, and goods a person never cares about count against the third."),
    "capital": (
        "Is capital punishment ever permissible?",
        "If murderers deserve death, executing them seems permissible, and better deterrence would also support it. "
        "Yet every system will sometimes execute innocent people, beyond any later correction. "
        "A punishment with that risk seems impermissible."),
    "animals": (
        "Is it wrong to eat meat and other animal products?",
        "If the suffering of humans who cannot reason counts, the suffering of animals with like abilities counts too. "
        "Most meat causes much suffering that healthy people do not need, so eating it seems wrong. "
        "Yet one person's buying seems to change nothing, and egg and dairy farming raise the same worry."),
    "abortion": (
        "Is abortion in the first trimester morally permissible?",
        "If we are human animals, a fetus has a future like ours, and taking such a future seems seriously wrong. "
        "Denying the fetus a right to life because it cannot reason denies one to newborns too. "
        "Even with a right to life, that right may not include use of another person's body."),
    "enhancement": (
        "May parents use genetic engineering to improve their children?",
        "Genetic therapy seems permissible, and no principled line seems to separate it from enhancement. "
        "A duty to choose the child with the best life even seems to demand enhancement. "
        "Against this, enhancement seeks mastery over a child's traits and may stop the child seeing itself as author of its life."),
    "environment": (
        "Does non-human nature have value of its own?",
        "The last human alive seems to act wrongly in destroying all remaining plants and animals, though no human is worse off. "
        "That suggests intrinsic value in nature, against the view that only humans have it. "
        "Yet if ecosystems can outweigh individuals, sacrificing people for an ecosystem could be right, which seems false."),
    "communitarianism": (
        "Can principles of justice be justified without any view of the good life?",
        "The priority of the right over the good seems to need a self that comes before all its ends. "
        "Yet some attachments to family or community seem to partly make up who a person is. "
        "Treating talents as a common asset also seems to need such a constitutive community."),
    "selfownership": (
        "Do people own their own bodies, talents and labour?",
        "If people completely own themselves, taxing them to help the worse off is like forced labour. "
        "Yet justice seems to need such taxes. "
        "If no one deserves their talents, the distribution of talents is a common asset, which self-ownership denies."),
    "capitalism": (
        "Ought we to prefer capitalism or socialism?",
        "Without markets for the means of production, planners seem unable to use resources well on a large scale. "
        "Socialism seems desirable for its equality and community, and capitalism seems to exploit workers. "
        "Yet the exploitation charge rests on self-ownership, and self-owners may freely trade and hire one another."),
    "law": (
        "Does what the law is depend on its moral value?",
        "One central statement is that what the law is depends at bottom on social facts alone. "
        "Yet judges seem bound by moral principles in hard cases, and grossly unjust statutes seem not to be law. "
        "The authority of law seems to need laws identifiable without moral reasoning, and some valid laws are unjust."),
    "gender": (
        "What makes someone a woman or a man?",
        "If trans women are women, being a woman is not just being an adult human female. "
        "Defining a woman by gender identity seems circular, since it uses 'woman' to say what a woman is. "
        "Defining gender by a social position seems to need one position shared by all women, which seems lacking."),
    "gender_categories": (
        "Ought gender categories to be kept, revised or eliminated?",
        "If gender terms ought to help end injustice, the best definition of 'woman' seems to be subordination because of female bodily features. "
        "That definition leaves out some trans women and points toward a society without gender. "
        "Yet many people live by and value being women or men."),
    "race": (
        "Is race biological, social or unreal?",
        "The ordinary concept of race seems to need racial essences, and no such essences exist. "
        "Genetic clustering by continent of ancestry still seems to show biological races. "
        "Practices that sort people by ancestry also make real social groups that may count as races."),
    "race_categories": (
        "Ought racial categories to be kept, revised or eliminated?",
        "Racial categories seem to rest on a false belief in racial essences, so they seem unfit to keep unchanged. "
        "If that belief cannot be removed, we ought to stop using them. "
        "Yet fighting racial injustice seems to need categories for the groups that racial sorting makes."),
    "ideal": (
        "Must a theory of a perfectly just society come before judging which reforms are more just?",
        "One view says that judging reforms needs a picture of a perfectly just society. "
        "Yet we can compare two societies without such a picture. "
        "Ideal theory also hides oppression and assumes that everyone complies, which conflicts with ought implies can."),
    "properties": (
        "What explains why distinct things can be alike?",
        "If likeness needs explaining, properties exist as universals, tropes or classes. "
        "Universals face a regress of instantiation, and tropes and classes need primitive resemblance, which looks like a universal. "
        "Classes also need merely possible members to separate properties with the same actual instances."),
    "forms": (
        "Do universals exist, and are they outside space and time or in their instances?",
        "Universals without instances would exist nowhere, so they would be transcendent and non-natural. "
        "Universals that are only in their instances must be wholly in many places at once, which seems impossible. "
        "Transcendent universals that have the property they are also start an endless regress of further universals."),
    "sufficient_reason": (
        "Does every fact have an explanation?",
        "If every fact has an explanation that necessitates it, no fact is contingent, yet some facts are. "
        "With contingent facts, sufficient reason also implies a necessary being, though no being seems to exist necessarily. "
        "Outcomes of irreducible chance also seem to have no necessitating explanation."),
    "quantum": (
        "What happens in a quantum measurement?",
        "A complete wave function that always changes linearly leaves a measurement device with no single outcome. "
        "Hidden variables need a preferred frame that relativity denies, and treating the wave function as mere information breaks quantum predictions. "
        "If every outcome happens, the quantum probabilities seem no longer to be probabilities of what will happen."),
    "spacetime": (
        "Is spacetime a substance, or only relations among material things?",
        "The water in a spinning bucket seems to show rotation that relations among objects cannot fix, so spacetime is a substance. "
        "Then a world with everything shifted in spacetime is a distinct possibility. "
        "Such shifts would defy sufficient reason and make general relativity indeterministic."),
    "time_travel": (
        "If time travel into the past is possible, can a time traveller kill his own grandfather?",
        "A time traveller with a gun and the chance seems able to kill his grandfather. "
        "Yet the grandfather in fact had children, so the traveller cannot kill him. "
        "Both hold only if 'can' is relative to the facts held fixed, and presentism leaves no past to visit."),
    "coincidence": (
        "Are a statue and the lump of clay it is made of one object or two?",
        "The lump could survive squashing but the statue could not, so one object would both have and lack a property. "
        "Treating them as one then needs modal statements about counterparts, not about the thing itself. "
        "Yet two material objects seem unable to share the same clay in the same place."),
    "metaontology": (
        "Do questions about what exists have deep answers, easy answers or none?",
        "If one meaning of 'there exists' is privileged, existence questions have deep answers. "
        "Alternatively, many meanings are equally good, or answers follow trivially from ordinary truths and our language. "
        "If no observation could answer such questions, they may have no true answers at all."),
    "transcendental": (
        "Can we know things as they are in themselves?",
        "If space and time belong to things in themselves, arguments show that the world both had and lacked a start in time. "
        "A priori geometry also suggests that space is a form of our intuition. "
        "If we know objects only in space and time, things in themselves are unknowable, yet we seem to know they affect us."),
    "continuum": (
        "Does the continuum hypothesis have a determinate truth value?",
        "The standard axioms of set theory leave the continuum hypothesis open, and forcing builds universes where it holds and others where it fails. "
        "If these universes are equally real, the hypothesis has no determinate truth value. "
        "Yet an exact concept of set would fix one universe, in which the hypothesis is true or false."),
    "perception": (
        "What is perceptual experience, and what are we directly conscious of?",
        "A hallucination can seem just like a perception, which suggests that both are experiences of one kind. "
        "Then what appears in each seems to be a mind-dependent object, against the view that perceived objects partly make up perception. "
        "Experience also seems transparent, yet two experiences seem able to represent the same things and still feel different."),
    "intentionality": (
        "What fixes the content of mental states?",
        "Content may be fixed by causal and biological functions, inferential role, interpretation, consciousness, or nothing further. "
        "Each option meets a hard case, such as a chance physical duplicate with no history. "
        "Others make content indeterminate, deny content to unconscious states, or make it non-natural."),
    "attitudes": (
        "What is it to have a belief?",
        "Folk psychology may be a false theory, but asserting any theory expresses a belief, so beliefs seem to exist. "
        "A belief may be a stored representation, a pattern of dispositions, or a state with phenomenal character. "
        "Each faces a hard case: a chess program, a completely paralysed person, or beliefs held in dreamless sleep."),
    "propositions": (
        "Do propositions exist, and if so, what are they?",
        "Valid inferences about what people believe seem to need that-clauses to name propositions. "
        "Propositions may be sets of worlds, structured or simple abstract objects, or types of acts. "
        "Yet each kind fails a test, such as separating necessary truths, explaining learnability or being true or false."),
    "semantic_content": (
        "How much does context fix what a sentence says?",
        "Sentences with no obvious indexical, such as 'the leaves are green', seem true in one context and false in another. "
        "Yet arguments for context-sensitivity seem to spread to every expression, and speakers in different contexts still say the same thing. "
        "Minimal semantic content also implies that 'knows' does not shift with context."),
    "truth_theories": (
        "What is truth?",
        "Truth may be correspondence to fact, nothing beyond the T-schema, or what ideal inquiry would accept. "
        "Correspondence seems to need negative facts, and the T-schema alone cannot let truth conditions explain meaning. "
        "If every truth is knowable, every truth is known, yet some truths are never known."),
    "rules": (
        "What fact fixes what a speaker means by a word?",
        "Meaning seems determinate, so something must fix it: dispositions, an inner state, a community or a basic fact. "
        "Dispositions miss how a word ought to be applied, and any inner state needs interpreting in turn. "
        "A community leaves the isolated person meaning nothing, and a finite state seems unable to fix infinitely many uses."),
    "saying_showing": (
        "Can the logical form of language be stated, or only shown?",
        "If a sentence has sense only by sharing logical form with what it depicts, no sentence can depict that form. "
        "Then sentences about logical form, including the theory itself, have no sense. "
        "Yet the theory seems to convey insight, and what has no sense seems to convey none."),
    "extended_mind": (
        "Can a notebook be part of a person's mind?",
        "A man with memory loss uses a notebook that plays the role memory plays in others. "
        "Functionalism and reliable coupling then make the notebook entries part of his beliefs. "
        "Yet cognitive states seem to need non-derived content, and marks in a notebook have only conventional content."),
    "other_minds": (
        "Which beings are conscious, and by what test?",
        "If a functional duplicate of a brain is conscious, some digital computer running the right program is conscious. "
        "Biological and integrated-information views deny that any such computer is conscious. "
        "For fish, behaviour like ours in pain suggests consciousness, but they lack a cortex like ours."),
    "aesthetic_experience": (
        "What is aesthetic experience?",
        "Aesthetic experience may be pleasure in attending to an object, perceptual attention to its form, or a kind of its own. "
        "Painful tragedy counts against pleasure, and novels and proofs count against perception. "
        "Introspection finds no special state, which counts against a kind of its own."),
    "newcomb": (
        "When a reliable predictor has already filled two boxes, is it rational to take one box or both?",
        "The boxes are filled before the choice, so taking both does better whatever they hold. "
        "Yet with a reliable predictor, taking one box has more expected value and leaves those who choose it richer."),
    "selection": (
        "Does natural selection act on genes or on whole organisms?",
        "Only exact copies passed on over many generations seem able to be units of selection, and organisms are not such copies. "
        "Yet a gene's effect depends on the other genes with it, which makes gene fitness mere bookkeeping. "
        "Outlaw genes that spread while harming their carriers suggest that selection does act on genes."),
    "science_values": (
        "Ought non-epistemic values to affect which hypotheses scientists accept?",
        "Scientists accept hypotheses, and a wrong acceptance can do harm, so values seem to affect how much evidence is enough. "
        "Toxicology shows this for some hypotheses, against the ideal of value-free science. "
        "Pure research, where error does no harm, suggests that values need not affect every acceptance."),
    "panpsychism": (
        "Is consciousness present in the basic physical constituents of everything?",
        "If consciousness cannot arise from what wholly lacks it, the fundamental physical things we are made of have experience. "
        "Our experience would then arise by combining theirs. "
        "Yet the experiences of many subjects seem unable to combine into the experience of one further subject."),
    "idealism": (
        "Do physical objects exist independently of minds, and can we know them?",
        "If we are directly conscious only of ideas, mind-independent objects lie beyond our knowledge. "
        "Denying mind-independence avoids that skepticism but needs God to perceive the objects no creature perceives. "
        "Such a God is not natural, which conflicts with the view that only natural facts exist."),
    "wager": (
        "Can practical benefits make belief in God rational?",
        "If evidence leaves God's existence open, belief seems to promise infinite gain at finite cost. "
        "Yet many possible gods make the same promise, and evidentialism denies that practical reasons ever make a belief rational."),
    "skeptic_responses": (
        "What, if anything, justifies the belief that we are not brains in vats?",
        "That justification cannot rest on perceptual beliefs, since they already presuppose it. "
        "Experiences alone seem not to favour it, and no process alone seems to justify it. "
        "Practical reasons cannot make the belief rational either, so every route seems closed."),
    "logic": (
        "Is classical logic the correct logic?",
        "Classical logic keeps excluded middle and explosion. "
        "With the liar and transparent truth, excluded middle yields a true contradiction, and explosion then makes every statement true. "
        "Excluded middle also gives a sorites series a sharp cutoff, and revisable logic would not be known a priori."),
    "foundations": (
        "What is mathematics about, and what grounds it?",
        "If arithmetic follows from logic alone, logic would prove that infinitely many things exist, which it seems unable to do. "
        "Treating mathematics as a game denies its truth, and a constructive view gives up excluded middle. "
        "Identifying numbers with sets fails because no fact fixes which sets they are."),
    "metaphilosophy": (
        "Does philosophy use only the methods of the natural sciences?",
        "If philosophy uses only scientific methods, none of its knowledge is a priori. "
        "Yet intuitions about cases seem to be evidence, and such evidence seems a priori. "
        "Intuitions differ across cultures and with the order of cases, which suggests they are not evidence."),
    "survival": (
        "Does a person survive teleportation or uploading into a computer?",
        "If psychological continuity suffices for survival, a person survives teleportation and uploading that destroys the brain. "
        "Yet a replica made while the original lives is not the original, and that cannot depend on whether a rival exists. "
        "If we are human animals, both processes end us, however slowly they work."),
    "hard_problem": (
        "Can physical truths explain why anything is conscious?",
        "Physical truths say only how things are structured and change, so they never entail a priori that anything is conscious. "
        "A physical duplicate without consciousness is then conceivable, and so possible unless consciousness rests on intrinsic natures that physics leaves out. "
        "Physicalism then needs phenomenal concepts to explain the gap, yet no account of them seems to do that job physically."),
    "ontological": (
        "Can the existence of God be proved from the idea of a greatest possible being?",
        "If existing in reality makes a thing greater, a greatest thinkable being must exist in reality. "
        "Yet the same reasoning seems to prove a greatest thinkable island. "
        "The modal version needs a maximally great being to be possible, but its possible absence proves the opposite by the same logic."),
    "moral_argument": (
        "Do objective moral facts need God to make them hold?",
        "If some moral facts hold whatever anyone believes, either God makes them hold or they are brute necessary truths. "
        "If moral facts cannot be brute, God must exist. "
        "God is not a natural being, which conflicts with the view that only natural facts exist."),
    "necessity": (
        "Do causes necessitate their effects, and can we know it?",
        "Knowing causal necessity needs an idea of it, and every idea is copied from an impression. "
        "Yet in observing causes we see only one event followed by another, never a connection. "
        "So either causes do not necessitate their effects, or we cannot know that they do."),
    "interlevel": (
        "Which relation states how higher-level facts depend on lower-level ones?",
        "Supervenience is too weak, since it neither explains nor runs one way only. "
        "Identity fails for properties like pain that have different realizers, and realization covers only functional roles. "
        "A general grounding relation seems to add nothing that the particular relations do not already give."),
    "conscious_beings": (
        "Which beings beyond adult humans are conscious?",
        "If conscious states need thoughts about themselves, newborns and cats are not conscious, yet both seem to be. "
        "Insects, plants and current language programs each show some sign of consciousness, and each lacks a feature some theory needs."),
    "practical_reason": (
        "Where does the authority of practical reason come from?",
        "If every reason depends on desire, an agent with no moral desires has no reason to be moral. "
        "Grounding reasons in the nature of acting meets the reply that one may ask why act at all. "
        "Grounding them in practical wisdom gives no procedure the unwise can follow, though guidance seems to need one."),
}
