"""Plain-language explanations of each debate, shown when a visitor opens it.

EXPLANATIONS maps each cluster module name to (question, summary). Summaries are
written for B1 readers: 3-4 short steps, each of 15 words or fewer.
"""

EXPLANATIONS = {
    "freewill": (
        "Can we act freely and be responsible if earlier events and the laws fix every event?",
        "Responsibility seems to need the ability to do otherwise. "
        "It also seems to need us to be the true source of our acts. "
        "Determinism, with a fixed past and fixed laws, seems to remove both. "
        "Without agent causation, undetermined acts seem to be mere luck."),
    "mind": (
        "Are conscious mental states physical states?",
        "Zombie and knowledge arguments say that conscious states are not physical. "
        "Yet mental states cause behaviour. "
        "And every physical effect already has a sufficient physical cause. "
        "So distinct mental causes would make behaviour regularly overdetermined."),
    "metaethics": (
        "Are there moral facts, and do moral judgments state them?",
        "Moral judgments seem to be beliefs, and they seem to necessarily motivate. "
        "Yet no belief alone seems able to motivate. "
        "Moral knowledge seems to need mind-independent moral facts, which seem not natural. "
        "But naturalism says that only natural facts exist."),
    "theology": (
        "Can an all-powerful, all-knowing and wholly good God exist in a world with evil and honest unbelief?",
        "A perfect God would create a world that no feasible world beats. "
        "If all worlds are feasible and an evil-free world is better, no evil exists. "
        "Gratuitous evil and nonresistant nonbelief raise the same problem. "
        "A perfectly loving God would allow neither. "
        "For some evils we know of no good that would justify them; skeptical theists deny that "
        "such evil must be gratuitous."),
    "epistemology": (
        "Do we know ordinary facts about the external world?",
        "We seem to know that we have hands. "
        "Knowledge seems closed under known entailment. "
        "Yet we cannot know that we are not brains in vats. "
        "Epistemic reasons also seem real and non-natural, which conflicts with naturalism."),
    "time_fatalism": (
        "If truths about the future are already fixed, can anyone do otherwise?",
        "If statements about the future are already true, past facts seem to fix our acts. "
        "God's foreknowledge seems to do the same. "
        "With the past fixed, no one could do otherwise. "
        "Escape means denying bivalence, eternalism, God's foreknowledge, that God's knowledge is in time, "
        "or that these truths are hard facts."),
    "identity": (
        "What makes a person at one time the same person at a later time?",
        "Psychological continuity seems to suffice for personal identity over time. "
        "But in fission, if only one person exists before the split, that person would then be "
        "identical to two later people. "
        "No one can be identical to two distinct people. "
        "Rival views say that we are human animals, immaterial souls, or that we go where our brain goes."),
    "mathematics": (
        "Do abstract mathematical objects exist, and how could we know about them?",
        "Mathematical knowledge needs mathematical truth. "
        "That truth seems to need abstract objects, such as numbers. "
        "Yet we seem unable to know truths about abstract objects. "
        "Science seems to need mathematics, but abstract objects conflict with naturalism."),
    "punishment": (
        "What can justify punishing someone?",
        "Punishment needs a justification: retribution or good consequences. "
        "Retribution needs basic desert, and basic desert needs source freedom. "
        "Good consequences alone would sometimes justify punishing the innocent, which seems never justified, "
        "unless a separate principle of retribution limits punishment to the guilty. "
        "If only control counts, retribution punishes a failed attempt and a completed crime the same."),
    "ethics": (
        "May we harm one person to save many?",
        "Act consequentialism says: do whatever makes the outcome best. "
        "That allows pushing one person off a footbridge to save five "
        "(the footbridge case of the trolley problem). "
        "It also needs us to give away most of what we have. "
        "Agent-relative constraints forbid the push, but they do not fit act consequentialism."),
    "death": (
        "Is death bad for the one who dies?",
        "Death seems bad for the one who dies. "
        "But a harm seems to need a subject who exists when it happens. "
        "If we are not souls, death ends us and leaves no such subject. "
        "Two more problems: prenatal non-existence seems not bad, and immortal life may be boring."),
    "laws": (
        "Do laws of nature govern what happens, or only summarize it?",
        "If laws only summarize what happens, we could act so that they would differ. "
        "If laws govern, no available act leads to a world where they fail. "
        "The free will debate uses the second statement. "
        "So this choice affects whether determinism removes our freedom."),
    "moral_luck": (
        "Can luck outside our control change how much blame we deserve?",
        "The control principle says we are responsible only for what we control. "
        "Two careless drivers control the same things, but only one kills someone. "
        "Yet the one who kills seems more blameworthy. "
        "Luck in our character then removes all responsibility, if no one has source freedom."),
    "science": (
        "Do our best scientific theories tell us the approximate truth?",
        "Our best theories make successful predictions. "
        "Approximate truth seems to explain that success, if inference to the best explanation is reliable. "
        "Yet many successful past theories were not even approximately true. "
        "So current theories may not be approximately true either."),
    "language": (
        "If thought content depends on the environment, can we still know our own thoughts a priori?",
        "Externalism says that thought content depends on the environment. "
        "We also seem to know our own thoughts a priori. "
        "With a priori knowledge of externalism, we could then know a priori that water exists. "
        "That seems impossible, and it would also show we are not brains in vats."),
    "justice": (
        "What makes a distribution of income and goods just?",
        "No one deserves their talents. "
        "If deserving income needs deserving the talents behind it, no one deserves market income. "
        "Justice may need what people hold to fit a pattern of distribution. "
        "Principles chosen behind a veil of ignorance govern the basic structure of society, and they may need such a pattern. "
        "But free exchanges upset any pattern, so keeping one needs constant interference with what people hold and transfer."),
    "politics": (
        "Can any state have legitimate authority over its citizens?",
        "Authority means that citizens have a duty to obey the state. "
        "But we seem to have a duty to act on our own moral judgment. "
        "That duty seems to rule out a duty to obey. "
        "Authority also seems to need consent, yet most citizens never consented."),
    "action": (
        "Can we freely act against our own best judgment?",
        "Weakness of will seems to happen: acting against one's own best judgment. "
        "Yet suppose we always do what we most desire. "
        "If judging an act better means desiring it more, weakness of will cannot happen. "
        "Deviant causal chains suggest acting for a reason is more than being caused by it."),
    "composition": (
        "When do many objects make up one further object?",
        "Composite objects seem to exist. "
        "But odd sums, such as a nose plus a distant tower, seem not to exist. "
        "If composition is restricted, it must sometimes be vague. "
        "Yet existence, and so composition, seems unable to be vague."),
    "vagueness": (
        "Do vague words like 'heap' have sharp boundaries?",
        "If every statement is true or false, some single number of grains is the cutoff for 'heap'. "
        "Yet one grain never seems to make the difference between a heap and no heap. "
        "Without bivalence, 'some number is the cutoff' can be true while no single number is. "
        "Borderline cases with no truth value only move the problem. "
        "The line around those cases would then be sharp."),
    "aesthetics": (
        "Are some judgments of taste better than others?",
        "Some judgments of taste seem better than others. "
        "That seems to need mind-independent aesthetic facts. "
        "Yet if all aesthetic disagreement is faultless, no such facts exist. "
        "Such facts would also be non-natural, which conflicts with naturalism."),
    "finetuning": (
        "Does the fine-tuning of physical constants for life point to a designer?",
        "The constants of physics seem fine-tuned for life. "
        "Explaining this seems to need design or a physical multiverse of universes with different constants. "
        "Without a multiverse, design follows, and the designer seems to be God. "
        "A God who is not a natural being conflicts with naturalism."),
    "truth": (
        "What is the truth value of a liar sentence, which says of itself that it is false?",
        "A liar sentence says of itself that it is false. "
        "A meaningful liar, transparent truth and bivalence cannot all hold together. "
        "Dropping bivalence allows a truth-value gap. "
        "But if the language can call a gappy sentence not true, a stronger liar returns: "
        "'this sentence is not true'."),
    "causation": (
        "Do sufficient causes exclude one another, and is causation difference-making?",
        "The exclusion principle says that causes compete: a sufficient cause leaves no causal work for another. "
        "On the difference-making view, sufficient causes need not compete. "
        "But in preemption, a cause brings about the effect without making a difference, at least on the "
        "simple definition. "
        "So causation seems not to be simple counterfactual dependence, though it may be "
        "difference-making in a wider sense. "
        "Process theories say causation is the transfer of a conserved quantity, not difference-making, "
        "and they deny the exclusion principle."),
    "population": (
        "How do we compare outcomes that contain different people or different numbers of people?",
        "One view: an outcome is worse only if it is worse for someone. "
        "Then conceiving a worse-off child is not wrong, though it seems wrong. "
        "Every way of ranking outcomes implies the repugnant conclusion or breaks another reasonable condition. "
        "That conclusion says that many lives barely worth living beat fewer happy lives."),
    "persistence": (
        "How do objects persist through change?",
        "Objects change their intrinsic properties, as when a thing is bent and then straight. "
        "Such change seems to need temporal parts, or presentism. "
        "But if only temporal parts have each property, no single object has both. "
        "Then nothing truly changes."),
    "machine_minds": (
        "Can a machine running the right program have a mind?",
        "If functionalism is true, the right program would have genuine understanding. "
        "Yet running a program seems not enough for understanding. "
        "If a zombie world is possible, consciousness is neither a functional role nor physical."),
    "euthyphro": (
        "Does morality depend on God's commands?",
        "If God's commands make acts right, morality seems arbitrary, yet it seems not to be. "
        "The theory also needs God to exist. "
        "And moral knowledge would need knowledge of God's commands. "
        "Yet atheists seem to have moral knowledge."),
    "libet": (
        "Do conscious choices start our acts, or does earlier brain activity start them?",
        "Brain activity, the readiness-potential, starts before people report a conscious choice. "
        "If that activity, not the choice, starts our acts, conscious will seems idle. "
        "Source freedom seems to need conscious will to start acts or veto them. "
        "Yet unconscious brain activity comes before the veto too."),
    "lucas_penrose": (
        "Does Gödel's theorem show that the human mind is not a machine?",
        "We seem able to know that our own Gödel sentence is true. "
        "A consistent formal system cannot prove its own Gödel sentence. "
        "Functionalism seems to make our reasoning such a system. "
        "Such a system would also face absolutely undecidable truths, though some deny that any exist."),
    "veil": (
        "What principles of justice would rational people choose behind a veil of ignorance?",
        "If maximin is the rational rule behind the veil, the parties raise the worst-off position. "
        "Act consequentialism instead says justice maximizes total well-being. "
        "But maximin is rational only if probabilities are unknown. "
        "Yet the parties can assign equal probabilities."),
    "hedonism": (
        "Is experience the only thing that is good or bad for us?",
        "On the hedonist view, only experiences are good or bad for us. "
        "Yet we seem to have reason not to plug into an experience machine. "
        "So something besides experience seems to matter. "
        "The view also implies that death, which no one experiences, is not bad."),
    "reference": (
        "Do proper names mean the same as descriptions?",
        "If a name meant a description, the named thing must have the described feature. "
        "Yet named things often could have lacked such features. "
        "So names seem to refer through causal chains and mean just what they name. "
        "But then 'Hesperus is Phosphorus' would say no more than 'Hesperus is Hesperus'."),
    "modality": (
        "What are possible worlds?",
        "Talk of possible worlds seems indispensable. "
        "Ersatz worlds seem unable to do the work. "
        "So worlds would be concrete universes, each individual in one world, with counterparts elsewhere. "
        "Yet 'Humphrey could have won' seems to be about Humphrey, not a counterpart."),
    "induction": (
        "Is inductive inference justified?",
        "Inductive inference seems justified only if it has a non-circular justification. "
        "No such justification seems to exist. "
        "If induction falls, inference to the best explanation seems to fall with it."),
    "mctaggart": (
        "Is time real, and is there an objective present?",
        "Real time seems to need change. "
        "Change seems to need A-properties: being past, present or future. "
        "Yet those properties seem contradictory, and without them all times are equally real. "
        "Relief that a pain is over seems rational, and it seems to need real pastness."),
    "molinism": (
        "Can God know what free creatures would do in any situation?",
        "Middle knowledge needs true counterfactuals of creaturely freedom. "
        "These may leave some worlds not feasible for God. "
        "Transworld depravity is stated with them. "
        "Yet true counterfactuals seem to need grounds, and nothing seems to ground free choices. "
        "If they are hard facts fixed before creation, no one can do otherwise."),
    "knowledge_analysis": (
        "Is knowledge justified true belief, or does it have any analysis at all?",
        "If justified beliefs can be false, some justified true beliefs are true only by luck. "
        "Lucky true belief is not knowledge. "
        "So Gettier cases refute the justified true belief analysis and some repairs. "
        "Infallible justification avoids luck but leaves little knowledge of the external world."),
    "justification": (
        "Does justification depend on what the believer can reflect on, or on reliable processes?",
        "Justification may depend on what reflection can show, or on reliable processes. "
        "A deceived victim with experiences like ours seems justified. "
        "A reliable clairvoyant with no reasons seems not justified. "
        "Yet young children seem justified without the ability to reflect."),
    "regress": (
        "How can chains of justifying reasons end?",
        "If any belief is justified, its reasons end in basic beliefs, circle, or never end. "
        "Basic beliefs seem impossible if only beliefs can be reasons. "
        "Circles seem cut off from the world. "
        "Finite minds cannot hold an infinite chain, so ordinary knowledge seems lost."),
    "contextualism": (
        "Does whether someone knows depend on the context or on what is at stake?",
        "'I know the bank is open' seems true when little is at stake. "
        "With the same evidence, it seems false when much is at stake. "
        "Both hold only if knowledge depends on stakes, or 'knows' shifts with context. "
        "Yet stakes seem irrelevant to knowing, and speakers in different contexts seem to disagree."),
    "apriori": (
        "What can we know independently of experience, and where do our concepts come from?",
        "Mathematics seems known a priori. "
        "Yet moderate empiricism allows a priori knowledge only of analytic truths. "
        "If experience can revise any statement, even a priori and analytic truths are revisable. "
        "If learning a concept needs that concept already, basic concepts are innate, against concept empiricism."),
    "credence": (
        "Which is more basic, all-or-nothing belief or degrees of belief?",
        "Suppose belief is credence above a threshold. "
        "Then in a large fair lottery, it is rational to believe each ticket loses. "
        "Joining these beliefs with 'and' then conflicts with knowing that some ticket wins. "
        "Treating credence as belief about probability fails: agents can have credences without such beliefs."),
    "disagreement": (
        "How ought we to respond when an equally informed peer disagrees?",
        "Two epistemic peers have the same evidence but disagree. "
        "If both can be rational, luck alone may fix which rational view someone holds. "
        "Giving a peer's view equal weight (conciliationism) seems right. "
        "Yet peers disagree about conciliationism itself, so it tells us to give it up."),
    "sleeping_beauty": (
        "On waking, how confident ought a sleeper to be that a fair coin landed heads, when tails brings an extra waking?",
        "Waking gives her no new evidence. "
        "So her credence in heads seems to stay at one half. "
        "Yet the two tails wakings seem equally likely. "
        "With one half for heads once told it is Monday, conditionalization gives heads one third."),
    "double_effect": (
        "Is it worse to harm someone as a means than as a side effect?",
        "Turning a trolley onto one person to save five seems permissible. "
        "Pushing one person off a footbridge to save five seems wrong. "
        "One explanation, the means principle at the core of the doctrine of double effect, is that pushing uses the one as a means. "
        "Yet the loop case uses the one as a means and still seems permissible. "
        "And if killing is worse than letting die, a bystander may not turn the trolley either."),
    "virtue": (
        "Is the right act what a virtuous person would do?",
        "Virtue ethics says an act is right if a virtuous agent would typically do it. "
        "A true theory of right acts seems able to guide agents who are not virtuous. "
        "Virtue ethics seems unable to do this. "
        "Fighting one's own vices seems right, yet a virtuous agent would never do it."),
    "particularism": (
        "Do moral facts follow from learnable moral principles?",
        "A feature can be a reason in one case and not in another. "
        "If so, no learnable principles fix the moral facts. "
        "Yet the moral supervenes on the natural, and we learn moral concepts and apply them. "
        "Together these suggest a learnable pattern from natural to moral properties: a principle."),
    "ought_can": (
        "Does having a duty imply being able to do it?",
        "An ought seems to need the power to guide choice. "
        "So ought seems to imply can. "
        "Yet if someone makes himself unable to keep a promise, he still seems obliged. "
        "If oughts combine, ought implies can also rules out genuine moral dilemmas."),
    "normative": (
        "Which normative concept is most basic: reason, value, ought or fit?",
        "Each candidate seems explained by another: value and ought by reasons, reasons by ought. "
        "The wrong kind of reasons, like a demon's threat, suggest fit fixes which reasons count. "
        "Yet fit concerns attitudes, not acts. "
        "So fit seems unable to ground what we ought to do."),
    "meaning_of_life": (
        "What, if anything, makes a life meaningful?",
        "Suppose meaning needs no objective value. "
        "Then a man who loves rolling a stone uphill forever lives meaningfully, which seems false. "
        "If meaning needs objective value, no life is meaningful if, as some argue, nothing has such value. "
        "Meaning may also seem to need God or importance in the universe as a whole. "
        "One argument says meaning needs God because objective value needs God."),
    "wellbeing": (
        "What makes a life go well for the one who lives it?",
        "Well-being may be experience, desire satisfaction, or goods on an objective list. "
        "A reason not to plug into the experience machine counts against experience. "
        "A stranger's recovery that one never learns about counts against desire satisfaction. "
        "Goods a person never cares about count against the objective list."),
    "capital": (
        "Is capital punishment ever permissible?",
        "If murderers deserve death, executing them seems permissible. "
        "Better deterrence would also support it. "
        "Yet every system will sometimes execute innocent people, beyond any later correction. "
        "A punishment with that risk seems impermissible."),
    "animals": (
        "Is it wrong to eat meat and other animal products?",
        "Suppose the suffering of humans who cannot reason counts. "
        "Then the suffering of animals with similar abilities counts too. "
        "Most meat causes much needless suffering, so eating it seems wrong. "
        "Yet one purchase seems to change nothing, and eggs and dairy raise the same worry."),
    "abortion": (
        "Is abortion in the first trimester morally permissible?",
        "If we are human animals, a fetus has a future like ours. "
        "Taking such a future seems seriously wrong. "
        "On the personhood view, only beings who are self-conscious and can reason have a right to life, and an early fetus is neither. "
        "Denying the fetus a right to life because it cannot reason denies newborns one too. "
        "Yet even a right to life may not include using another person's body."),
    "enhancement": (
        "May parents use genetic engineering to improve their children?",
        "Genetic therapy seems permissible, and no principled line separates it from enhancement. "
        "A duty to choose the child with the best life even seems to demand enhancement. "
        "Yet enhancement seeks mastery over a child's traits. "
        "And a child can question or undo how it was raised, but not genes its parents chose."),
    "environment": (
        "Does non-human nature have value of its own?",
        "The last human alive seems to act wrongly in destroying all remaining plants and animals. "
        "No human is worse off, so nature, not only humans, seems to have intrinsic value. "
        "Yet if ecosystems can outweigh individuals, sacrificing people for an ecosystem could be right. "
        "That seems false."),
    "communitarianism": (
        "Can principles of justice be justified without any view of the good life?",
        "The priority of the right over the good seems to need a certain self. "
        "That self would come before all its goals. "
        "Yet some attachments, to family or community, seem to partly make up who we are. "
        "Treating talents as a common asset also seems to need such a community."),
    "selfownership": (
        "Do people own their own bodies, talents and labour?",
        "If self-ownership is complete, justice seems not to need taxes that help the worse off: taxing earnings seems like forced labour. "
        "Yet justice seems to need such taxes. "
        "If no one deserves their talents, the distribution of talents is a common asset. "
        "Self-ownership denies this."),
    "capitalism": (
        "Ought we to prefer capitalism or socialism?",
        "Without markets for the means of production, planners seem unable to use resources well. "
        "Socialism seems desirable for its equality and community. "
        "And capitalism seems to exploit workers. "
        "Yet the exploitation objection rests on self-ownership, and self-owners may freely trade and hire."),
    "law": (
        "Does what the law is depend on its moral value?",
        "Legal positivism says that what the law is depends only on social facts. "
        "Yet judges seem bound by moral principles in hard cases. "
        "Very unjust rules seem not to be law, yet some valid laws are unjust. "
        "And the authority of law seems to need laws known without moral reasoning."),
    "gender": (
        "What makes someone a woman or a man?",
        "If trans women are women, a woman is not just an adult human female. "
        "Defining a woman by gender identity seems circular. "
        "It uses 'woman' to say what a woman is. "
        "A social definition needs one position that all women share, and none seems to exist."),
    "gender_categories": (
        "Ought gender categories to be kept, revised or eliminated?",
        "Suppose gender terms ought to help end injustice. "
        "Then the best definition of 'woman' is social subordination because of female bodily features. "
        "That definition leaves out some trans women and points toward a society without gender. "
        "Yet many people live by and value being women or men."),
    "race": (
        "Is race biological, social or unreal?",
        "The ordinary concept of race seems to need racial essences. "
        "No such essences exist. "
        "Yet genetic clustering by continent of ancestry still seems to show biological races. "
        "And sorting people by ancestry makes real social groups that may count as races."),
    "race_categories": (
        "Ought racial categories to be kept, revised or eliminated?",
        "Racial categories seem to rest on a false belief in racial essences. "
        "So they seem unfit to keep unchanged. "
        "If that belief cannot be removed, we ought to stop using them. "
        "Yet fighting racial injustice seems to need categories for the groups that racial sorting makes."),
    "ideal": (
        "Must a theory of a perfectly just society come before judging which reforms are more just?",
        "One view says that judging reforms needs a picture of a perfectly just society. "
        "Yet we can compare two societies without such a picture. "
        "Ideal theory also hides oppression. "
        "And it assumes that everyone complies, which conflicts with ought implies can."),
    "properties": (
        "What explains why distinct things can be alike?",
        "If likeness needs explaining, properties exist as universals, tropes or classes. "
        "Universals face a regress of instantiation. "
        "Tropes and classes need primitive resemblance, which looks like a universal. "
        "Classes also need merely possible members to separate properties with the same actual instances."),
    "forms": (
        "Do universals exist, and are they outside space and time or in their instances?",
        "Universals without instances would exist nowhere, so they would be outside space and time. "
        "Universals only in their instances must be wholly in many places at once. "
        "That seems impossible. "
        "Transcendent universals that have the property they are start an endless regress."),
    "sufficient_reason": (
        "Does every fact have an explanation?",
        "If every fact has an explanation that necessitates it, no fact is contingent. "
        "Yet some facts are contingent. "
        "With contingent facts, the principle also implies a necessary concrete being, though none seems to exist. "
        "And some outcomes seem to happen by pure chance, with no necessitating explanation."),
    "quantum": (
        "What happens in a quantum measurement?",
        "If the wave function is complete and follows linear dynamics, measurements have no single outcome. "
        "Hidden variables need a preferred frame that relativity denies. "
        "Treating the wave function as mere information breaks quantum predictions. "
        "If every outcome happens, the probabilities no longer seem to be about what will happen."),
    "spacetime": (
        "Is spacetime a substance, or only relations among material things?",
        "Water in a spinning bucket seems to show rotation that relations among objects cannot fix. "
        "So spacetime seems to be a substance. "
        "Then a world with its material things smoothly rearranged over spacetime points is a distinct possibility. "
        "Such rearrangements would break the principle of sufficient reason. "
        "One confined to a region of the future would make general relativity indeterministic."),
    "time_travel": (
        "If time travel into the past is possible, can a time traveller kill his own grandfather?",
        "A time traveller with a gun and the chance seems able to kill his grandfather. "
        "Yet the grandfather in fact had children, so the traveller cannot kill him. "
        "Both hold only if 'can' is relative to the facts held fixed."),
    "coincidence": (
        "Are a statue and the lump of clay it is made of one object or two?",
        "The lump could survive squashing, but the statue could not. "
        "So if they are one object, it both has and lacks a property. "
        "Treating them as one needs modal statements about counterparts, not about the thing itself. "
        "Yet two material objects seem unable to share the same clay in the same place."),
    "metaontology": (
        "Do questions about what exists have deep answers, easy answers or none?",
        "If one meaning of 'there exists' is privileged, existence questions have deep answers. "
        "Or many meanings are equally good. "
        "Or answers follow easily from ordinary truths and our language. "
        "If no observation could answer such questions, they may have no true answers."),
    "transcendental": (
        "Can we know things as they are in themselves?",
        "Placing things in themselves in space and time leads to contradictions about the world's start. "
        "A priori geometry also suggests that space is a form of our intuition. "
        "If we know objects only in space and time, things in themselves are unknowable. "
        "Yet we seem to know that they affect us."),
    "continuum": (
        "Does the continuum hypothesis have a determinate truth value?",
        "The standard axioms of set theory leave the continuum hypothesis open. "
        "A method called forcing builds universes where it holds and others where it fails. "
        "If these universes are equally real, the hypothesis has no determinate truth value. "
        "Yet an exact concept of set would fix one universe and one answer."),
    "perception": (
        "What is perceptual experience, and what are we directly conscious of?",
        "A hallucination can seem like a perception, so both may be one kind of experience. "
        "Then what appears in each seems mind-dependent, against naive realism. "
        "Experience also seems transparent, yet two experiences may represent the same things and feel different."),
    "intentionality": (
        "What fixes the content of mental states?",
        "Content may be fixed by biological functions, inferential role, interpretation, consciousness, or nothing further. "
        "Each option meets a hard case. "
        "A chance physical duplicate with no history troubles the biological option. "
        "Others make content indeterminate, deny it to unconscious states, or make it non-natural."),
    "attitudes": (
        "What is it to have a belief?",
        "Folk psychology may be a false theory. "
        "But asserting any theory expresses a belief, so beliefs seem to exist. "
        "A belief may be a stored representation, a pattern of dispositions, or a phenomenal state. "
        "Each faces a hard case: a chess program, a paralysed person, or dreamless sleep."),
    "propositions": (
        "Do propositions exist, and if so, what are they?",
        "Valid inferences about beliefs seem to need that-clauses to name propositions. "
        "Propositions may be sets of worlds, structured or simple abstract objects, or types of acts. "
        "Yet each kind fails a test. "
        "Tests include separating necessary truths, explaining how we learn language, and being true or false."),
    "semantic_content": (
        "How much does context fix what a sentence says?",
        "'The leaves are green' has no clear indexical. "
        "Yet it seems true in one context and false in another. "
        "But arguments for context-sensitivity seem to spread to every expression. "
        "And speakers in different contexts still seem to say the same thing."),
    "truth_theories": (
        "What is truth?",
        "Truth may be correspondence, nothing beyond the T-schema, or what ideal inquiry accepts. "
        "Correspondence seems to need negative facts. "
        "The T-schema alone cannot let truth conditions explain meaning. "
        "If every truth is knowable, every truth is known, yet some truths are never known."),
    "rules": (
        "What fact fixes what a speaker means by a word?",
        "Meaning seems determinate, so something must fix it. "
        "Dispositions miss how a word ought to be used, and inner states need interpreting too. "
        "A community leaves the isolated person meaning nothing. "
        "And a finite basic state seems unable to fix infinitely many uses."),
    "saying_showing": (
        "Can the logical form of language be stated, or only shown?",
        "Suppose a sentence has sense only by sharing logical form with what it pictures. "
        "Then no sentence can picture that form itself. "
        "So sentences about logical form, including the theory itself, have no sense. "
        "Yet the theory seems to give insight, and nonsense seems to give none."),
    "extended_mind": (
        "Can a notebook be part of a person's mind?",
        "Otto, who has memory loss, uses a notebook as others use memory. "
        "Functionalism and reliable coupling then make the notebook entries part of his beliefs. "
        "Yet cognitive states seem to need non-derived content. "
        "Marks in a notebook have only derived content, fixed by convention."),
    "other_minds": (
        "Which beings are conscious, and by what test?",
        "Suppose a functional duplicate of a brain is conscious. "
        "Then a digital computer running the right program is conscious. "
        "Biological views and integrated information theory deny this. "
        "Fish behave as we do in pain, which suggests consciousness, but lack our cortex."),
    "aesthetic_experience": (
        "What is aesthetic experience?",
        "Aesthetic experience may be pleasure in attending to an object. "
        "Or it may be perceptual attention to form, or a kind of its own. "
        "Painful tragedy counts against pleasure, and novels and proofs count against perception. "
        "Introspection finds no special state, which counts against a kind of its own."),
    "newcomb": (
        "When a reliable predictor has already filled two boxes, is it rational to take one box or both?",
        "The boxes are filled before the choice. "
        "So taking both does better, whatever they hold. "
        "Yet the predictor is reliable, so taking one box has more expected value. "
        "Those who take one box also end up richer."),
    "selection": (
        "Does natural selection act on genes or on whole organisms?",
        "Units of selection seem to need exact copies that last for many generations. "
        "Organisms are not such copies. "
        "Yet a gene's effect depends on other genes, so gene fitness seems mere bookkeeping. "
        "Still, outlaw genes spread while harming their carriers, which suggests selection acts on genes."),
    "science_values": (
        "Ought non-epistemic values to affect which hypotheses scientists accept?",
        "Scientists accept hypotheses, and a wrong acceptance can do harm. "
        "So values seem to affect how much evidence is enough. "
        "Toxicology shows this for some hypotheses, against the ideal of value-free science. "
        "In pure research, error does no harm, so values need not affect every acceptance."),
    "panpsychism": (
        "Is consciousness present in the basic physical parts of everything?",
        "If consciousness cannot arise from what wholly lacks it, basic physical things have experience. "
        "Our experience would then arise by combining theirs. "
        "Yet the experiences of many subjects seem unable to combine into one subject's experience. "
        "This is the combination problem."),
    "idealism": (
        "Do physical objects exist independently of minds, and can we know them?",
        "If we are directly conscious only of ideas, mind-independent objects lie beyond our knowledge. "
        "Denying mind-independence avoids that skepticism. "
        "But then some mind beyond all creatures must perceive the objects no creature perceives. "
        "Theistic idealism identifies that mind with God. "
        "Such a mind is not natural, which conflicts with naturalism."),
    "wager": (
        "Can practical benefits make belief in God rational?",
        "If evidence leaves God's existence open, belief seems to promise infinite gain at finite cost. "
        "Yet many possible gods make the same promise. "
        "And evidentialism denies that practical reasons ever make a belief rational."),
    "skeptic_responses": (
        "What, if anything, justifies the belief that we are not brains in vats?",
        "That justification cannot rest on perceptual beliefs, since they already assume it. "
        "Experiences alone seem not to support it. "
        "And no process alone seems to justify it. "
        "Practical reasons cannot make it rational either, so every route seems closed."),
    "logic": (
        "Is classical logic the correct logic?",
        "Classical logic keeps excluded middle and explosion. "
        "With the liar and transparent truth, excluded middle gives a true contradiction. "
        "Explosion then makes every statement true. "
        "With heaps, excluded middle also gives a number n where n + 1 grains make a heap and n grains do not."),
    "foundations": (
        "What is mathematics about, and what grounds it?",
        "If arithmetic follows from logic alone, logic would prove that infinitely many things exist. "
        "Logic seems unable to do that. "
        "Treating mathematics as a game denies its truth, and intuitionism gives up excluded middle. "
        "Identifying numbers with sets fails, since no fact fixes which sets they are."),
    "metaphilosophy": (
        "Does philosophy use only the methods of the natural sciences?",
        "If philosophy uses only scientific methods, none of its knowledge is a priori. "
        "Yet intuitions about cases seem to be a priori evidence. "
        "But intuitions differ across cultures and with the order of cases. "
        "That suggests they are not evidence."),
    "survival": (
        "Does a person survive teleportation or uploading into a computer?",
        "If psychological continuity suffices, a person survives teletransportation and uploading that destroy the brain. "
        "Yet a replica made while the original lives is not the original. "
        "And that cannot depend on whether a rival exists. "
        "If we are human animals, both processes end us, however slowly they work."),
    "hard_problem": (
        "Can physical truths explain why anything is conscious?",
        "Physical truths say only how things are structured and how they change. "
        "So they never entail a priori that anything is conscious. "
        "A zombie is then conceivable and possible, unless consciousness rests on hidden intrinsic natures. "
        "Physicalism then needs phenomenal concepts to explain the gap, yet none seems to do so."),
    "ontological": (
        "Can the existence of God be proved from the idea of a greatest possible being?",
        "If existing in reality makes a thing greater, a greatest thinkable being must exist. "
        "Yet the same reasoning seems to prove a greatest thinkable island. "
        "The modal version needs a maximally great being to be possible. "
        "But its possible absence proves the opposite by the same logic."),
    "moral_argument": (
        "Do objective moral facts need God to make them hold?",
        "Suppose some moral facts hold whatever anyone believes. "
        "Then either God makes them hold, or they are brute necessary truths. "
        "If moral facts cannot be brute, God must exist. "
        "But God is not a natural being, which conflicts with naturalism."),
    "necessity": (
        "Do causes necessitate their effects, and can we know it?",
        "Knowing causal necessity needs an idea of it. "
        "Every idea is copied from an impression. "
        "Yet when we observe causes, we see only one event followed by another. "
        "So either causes do not necessitate their effects, or we cannot know that they do."),
    "interlevel": (
        "Which relation states how higher-level facts depend on lower-level ones?",
        "Supervenience is too weak: it neither explains nor runs in one direction only. "
        "Identity fails because of multiple realization: pain has different physical bases. "
        "Realization covers only functional roles. "
        "A general grounding relation seems to add nothing beyond these particular relations."),
    "conscious_beings": (
        "Which beings beyond adult humans are conscious?",
        "If conscious states need thoughts about them, newborns and cats are not conscious. "
        "Yet both seem to be conscious. "
        "Insects, plants and current language programs each show some sign of consciousness. "
        "Yet each lacks a feature that some theory needs."),
    "practical_reason": (
        "Where does the authority of practical reason come from?",
        "If every reason depends on desire, an amoralist has no reason to be moral. "
        "Grounding reasons in the nature of acting meets a reply: why act at all? "
        "Grounding them in practical wisdom gives no procedure that the unwise can follow. "
        "Yet guidance seems to need such a procedure."),
    "free_speech": (
        "May the law ban hate speech, and may platforms remove posts?",
        "The harm principle lets the government limit liberty only to prevent harm to others. "
        "Some say hate speech harms those it targets; others say it only offends. "
        "Some trust open debate to defeat hateful views, or fear that a ban would be used against unpopular views. "
        "Platforms are private companies, yet a few may now be the main place of public debate."),
    "assisted_dying": (
        "Should the law allow assisted dying for the terminally ill?",
        "If the harm principle holds, the law may not stop a dying adult who asks to die. "
        "Some say that no care can relieve some suffering; others say palliative care can. "
        "Some fear that, even with safeguards, such a law would put vulnerable people under pressure to die. "
        "Some hold that ending an innocent life on purpose is always wrong, while others note that stopping treatment also lets patients die."),
    "drug_laws": (
        "May the law punish adults for using drugs such as cocaine or heroin?",
        "If the harm principle holds, the law may not punish what harms mainly the user. "
        "Some reply that drug use also harms others, such as users' children. "
        "Addiction may take away the free choice that liberty protects. "
        "Some say punishing users does more harm than the drugs, and that alcohol harms as much as many banned drugs."),
    "immigration": (
        "May a country refuse to let in peaceful foreigners?",
        "Some say free movement inside a country is a human right whose reasons cross borders. "
        "Some say no one deserves the luck of birth in a rich country. "
        "Others say a people has a right to choose who joins it and to keep its culture. "
        "And some say a country owes more to its poorest citizens than to foreigners."),
    "war": (
        "Is war ever justified, and if so, when?",
        "A person may kill an attacker to save an innocent life. "
        "By the same reasoning, a nation may defend its people. "
        "Yet every war kills civilians, and some peaceful means always seems to remain. "
        "If war is permissible, are rescue wars and the bombing of cities permissible too?"),
    "giving": (
        "Do well-off people have a duty to give to the distant poor, and how much?",
        "Most think one must save a child drowning in front of one. "
        "A donation can save a distant child at a similar cost. "
        "If distance makes no difference, giving is a duty, not charity. "
        "But then the same reasoning seems to demand giving almost everything."),
    "guns": (
        "Do people have a right to own a gun, and may the state limit it?",
        "A person may kill an attacker to save an innocent life. "
        "That right seems to include the means, such as a gun. "
        "Yet more guns seem to bring more deaths. "
        "And protecting people with deadly force may be the state's job alone."),
    "affirmative": (
        "Is it fair to give some weight to race in admissions or hiring?",
        "Fair rules seem colour-blind, and places seem owed to the best-qualified. "
        "Yet past racial injustice still shapes people's chances. "
        "Weighing race may repair that harm, widen opportunity or bring diversity. "
        "Critics reply that rules must treat individuals alike, "
        "and that weighing race may not help those it favours."),
    "minimum_wage": (
        "Ought the minimum wage to be a living wage?",
        "Some say that anyone who works all week ought to have enough to live on, "
        "and that a living-wage minimum would lift many families out of poverty. "
        "Others say it would cost many low-paid workers their jobs or hours, "
        "or that people may sell their labour at any price they accept. "
        "The facts and the values are separate questions here."),
    "wealth_tax": (
        "Ought the government to tax great wealth every year, not only income?",
        "Some say great fortunes buy political power and keep growing, so they ought to be taxed. "
        "Others say a wealth tax raises little because the rich move or hide their wealth, "
        "that it taxes money already taxed, or that what people gain is theirs. "
        "Each side rests on disputed facts as well as on values."),
    "basic_income": (
        "Ought everyone to get money from the government, with no conditions?",
        "Some say everyone ought to be able to live without taking whatever work is offered, "
        "and that machines will soon leave many people unable to earn a living. "
        "Others say many would stop working, that those able to work owe something in return, "
        "or that no country could afford it."),
    "trade": (
        "Ought a country to shield its own industries and jobs from foreign competition?",
        "Some say free trade makes every country that takes part richer, "
        "and that people may buy from whoever they choose. "
        "Others say imports cost many workers their jobs for good, that citizens come first, "
        "or that young industries need shelter to grow."),
    "healthcare": (
        "Is healthcare a right that the government must pay for?",
        "Disease can ruin anyone, rich or poor, through no fault of their own. "
        "Some say everyone has a right to at least a decent minimum of healthcare. "
        "Others say taxing people for others' healthcare takes what they earn. "
        "Each side also cites disputed facts about cost and waiting times."),
    "climate": (
        "Who should pay for climate change, and how much should people now give up for later generations?",
        "Quick cuts in emissions may cost people alive now a lot. "
        "Slow cuts may harm people later far more, if later harms count as much as harms now. "
        "But people later may be much richer than we are. "
        "And who should pay: those who emitted most, or those most able to pay?"),
    "surveillance": (
        "How much may the government watch its citizens to keep them safe?",
        "Collecting everyone's call and message records might help catch terrorists. "
        "Many hold that people have a right to privacy. "
        "Some say the innocent have nothing to hide. "
        "Others fear the records will one day be used against critics."),
    "policing": (
        "Should prisons punish or rehabilitate, and should money move from the police to social services?",
        "Some hold that offenders deserve punishment, whatever it achieves. "
        "Others judge prisons by the crime they prevent. "
        "Whether harsh prisons or rehabilitation prevent more crime is disputed. "
        "So is whether police or social services do more against violent crime."),
    "inheritance": (
        "Ought large inheritances to be taxed at a high rate?",
        "Some say justice needs fair chances for all, "
        "and that large inheritances widen the differences in wealth between families. "
        "Others say people may give what they own to whoever they choose, "
        "that a high tax would make the rich save less, "
        "or that it taxes money already taxed. "
        "Each side rests on disputed facts as well as on values."),
    "billionaires": (
        "Does anyone deserve a billion dollars?",
        "Some say people deserve what they earn in markets, "
        "and that most great fortunes were made by building firms that sell what people choose to buy. "
        "Others say great fortunes come mostly from luck, which no one deserves, "
        "or that people deserve reward only for their effort and the risks they take. "
        "Some deny that income is a matter of desert at all."),
    "rent_control": (
        "Ought the law to limit how much landlords may raise rents?",
        "Some say everyone has a right to a secure home, "
        "and that rent control keeps many tenants in their homes. "
        "Others say it leads landlords to offer less housing for rent, "
        "that owners may let their homes on any terms tenants accept, "
        "or that rents are high because too few homes are built. "
        "The facts and the values are separate questions here."),
    "automation": (
        "If machines and artificial intelligence take over work, ought the government to slow them, and what are displaced workers owed?",
        "Some say everyone ought to have a chance to earn a living by work, "
        "that machines will soon take much of it, "
        "and that workers who lose their jobs to machines lose much and get little help. "
        "Others say such machines make a country richer as a whole, "
        "and that no one has a right to keep a job that a machine can do at a lower cost. "
        "Whether a basic income is the answer is its own debate."),
    "gouging": (
        "May sellers raise their prices sharply in an emergency, and ought the law to stop them?",
        "After a hurricane, water, fuel and building materials can cost many times their ordinary price. "
        "Some say this takes unfair advantage of people in need and leaves the poor without. "
        "Others say high prices bring more goods in and keep people from buying more than they need. "
        "Whether a ban makes shortages worse is disputed."),
    "epistocracy": (
        "Should experts, or those who know most, have the final say on some political questions instead of voters?",
        "Many voters know little about politics and policy. "
        "Some say that people have a right to competent government, and that better choices matter most. "
        "Others say treating citizens as equals needs an equal say for each. "
        "Whether the best informed would choose better policies, and whom a test of knowledge would favour, is disputed."),
    "compulsory_voting": (
        "May the government fine citizens who do not vote?",
        "In some democracies, voting is compulsory and nearly everyone votes. "
        "Some say voting is a duty, and that when everyone votes, policies serve the poor as well as the rich. "
        "Others say the government may limit liberty only to prevent harm, and that not voting harms no one. "
        "Whether compulsory voting changes policies, and how much the new voters know, is disputed."),
    "nationalism": (
        "Do we owe more to our fellow citizens than to foreigners, and ought each country to keep the final say over its own laws?",
        "Some say that a people has a right to govern itself, "
        "and that a shared nation makes people willing to help and trust one another. "
        "Others say every person has equal moral worth, whatever their country, "
        "and that dangers such as climate change and pandemics need laws above countries. "
        "Both sides cite disputed facts."),
    "disobedience": (
        "May citizens break a law they judge unjust, and if so, on what terms?",
        "In a democracy, citizens can vote, speak and go to court, yet some injustices last for decades. "
        "Some say a seriously unjust law gives no duty to obey it, and that breaking laws in protest has ended injustices sooner. "
        "Others say citizens owe obedience to every law of a democracy, and that lawbreaking spreads disrespect for the law. "
        "A further question is whether lawbreakers must act openly and accept the punishment. "
        "Whether lawbreaking in protest helps or harms is disputed."),
    "political_violence": (
        "Is violence ever justified in protest, and is damaging what others own a kind of violence?",
        "Riots, attacks and the breaking of windows and machines have been part of many protests. "
        "Some compare force against a grave injustice to self-defence. "
        "Others say that in a democracy force gives some citizens more say than others. "
        "Some hold that damaging what others own is not violence, and others that it is. "
        "Whether such protests win changes or turn the public against their cause is disputed."),
    "term_limits": (
        "Should the law limit how long, or how old, a country's leader may be?",
        "Many countries limit their president to two terms, and some debate an upper age for leaders. "
        "Some say leaders with no limit use their power to stay in office, and that old age makes most people less able to lead. "
        "Others say only the voters ought to judge who is fit to lead, and that limits force out experienced leaders. "
        "How far each of these facts holds is disputed."),
    "reparations": (
        "Do countries that carried out slavery or colonial rule owe reparations today?",
        "Slavery ended long ago, and those who did it and suffered it have died. "
        "Some who suffered late colonial rule are still alive. "
        "Some say a country owes repair for its old wrongs as it owes its old debts, "
        "and that their harm and the wealth they brought still last. "
        "Others say no one owes repair for a wrong done before they were born, "
        "and that help for all in need would do as much. "
        "How much harm and wealth still come from these wrongs is disputed."),
    "school_choice": (
        "Ought parents to get public money to spend at any school, and may the law allow private and selective schools?",
        "Some say parents have a right to choose how their children are taught, "
        "and that vouchers let poorer families choose too. "
        "Others say justice needs fair chances for every child, "
        "and that vouchers and elite schools give some children a head start at the cost of others. "
        "Whether voucher pupils learn more, and whether elite schools give better chances, is disputed."),
    "public_theology": (
        "May laws rest on theological reasons, and may a government favour a faith, with an established church or funded faith schools?",
        "Some say that laws which bind everyone need reasons that every reasonable citizen can accept, "
        "and that the government ought to favour no faith. "
        "Others say that asking believers to leave their faith out of public life wrongs them, "
        "and that a nation may honour its faith or fund the schools that parents choose. "
        "Many hold one of these views on laws and the other on schools."),
    "social_media": (
        "Ought the government to keep children under sixteen off social media?",
        "Teenage anxiety and depression rose sharply after about 2012, as smartphones spread. "
        "Some say social media is a main cause, and that only a rule for everyone lets parents say no. "
        "Others say the evidence is weak, that parents can choose for their own children, "
        "and that a ban would make every user prove their age and cut teenagers off from life online. "
        "Whether social media causes the harm is disputed."),
    "family_policy": (
        "Ought the government to favour marriage in tax and benefits, and pay parents for every child?",
        "Some say marriage helps parents stay together, which helps children, so the law may support it. "
        "Others say the government ought not to favour one way of living, "
        "and that tax breaks change few choices. "
        "Some say the cost of raising children ought to be shared by all; others that it is the parents' "
        "to carry, or that help should ask something in return. "
        "Whether marriage itself keeps parents together is disputed."),
    "cancel_culture": (
        "Is it right to try to get people fired or dropped for lawful views they have expressed?",
        "Some say that asking an employer to drop someone for hateful views holds them to account, "
        "and that refusing to deal with people for their views is itself free speech. "
        "Others say that the fear of losing one's job silences open debate, "
        "and that no one's living ought to depend on their lawful political views. "
        "How many people are kept silent by such fear is disputed."),
}
