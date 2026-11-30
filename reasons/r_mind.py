"""Reasons for and against the mind, mathematics, science and related claims."""

REASONS = {
    # Physicalism (mind)
    "QUALIA": {
        "for": "Introspection shows that there is something it is like to see red or feel pain. This fact seems more certain than any theory.",
        "against": "Illusionism says that introspection wrongly shows brain states as having phenomenal qualities. So consciousness can seem to exist when phenomenal consciousness does not.",
        "read": "Nagel 1974, What Is It Like to Be a Bat?; Frankish 2016, Illusionism as a Theory of Consciousness",
    },
    "GAP": {
        "for": "A physical copy of a person with no experience seems conceivable. Also, a scientist who knows every physical fact seems to learn something new on first seeing red.",
        "against": "Conceivability may not show possibility. The scientist may gain a new concept or ability for an old physical fact, not a new fact.",
        "read": "Jackson 1982, Epiphenomenal Qualia; Chalmers 1996, The Conscious Mind",
    },
    "MENTCAUSE": {
        "for": "A pain makes a person pull back a hand. A desire for water makes a person drink. Explanation and agency both depend on such causes.",
        "against": "Epiphenomenalism says that brain processes cause both the behaviour and the mental state. So the correlation between them does not show that the mental state causes anything.",
        "read": "Davidson 1970, Mental Events; Kim 1998, Mind in a Physical World",
    },
    "CLOSURE": {
        "for": "Physiology has found only physical causes at work in the body. Conservation laws leave no room for non-physical forces.",
        "against": "The principle may assume what it should prove, or it may be only an empirical bet. Quantum indeterminism and emergent forces could give physical effects without enough physical causes.",
        "read": "Papineau 2001, The Rise of Physicalism",
    },
    "NOIDENTITY": {
        "for": "Pain can exist in humans, octopuses and perhaps machines, with very different physical states. So pain is not identical to any one physical state.",
        "against": "Pain may be identical to a different physical kind in each species. Or pain may be a disjunctive or coarse-grained physical property.",
        "read": "Putnam 1967, Psychological Predicates; Fodor 1974, Special Sciences",
    },
    "EXCLUSION": {
        "for": "Suppose a physical cause is already sufficient, and a different mental cause also acts. Then the effect has two sufficient causes, which is overdetermination.",
        "against": "Rejecting this claim means rejecting the atlas's reading of 'sufficient cause': on that reading, the claim follows from the definitions. Whether two sufficient causes amount to genuine overdetermination is a separate step (the claim that two sufficient causes overdetermine in the genuine sense).",
        "read": "Kim 1998, Mind in a Physical World; Bennett 2003, Why the Exclusion Problem Seems Intractable",
    },
    "NOOVER": {
        "for": "Systematic genuine overdetermination would be like a firing squad at every event, where each of many shots kills alone. Such a coincidence is hard to believe and not parsimonious.",
        "against": "Some hold that overdetermination is not so bad: a mental cause that always comes with its physical base is not a coincidence, even if the two could come apart.",
        "read": "Kim 1998, Mind in a Physical World; Sider 2003, What's So Bad About Overdetermination?",
    },
    "GENUINEOVER": {
        "for": "Two distinct causes, each enough alone, look like a firing squad: each would bring about the effect without the other. That is what overdetermination means.",
        "against": "The counterfactual test: genuine overdetermination needs each cause to occur without the other. A mental property cannot occur without the physical state that realizes it, so the realizer and the mental property do not overdetermine their effect.",
        "read": "Kim 2005, Physicalism, or Something Near Enough; Bennett 2003, Why the Exclusion Problem Seems Intractable",
    },
    "BRIDGE": {
        "for": "A non-physical mind that causes acts is a cause outside the physical chain of events. That is what irreducible agency means.",
        "against": "The link is contested. Earlier events could cause a non-physical mental state too. Then its causation is ordinary event causation, not agency.",
        "read": "Chisholm 1964, Human Freedom and the Self",
    },
    "PHYSAGENT": {
        "for": "If minds are physical, every act has earlier physical events as causes. So an agent as cause adds nothing beyond those events.",
        "against": "The link is contested. Emergentism says that a physical system as a whole can have new causal powers. These can include the power of an agent to cause.",
        "read": "O'Connor 2000, Persons and Causes",
    },
    "MINDNAT": {
        "for": "Natural science studies physical things and laws. A non-physical mind is outside that area, so it is outside nature.",
        "against": "Naturalistic dualism says that non-physical properties can follow natural psychophysical laws. So they are part of nature.",
        "read": "Chalmers 1996, The Conscious Mind",
    },
    # Abstract objects (mathematics)
    "MATHKNOW": {
        "for": "We know that 2 + 2 = 4 and that there are infinitely many primes. Proof gives the strongest certainty that we have.",
        "against": "Fictionalism says that mathematical statements are strictly false. Then mathematical knowledge is only knowledge of what follows inside the fiction.",
        "read": "Field 1980, Science without Numbers",
    },
    "FACTIVE": {
        "for": "Knowledge is factive: to know that p, p must be true. Mathematics is no exception.",
        "against": "Some views treat mathematical knowledge as knowledge of what follows from axioms. That needs only true conditionals, not the literal truth of theorems.",
        "read": "Benacerraf 1973, Mathematical Truth",
    },
    "SEMUNIF": {
        "for": "Semantic uniformity: '7 is prime' has the same form as 'Mars is red'. So it is true only if '7' refers to an object.",
        "against": "Nominalist paraphrase and structuralist or modal readings give truth conditions for mathematics. These conditions do not refer to abstract objects.",
        "read": "Benacerraf 1973, Mathematical Truth",
    },
    "CAUSALK": {
        "for": "Abstract objects are outside space and time, and they cause nothing. So no reliable process connects our beliefs to them.",
        "against": "The causal theory of knowledge is false for logic and mathematics. A priori reasoning or the coherence of a consistent theory may explain reliable belief.",
        "read": "Benacerraf 1973, Mathematical Truth; Field 1989, Realism, Mathematics and Modality",
    },
    "INDISP": {
        "for": "Physics states its laws with real numbers, functions and differential equations. No one knows how to state them without mathematics.",
        "against": "Nominalized versions of physics restate theories without numbers, for example Newtonian gravitation. This suggests that mathematics is only a useful tool.",
        "read": "Colyvan 2001, The Indispensability of Mathematics; Field 1980, Science without Numbers",
    },
    "INDISPEXIST": {
        "for": "Confirmation holism: evidence confirms a theory as a whole. So it confirms the mathematical posits along with the physical ones.",
        "against": "Scientists use idealizations such as frictionless planes and infinite populations. These are indispensable yet false. So indispensability does not show existence.",
        "read": "Quine 1948, On What There Is; Maddy 1992, Indispensability and Practice",
    },
    "REALISM": {
        "for": "The no-miracles argument: our best theories predict very well. This would be a miracle unless they were approximately true.",
        "against": "The pessimistic induction: many successful past theories, such as the ether theory, were false. So success does not show truth.",
        "read": "Putnam 1975, Mathematics, Matter and Method; van Fraassen 1980, The Scientific Image",
    },
    "ABSNAT": {
        "for": "Natural things have a place in space and time, and they cause and are caused. Abstract objects do neither.",
        "against": "If science cannot do without numbers, a naturalism based on science should count them as part of nature.",
        "read": "Quine 1948, On What There Is",
    },
    # Scientific realism (science)
    "SUCCESS": {
        "for": "Science predicts eclipses, new particles and the behaviour of drugs and devices very accurately.",
        "against": "Success is often limited to a narrow domain. Theories often fail when scientists extend them to new domains.",
        "read": "Putnam 1975, Mathematics, Matter and Method; Laudan 1981, A Confutation of Convergent Realism",
    },
    "NMA": {
        "for": "Approximate truth is the best explanation of predictive success. Without it, success would be a miracle.",
        "against": "Selection may explain success: only successful theories survive, as only adapted mice survive. So truth is not needed.",
        "read": "Putnam 1975, Mathematics, Matter and Method; van Fraassen 1980, The Scientific Image",
    },
    "IBE": {
        "for": "Inference to the best explanation is how science and common sense reason. For example, people reason from tracks in the snow to a passing animal.",
        "against": "The best explanation may be only the best of a bad set. Also, no one has shown that virtues such as simplicity go with truth.",
        "read": "Lipton 1991, Inference to the Best Explanation; van Fraassen 1989, Laws and Symmetry",
    },
    "PASTFALSE": {
        "for": "The ether theory of light, the caloric theory of heat and the phlogiston theory were successful. Yet their central terms do not refer.",
        "against": "Divide et impera: the parts of past theories that made the predictions survive in later theories. For Psillos 1999, these are the working posits; for Worrall 1989, the structure of the equations.",
        "read": "Laudan 1981, A Confutation of Convergent Realism; Worrall 1989, Structural Realism: The Best of Both Worlds?",
    },
    "PMIREASON": {
        "for": "Past theories were as successful as ours and still false. So success is no good sign of truth, and we lack good reason to believe our theories.",
        "against": "The base-rate fallacy: the rate of false theories among successful ones tells us nothing without the base rate of true theories. Also, current theories are far better tested.",
        "read": "Laudan 1981, A Confutation of Convergent Realism; Stanford 2006, Exceeding Our Grasp",
    },
    "REASONTOBELIEVE": {
        "for": "The no-miracles argument and the success of new predictions give good reason to believe our best theories.",
        "against": "Agnosticism: empirical adequacy explains all that science needs, so the belief that theories are approximately true goes beyond our evidence.",
        "read": "Psillos 1999, Scientific Realism: How Science Tracks Truth; van Fraassen 1980, The Scientific Image",
    },
    "NMASTRUCT": {
        "for": "The equations of past theories survive theory change, as Fresnel's equations survive in Maxwell's theory of light. Success needs only this structure to be right.",
        "against": "Selection may explain success without any truth, about structure or about content.",
        "read": "Worrall 1989, Structural Realism: The Best of Both Worlds?",
    },
    "STRUCTURECONTENT": {
        "for": "Equations say nothing without an account of what they are about. So knowledge of structure already is knowledge of the nature of things.",
        "against": "The same equations can hold of very different things, as with light as a wave in the ether and as an electromagnetic field. So we can know structure without knowing nature.",
        "read": "Psillos 1995, Is Structural Realism the Best of Both Worlds?; Worrall 1989, Structural Realism: The Best of Both Worlds?",
    },
    "PMI": {
        "for": "Current theories look as successful to us as past theories looked to their users. So the same inductive inference applies.",
        "against": "Current theories are far more successful and better tested. Also, the induction commits a base-rate fallacy.",
        "read": "Laudan 1981, A Confutation of Convergent Realism; P. J. Lewis 2001, Why the Pessimistic Induction Is a Fallacy; Magnus & Callender 2004, Realist Ennui and the Base Rate Fallacy",
    },
    # Aesthetic value (aesthetics)
    "BETTERTASTE": {
        "for": "It seems absurd to rank a great poet equal to a forgotten bad writer. Also, critics with practice and fine perception agree over time.",
        "against": "Taste may only express personal and cultural preference. Critics may agree because of shared training, not better judgment.",
        "read": "Hume 1757, Of the Standard of Taste",
    },
    "BETTERFACT": {
        "for": "To be better at judging is to be right more often. Being right needs a fact that does not depend on the judge.",
        "against": "A response-dependent standard can make some taste better without mind-independent facts. An example is the joint verdict of ideal critics.",
        "read": "Hume 1757, Of the Standard of Taste",
    },
    "FAULTLESS": {
        "for": "Two people can disagree about whether a dish is tasty or a film is beautiful. Yet neither seems to have made an error.",
        "against": "Some aesthetic disputes seem to have a wrong side, for example about a bad writer and a master. So not all disputes are faultless.",
        "read": "Kölbel 2004, Faultless Disagreement",
    },
    "BETTERFAULT": {
        "for": "If one judgment is better than another, the person with the worse judgment has made a mistake. So their disagreement is not faultless.",
        "against": "A relativist can say a judgment is better only by a standard of taste. Two people with different standards can then disagree, and neither is at fault.",
        "read": "Hume 1757, Of the Standard of Taste; Kölbel 2004, Faultless Disagreement",
    },
    "FAULTNOFACT": {
        "for": "If a fact makes one side right, the other side believes something false. So that side is at fault.",
        "against": "Relativist semantics lets the parties disagree about one proposition. It is true relative to one standard and false relative to another. So there are facts on each side.",
        "read": "MacFarlane 2014, Assessment Sensitivity",
    },
    "AESTHNONNAT": {
        "for": "Aesthetic facts are evaluative. Like moral facts, they seem impossible to reduce to physical description.",
        "against": "Aesthetic properties supervene on perceptible properties. They may be response-dependent properties, which natural psychology can describe.",
        "read": "Sibley 1959, Aesthetic Concepts",
    },
    # Machine minds
    "FUNCTIONALISM": {
        "for": "Multiple realizability: a mental state is defined by its causal role among inputs, outputs and other states. What realizes it does not matter.",
        "against": "Consider the absent and inverted qualia cases, such as a nation that plays the roles of a brain. They suggest that functional role leaves out experience.",
        "read": "Putnam 1967, Psychological Predicates; Block 1978, Troubles with Functionalism",
    },
    "FUNCAI": {
        "for": "Suppose understanding is a functional role. Then any system that has that role understands, including a computer running a program.",
        "against": "Psychofunctionalism defines states by detailed roles that empirical psychology finds. A program may not have those roles.",
        "read": "Block 1978, Troubles with Functionalism",
    },
    "CHINESEROOM": {
        "for": "The Chinese room: a person follows a program for Chinese symbols and gives correct answers. Yet the person understands no Chinese.",
        "against": "The systems reply: the person is only a part. The whole system of person, rules and papers may understand.",
        "read": "Searle 1980, Minds, Brains, and Programs",
    },
    "ZOMBIEPOSS": {
        "for": "A physical copy of our world without experience seems ideally conceivable. Ideal conceivability is a guide to possibility.",
        "against": "Consciousness may be a physical property. Then a zombie world is as impossible as water that is not H2O, whatever seems conceivable.",
        "read": "Chalmers 1996, The Conscious Mind; Kirk 1974, Zombies v. Materialists",
    },
    "AQNOTFN": {
        "for": "A zombie copies every functional role of a conscious being. So if it lacks consciousness, consciousness is not a functional role.",
        "against": "A functionalist can deny that zombies are possible. Also, the conditional says nothing against functionalism about non-conscious states such as belief.",
        "read": "Chalmers 1996, The Conscious Mind",
    },
    "ZOMBIE": {
        "for": "Supervenience means no difference in consciousness without a physical difference. A zombie world is exactly such a difference.",
        "against": "The conditional is close to true by definition. Physicalists accept it and deny instead that a zombie world is possible.",
        "read": "Chalmers 1996, The Conscious Mind",
    },
    "PHYSICALISM": {
        "for": "Causal closure and the success of neuroscience suggest that mental states that cause behaviour must be physical.",
        "against": "The knowledge argument and the zombie argument suggest that phenomenal facts do not follow from physical facts.",
        "read": "Smart 1959, Sensations and Brain Processes; Chalmers 1996, The Conscious Mind",
    },
    # Libet
    "RPPRECEDES": {
        "for": "In the readiness-potential experiments, brain activity rises about 350 milliseconds before the reported urge to move.",
        "against": "Reports of the time of an urge are unreliable. The method of measurement may also shift the reported time.",
        "read": "Libet 1985, Unconscious Cerebral Initiative and the Role of Conscious Will in Voluntary Action",
    },
    "RPINITIATES": {
        "for": "A process that starts earlier and leads to the movement seems to be its cause. The conscious choice then seems a later effect.",
        "against": "The accumulator model shows that the readiness potential may be an average of random neural noise. It need not be a commitment to move.",
        "read": "Schurger, Sitt & Dehaene 2012, An Accumulator Model for Spontaneous Neural Activity Prior to Self-Initiated Movement",
    },
    "CONSCIOUSWILL": {
        "for": "From the inside, a person seems to start a movement by choosing it. Choices also predict movements reliably.",
        "against": "Some cases show illusory control or automatic behaviour. There, the feeling of willing comes apart from the cause of the movement.",
        "read": "Wegner 2002, The Illusion of Conscious Will; Mele 2009, Effective Intentions",
    },
    "SOURCEWILL": {
        "for": "If a person is the source of an act, something conscious must start or stop it. Otherwise unconscious processes are the source.",
        "against": "Source freedom may need only that the act comes from the agent's reasons and character. These can work through unconscious processes.",
        "read": "Libet 1999, Do We Have Free Will?",
    },
    "VETONEURO": {
        "for": "Every mental event has neural correlates. So a veto should also have unconscious neural causes before it.",
        "against": "No experiment has shown an unconscious cause of the veto. Also, neural correlates of a conscious veto need not be unconscious causes.",
        "read": "Mele 2009, Effective Intentions",
    },
    "WILLCAUSE": {
        "for": "A conscious choice is a mental state. So if a choice starts an act, a mental state causes behaviour.",
        "against": "The conditional is trivially true. The dispute is only about whether its antecedent is true.",
        "read": "Wegner 2002, The Illusion of Conscious Will; Mele 2009, Effective Intentions",
    },
    # Lucas-Penrose
    "KNOWOWNGODEL": {
        "for": "By following the incompleteness proof, we see that the Gödel sentence of any consistent system is true.",
        "against": "We know that the Gödel sentence is true only if we know that the system is consistent. We cannot know that about our own system.",
        "read": "Lucas 1961, Minds, Machines and Gödel; Penrose 1994, Shadows of the Mind",
    },
    "SYSTEMNOGODEL": {
        "for": "The first incompleteness theorem: a consistent formal system that contains arithmetic cannot prove its own Gödel sentence.",
        "against": "Knowledge need not be proof inside the system. A system could hold the belief by an unsound or non-deductive route.",
        "read": "Benacerraf 1967, God, the Devil, and Gödel",
    },
    "FUNCCOMP": {
        "for": "Suppose mental states are functional roles of a computing brain. Then our reasoning is what some machine computes, and so the output of a formal system.",
        "against": "Functional roles need not be computable: non-computable physical processes might realize them. Then our reasoning is the output of no formal system.",
        "read": "Lucas 1961, Minds, Machines and Gödel; Penrose 1989, The Emperor's New Mind",
    },
    "CONSISTENTREASON": {
        "for": "We take our mathematical reasoning to be sound: we accept only what we can prove, and a sound system is consistent.",
        "against": "Human reasoning is often inconsistent, and an inconsistent system proves everything, including its own Gödel sentence. So a machine that may make mistakes escapes the argument.",
        "read": "Lucas 1961, Minds, Machines and Gödel; Turing 1950, Computing Machinery and Intelligence",
    },
    "UNDECIDABLEIFSYS": {
        "for": "The incompleteness theorem applies to any consistent formal system. So our own system leaves some arithmetical truths unprovable for us.",
        "against": "A system can extend itself by adding new axioms. So no particular truth must stay undecidable for us forever.",
        "read": "Gödel 1951, Some Basic Theorems on the Foundations of Mathematics and Their Implications",
    },
    "NOIGNORABIMUS": {
        "for": "Every well-posed mathematical problem seems to have a solution in principle. Mathematical practice works on this faith.",
        "against": "Independence proofs, such as for the continuum hypothesis, suggest that some questions may never be answered.",
        "read": "Hilbert 1900, Mathematical Problems",
    },
    # Quantum mechanics
    "COMPLETE": {
        "for": "Standard quantum mechanics uses only the wave function to predict every outcome. No one has found extra variables.",
        "against": "Hidden-variable theories, such as pilot-wave theory, add particle positions. They make every prediction that the standard theory makes. So the wave function may be incomplete.",
        "read": "Maudlin 1995, Three Measurement Problems",
    },
    "LINEAR": {
        "for": "The wave equation is linear and has passed every test. Collapse is an extra law with no exact statement in the standard theory.",
        "against": "Spontaneous collapse theories add an exact nonlinear law that fits all present data. So linearity may fail at large scales.",
        "read": "Maudlin 1995, Three Measurement Problems; Ghirardi, Rimini & Weber 1986, Unified Dynamics for Microscopic and Macroscopic Systems",
    },
    "DETERMINATE": {
        "for": "Every experimenter sees a pointer at one position, never at many positions at once.",
        "against": "The many-worlds view explains why each observer sees one outcome. All outcomes happen, but in different branches.",
        "read": "Maudlin 1995, Three Measurement Problems; Everett 1957, Relative State Formulation of Quantum Mechanics",
    },
    "MEASUREMENTPROBLEM": {
        "for": "Linear dynamics turns a superposed system and a ready device into a superposition of devices with different outcomes.",
        "against": "The conditional is a theorem of the formalism. The dispute is only about which premise to give up.",
        "read": "Maudlin 1995, Three Measurement Problems",
    },
    "INCOMPLETE": {
        "for": "Suppose the wave function leaves out physical properties. Then either other variables supply them, or the wave function does not describe physical states.",
        "against": "There may be other options. The wave function could partly describe a physical state, without hidden variables and without being pure information.",
        "read": "Bohm 1952, A Suggested Interpretation of the Quantum Theory in Terms of Hidden Variables",
    },
    "FOLIATION": {
        "for": "Nonlocality theorems show that hidden variables must act at a distance. Pilot-wave dynamics uses a preferred foliation to fix the order of such acts.",
        "against": "Some relativistic hidden-variable models get the foliation from the wave function itself. Others use retrocausal influences.",
        "read": "Bell 1964, On the Einstein Podolsky Rosen Paradox; Maudlin 2011, Quantum Non-Locality and Relativity",
    },
    "NOFRAME": {
        "for": "Special relativity treats all inertial frames alike. No experiment has detected a preferred frame of simultaneity.",
        "against": "A preferred frame could exist without being detectable. Also, cosmology already offers a natural rest frame: the frame of the background radiation.",
        "read": "Einstein 1905, On the Electrodynamics of Moving Bodies",
    },
    "PSIONTIC": {
        "for": "Consider the theorem on independent preparations. It shows this: suppose different wave functions share some real states. Then joint measurements give outcomes that quantum mechanics forbids.",
        "against": "The theorem rests on more than preparation independence: it assumes a model in which real states fix measurement probabilities. An epistemic view can reject that framework.",
        "read": "Pusey, Barrett & Rudolph 2012, On the Reality of the Quantum State; Harrigan & Spekkens 2010, Einstein, Incompleteness, and the Epistemic View of Quantum States",
    },
    "PREPINDEP": {
        "for": "Two systems prepared in separate labs, with no contact, should not have correlated physical states. Science assumes such independence everywhere.",
        "against": "Real states could be correlated across systems by a common past or by influences that relativity hides. Some epistemic views of the wave function give up this assumption.",
        "read": "Pusey, Barrett & Rudolph 2012, On the Reality of the Quantum State; Leifer 2014, Is the Quantum State Real? An Extended Review of ψ-ontology Theorems",
    },
    "REALSTATES": {
        "for": "In experiments, particles leave tracks, carry energy and cause clicks. Real physical states best explain this.",
        "against": "Quantum Bayesian and operationalist views treat quantum mechanics as a tool for predicting experiences. They make no commitment to underlying states.",
        "read": "Harrigan & Spekkens 2010, Einstein, Incompleteness, and the Epistemic View of Quantum States; Fuchs 2010, QBism, the Perimeter of Quantum Bayesianism",
    },
    "COLLAPSECHANCE": {
        "for": "Collapse theories make the outcome chancy to give the squared-amplitude rule. Nothing in the earlier wave function fixes which outcome comes.",
        "against": "In principle, hidden factors could fix a collapse. Then the chance could be epistemic, not irreducible.",
        "read": "Ghirardi, Rimini & Weber 1986, Unified Dynamics for Microscopic and Macroscopic Systems",
    },
    "PROBRULE": {
        "for": "The squared-amplitude rule predicts relative frequencies of outcomes very accurately. That is what genuine probabilities do.",
        "against": "In a branching world every outcome happens. So the numbers may measure the weight of branches, not chances of what will happen.",
        "read": "Wallace 2012, The Emergent Multiverse",
    },
    "BRANCHPROBABILITY": {
        "for": "Probability measures uncertainty about which outcome happens. If all outcomes happen, there is nothing to be uncertain about.",
        "against": "Rational choice theory gives an argument for the rule. An agent in a branching world should weigh branches by the squared-amplitude rule. This may be enough for probability.",
        "read": "Wallace 2012, The Emergent Multiverse",
    },
    # Continuum hypothesis
    "SETPLURALISM": {
        "for": "The standard axioms of set theory neither prove nor refute the continuum hypothesis (Gödel 1940; Cohen 1963). Forcing builds many well-understood models where it holds or fails, and set theorists move between them easily.",
        "against": "Forcing models may be only countable models inside one universe, not rival universes. So they do not show that many universes are real.",
        "read": "Hamkins 2012, The Set-Theoretic Multiverse; Cohen 1963, The Independence of the Continuum Hypothesis",
    },
    "PLURALINDETERMINATE": {
        "for": "Suppose many equally real universes exist, and the hypothesis holds in some and fails in others. Then no one universe fixes its truth value.",
        "against": "Truth could mean truth in all universes; then the hypothesis is determinately not true. Or truth could mean truth in a preferred universe. The Lean proof assumes that truth is truth in a universe, with no preferred universe.",
        "read": "Hamkins 2012, The Set-Theoretic Multiverse",
    },
    "SHARPCONCEPT": {
        "for": "The concept of an arbitrary subset is clear. Second-order logic with standard semantics fixes the power set of the natural numbers up to isomorphism.",
        "against": "The concept of an arbitrary subset may be vague. Independence proofs show that no first-order axioms fix which sets exist.",
        "read": "Martin 2001, Multiple Universes of Sets and Indeterminate Truth Values",
    },
    "SHARPUNIVERSE": {
        "for": "If the concept fixes the sets of reals, any two universes that fit it agree on them. So they are one universe up to that level.",
        "against": "An exact concept may still fit universes of different heights or widths. This can happen if the concept of set leaves room, not only the concept of real.",
        "read": "Martin 2001, Multiple Universes of Sets and Indeterminate Truth Values",
    },
    "UNIVERSEDETERMINATE": {
        "for": "In one universe, the set of reals has one size. So the statement that this size is the first uncountable one is true or false there.",
        "against": "The conditional is almost trivial. The doubt is only about whether exactly one universe exists.",
        "read": "Martin 2001, Multiple Universes of Sets and Indeterminate Truth Values; Hamkins 2012, The Set-Theoretic Multiverse",
    },
    "PLATONISMUNIVERSE": {
        "for": "Suppose sets are real abstract objects and only one structure of them exists. Then the hypothesis is a question about that structure.",
        "against": "Platonism is consistent with many universes. A platonist may accept that many universes of sets are equally real.",
        "read": "Gödel 1947, What Is Cantor's Continuum Problem?",
    },
    # Perception
    "HALLUCINATION": {
        "for": "It seems possible to stimulate the brain just as a real object would. This could give an experience that the subject cannot tell apart from perception.",
        "against": "It is an empirical guess that such a perfect hallucination is possible. Actual hallucinations often look different when the subject reflects.",
        "read": "Robinson 1994, Perception",
    },
    "COMMONFACTOR": {
        "for": "An object or direct stimulation can cause the same brain state. The same proximate cause should give the same kind of experience.",
        "against": "Disjunctivism: the subject cannot tell the two experiences apart, but this is only an epistemic fact. It does not show that they share a nature.",
        "read": "Robinson 1994, Perception; Martin 2004, The Limits of Self-Awareness",
    },
    "NAIVEREALISM": {
        "for": "Perceptual experience seems to present the objects themselves. Naive realism best explains how perception makes demonstrative thought, such as 'that cup', possible.",
        "against": "The argument from hallucination suggests that the same experience can exist without the object. So the object cannot be part of it.",
        "read": "Campbell 2002, Reference and Consciousness; Brewer 2011, Perception and Its Objects",
    },
    "NAIVEDISJUNCTION": {
        "for": "If an object is part of a perception, an experience without that object lacks a part. So the two differ in kind.",
        "against": "The two could share a common kind at a more general level and differ in their parts. A whole cake and a slice are both cake.",
        "read": "Martin 2004, The Limits of Self-Awareness",
    },
    "PHENOMENALPRINCIPLE": {
        "for": "When something looks red, the redness seems present to the subject. This is hard to explain unless something is red.",
        "against": "Representationalism says that an experience can represent redness when nothing is red. In the same way, a picture can show a unicorn.",
        "read": "Robinson 1994, Perception; Broad 1923, Scientific Thought",
    },
    "FROMHALLUCINATION": {
        "for": "Combine the phenomenal principle with hallucination. Something has the apparent qualities, and nothing physical does. So a sense datum has them, in all experience.",
        "against": "Both premises can be denied. Representationalism and adverbialism about perception reject the phenomenal principle, and disjunctivism rejects the common factor.",
        "read": "Ayer 1940, The Foundations of Empirical Knowledge; Robinson 1994, Perception",
    },
    "NOSENSEDATA": {
        "for": "Sense data are strange private objects with no place in physical space. Also, transparency suggests that we attend only to external things.",
        "against": "The argument from hallucination and the phenomenal principle seem to show something. Some mind-dependent object has the qualities that appear.",
        "read": "Harman 1990, The Intrinsic Quality of Experience; Robinson 1994, Perception",
    },
    "NAIVENOSENSEDATA": {
        "for": "Suppose the object itself is part of the experience. Then the subject is directly conscious of the object, so no intermediate is needed.",
        "against": "A naive realist could still hold that the subject is conscious of the object through a mind-dependent appearance.",
        "read": "Martin 2004, The Limits of Self-Awareness",
    },
    "TRANSPARENCY": {
        "for": "When a person attends to an experience of a tree, attention goes to the tree and its colours. It does not find an inner quality.",
        "against": "Blurry vision, afterimages and phosphenes seem to show qualities of the experience itself. They are not qualities of any object.",
        "read": "Harman 1990, The Intrinsic Quality of Experience; Tye 1995, Ten Problems of Consciousness",
    },
    "TRANSPARENTCONTENT": {
        "for": "Introspection may find only represented qualities. Then the best explanation is that phenomenal character just is represented content.",
        "against": "Transparency is a fact about attention. It may not show what fixes phenomenal character. Inverted spectrum cases suggest that content does not fix it.",
        "read": "Tye 2000, Consciousness, Color, and Content",
    },
    "INVERTEDSPECTRUM": {
        "for": "The inverted spectrum and inverted earth cases describe subjects who represent the same colours. Yet their experiences differ in what they are like.",
        "against": "Representationalists reply that the cases change what is represented. Or the cases describe no real phenomenal difference.",
        "read": "Shoemaker 1982, The Inverted Spectrum; Block 1990, Inverted Earth",
    },
    "INVERTEDQUALIA": {
        "for": "Suppose two experiences share all content but differ in character. Then content does not fix character, by the definition of fixing.",
        "against": "The conditional is valid. The dispute is only about whether such cases are possible.",
        "read": "Block 1990, Inverted Earth",
    },
    "INVERTEDNEEDSQ": {
        "for": "Phenomenal character is what it is like to have an experience. A difference in it can exist only if there is something it is like.",
        "against": "An illusionist can read the case as a difference in how experiences seem to introspection. There need be no real phenomenal character.",
        "read": "Shoemaker 1982, The Inverted Spectrum; Frankish 2016, Illusionism as a Theory of Consciousness",
    },
    # Intentionality
    "INTENTIONALITY": {
        "for": "Beliefs and desires are about things, and their content explains behaviour. The listed options cover the main theories of what fixes content.",
        "against": "Eliminativism denies that any mental states have content. Also, the list of grounds may leave out other options.",
        "read": "Fodor 1987, Psychosemantics; Dennett 1987, The Intentional Stance",
    },
    "SWAMPMAN": {
        "for": "Swampman behaves, talks and reasons exactly as the original thinker does. So it seems arbitrary to say that he has no thoughts.",
        "against": "Teleosemantics says that content depends on history. A counterfeit coin is not money, however perfect it is.",
        "read": "Davidson 1987, Knowing One's Own Mind; Millikan 1984, Language, Thought, and Other Biological Categories",
    },
    "TELEOHISTORY": {
        "for": "Biological function is what natural selection favoured a trait for. So a being with no selective history has states with no function and no content.",
        "against": "Function might be defined by current dispositions, or by what a trait does for the system now. This needs no history.",
        "read": "Millikan 1984, Language, Thought, and Other Biological Categories; Papineau 1987, Reality and Representation",
    },
    "SHAREDCONTENT": {
        "for": "Psychological generalizations and communication need people with different beliefs to think the same thought. An example is the thought that water is wet.",
        "against": "Similar content may be enough for psychology and communication. So strictly shared content may not be needed.",
        "read": "Fodor & Lepore 1992, Holism: A Shopper's Guide",
    },
    "ROLEHOLISM": {
        "for": "Suppose the role of a thought includes all its inferential connections. Then any change in belief changes the connections, and so the content.",
        "against": "Molecular theories count only some inferences as fixing content. So many beliefs can differ while roles stay the same.",
        "read": "Fodor & Lepore 1992, Holism: A Shopper's Guide",
    },
    "CONTENTDETERMINATE": {
        "for": "From the first-person view, a person knows that 'rabbit' means rabbit, not undetached rabbit parts. Also, logic needs determinate meanings.",
        "against": "The rule-following problem and the indeterminacy of translation suggest that no facts pick out one meaning among rivals.",
        "read": "Kripke 1982, Wittgenstein on Rules and Private Language; Quine 1960, Word and Object",
    },
    "INTERPRETINDETERMINACY": {
        "for": "The gavagai case: 'rabbit', 'rabbit stage' and 'undetached rabbit part' fit all the behavioural evidence equally well.",
        "against": "Rules of interpretation, such as charity and simplicity, may favour one interpretation. So the evidence may not be equally balanced.",
        "read": "Quine 1960, Word and Object; Davidson 1973, Radical Interpretation",
    },
    "UNCONSCIOUSCONTENT": {
        "for": "A person believes that Paris is in France while asleep. That belief explains later behaviour, so it has its own content.",
        "against": "Phenomenal intentionality says that such states have content only derivatively. They get it through dispositions to give rise to conscious thoughts.",
        "read": "Searle 1992, The Rediscovery of the Mind",
    },
    "PHENOMENALUNCONSCIOUS": {
        "for": "Suppose phenomenal character is what fixes content. Then a state without phenomenal character has nothing to fix its own content.",
        "against": "A phenomenal theory could allow unconscious states to have content. Their connections to possible conscious states could fix it.",
        "read": "Kriegel 2011, The Sources of Intentionality",
    },
    "PRIMITIVENONNATURAL": {
        "for": "Naturalism needs non-intentional properties to fix intentional properties. Content fixed by nothing would be a brute addition.",
        "against": "Physics has primitive properties such as charge, which are natural yet not fixed by anything else. So primitive content could be natural.",
        "read": "Fodor 1987, Psychosemantics",
    },
    "PHENOMENALNEEDSQ": {
        "for": "Phenomenal consciousness can fix content only if it exists. What does not exist fixes nothing.",
        "against": "The conditional is trivially valid. The dispute is about whether its antecedent is true.",
        "read": "Horgan & Tienson 2002, The Intentionality of Phenomenology and the Phenomenology of Intentionality",
    },
    # Propositional attitudes
    "BELIEFSEXIST": {
        "for": "The self-refutation argument: to assert eliminativism is to present it as true. That expresses a belief that eliminativism is true.",
        "against": "The argument assumes what it should prove. Neural states without content might explain assertion, as eliminativism predicts.",
        "read": "Baker 1987, Saving Belief; Boghossian 1990, The Status of Content",
    },
    "FOLKFALSE": {
        "for": "Folk psychology has not grown in thousands of years, like other stagnant theories. It cannot explain sleep, learning, memory or mental disease.",
        "against": "Folk psychology predicts behaviour very well in daily life. Its failures in other domains show only that it is limited.",
        "read": "Churchland 1981, Eliminative Materialism and the Propositional Attitudes",
    },
    "ELIMINATION": {
        "for": "Phlogiston and caloric fluid were posits of false theories. We concluded that they do not exist.",
        "against": "Reference may survive a change of theory, as electrons survived false theories of electrons. So a false theory can posit real things.",
        "read": "Churchland 1981, Eliminative Materialism and the Propositional Attitudes; Stich 1996, Deconstructing the Mind",
    },
    "BELIEFNATURE": {
        "for": "The representational, dispositional and phenomenal theories are the main accounts of what a belief is.",
        "against": "The list may not be complete. Interpretivism and mixed views treat belief as a pattern seen from an intentional stance.",
        "read": "Fodor 1975, The Language of Thought; Schwitzgebel 2002, A Phenomenal, Dispositional Account of Belief",
    },
    "CHESSPROGRAM": {
        "for": "A chess program reliably moves its queen out early. Ascribing that belief predicts its play. Yet no line of code states it.",
        "against": "The ascription may be only a useful stance, not a literal belief. So the case shows nothing about real beliefs.",
        "read": "Dennett 1978, Brainstorms",
    },
    "CHESSREPRESENT": {
        "for": "Suppose the program has the belief but stores no representation with its content. Then not every belief is a stored representation.",
        "against": "The conditional is valid. The dispute is about whether the program really believes.",
        "read": "Dennett 1978, Brainstorms",
    },
    "PARALYSIS": {
        "for": "A completely paralysed patient can still think and believe. Later reports of locked-in patients show this.",
        "against": "Dispositions can depend on the body working. So a paralysed person still has dispositions that cannot show in behaviour.",
        "read": "Putnam 1963, Brains and Behavior",
    },
    "PARALYSISDISPOSITION": {
        "for": "Suppose someone with no behavioural dispositions has beliefs. Then belief is not a pattern of behavioural dispositions.",
        "against": "Dispositional theories include dispositions to have thoughts and feelings. A paralysed person keeps these.",
        "read": "Schwitzgebel 2002, A Phenomenal, Dispositional Account of Belief",
    },
    "SLEEPBELIEF": {
        "for": "Beliefs continue through dreamless sleep, when there is no phenomenal character. So belief cannot be a phenomenal state.",
        "against": "A phenomenal theory may hold that belief is a disposition toward phenomenal states. Such a disposition continues through sleep.",
        "read": "Searle 1992, The Rediscovery of the Mind; Kriegel 2011, The Sources of Intentionality",
    },
    # Extended mind
    "OTTO": {
        "for": "Otto looks in his notebook to find the museum, just as Inga looks in her memory. The notebook guides his walk in the same way.",
        "against": "Otto reads the notebook by perception, while Inga recalls by memory. So the two processes have different detailed roles.",
        "read": "Clark & Chalmers 1998, The Extended Mind",
    },
    "FUNCTIONALPARITY": {
        "for": "The parity principle: suppose a functional role defines belief. Then anything that plays that role is a belief, inside or outside the head.",
        "against": "Fine-grained functionalism could count the different routes of access as different roles. Then the notebook does not play the role of memory.",
        "read": "Clark & Chalmers 1998, The Extended Mind; Sprevak 2009, Extended Cognition and Functionalism",
    },
    "COUPLED": {
        "for": "In the case as described, Otto always carries the notebook. He uses it at once and trusts it as others trust memory.",
        "against": "Real notebooks get lost, and other people can change them. They are also slower to use than memory.",
        "read": "Clark & Chalmers 1998, The Extended Mind",
    },
    "COUPLINGCONSTITUTES": {
        "for": "Reliable access and trust make biological memory part of the cognitive system. So they do the same for the notebook.",
        "against": "The coupling-constitution fallacy: being causally coupled to a cognitive process does not make something part of that process.",
        "read": "Adams & Aizawa 2001, The Bounds of Cognition",
    },
    "NONDERIVED": {
        "for": "Words and marks mean something only because minds interpret them. So the mind itself must have content that comes from nothing else.",
        "against": "Some cognitive states may have partly derived content, such as mental images used with conventions. So not every state needs non-derived content.",
        "read": "Adams & Aizawa 2001, The Bounds of Cognition",
    },
    "NOTEBOOKDERIVED": {
        "for": "Ink marks in a notebook mean something only by the conventions of written language.",
        "against": "Within Otto's cognitive system, the marks may get content from their role. Brain states get content from their role in the same way.",
        "read": "Adams & Aizawa 2001, The Bounds of Cognition",
    },
    "MARKOFCOGNITIVE": {
        "for": "Suppose every cognitive state has non-derived content, and the notebook marks have only derived content. Then the marks are not cognitive.",
        "against": "A belief can have parts that lack non-derived content, as long as the whole state has it.",
        "read": "Adams & Aizawa 2001, The Bounds of Cognition",
    },
    # Other minds
    "ORGANIZATIONALINVARIANCE": {
        "for": "The fading qualia argument: suppose replacing neurons with chips made experience fade. Then the subject would not notice a dramatic change, which is implausible.",
        "against": "Experience might fade or stop suddenly. If the subject cannot notice, this may only show that reports track function, not experience.",
        "read": "Chalmers 1996, The Conscious Mind",
    },
    "FUNCTIONALORGANIZATION": {
        "for": "If consciousness is a functional role, a copy of the role is a copy of the consciousness.",
        "against": "Functionalism might hold for belief and desire but not for phenomenal states. Absent qualia cases suggest this.",
        "read": "Block 1978, Troubles with Functionalism",
    },
    "BRAINSIMULATION": {
        "for": "The physics of neurons is computable. So a large enough digital computer can implement the same causal organization.",
        "against": "Brain function may depend on continuous or quantum processes. Perhaps no digital computer can copy these at the right level of detail.",
        "read": "Chalmers 1996, The Conscious Mind; Penrose 1994, Shadows of the Mind",
    },
    "ORGANIZEDCOMPUTER": {
        "for": "Suppose a computer has the brain's detailed organization. Then by organizational invariance it is conscious, as the brain is.",
        "against": "Running a program may differ from having the causal organization. A program's states are ordered only abstractly.",
        "read": "Chalmers 1996, The Conscious Mind",
    },
    "BIOLOGICALVIEW": {
        "for": "A simulation of a storm makes nothing wet. So a simulation of a brain need not make anything conscious.",
        "against": "Consciousness may be an informational property, not a physical product like wetness. Then the right computation may be enough.",
        "read": "Searle 1980, Minds, Brains, and Programs; Searle 1992, The Rediscovery of the Mind",
    },
    "IIT": {
        "for": "Integrated information theory starts from axioms about experience. It predicts which brain regions support consciousness, for example the cortex but not the cerebellum.",
        "against": "The theory implies that simple grids of logic gates have more consciousness than humans. Many treat this as a reductio.",
        "read": "Tononi 2004, An Information Integration Theory of Consciousness",
    },
    "DIGITALINTEGRATION": {
        "for": "Digital hardware has a feed-forward and modular causal structure. So its integrated information is low, whatever program it runs.",
        "against": "Hardware with dense feedback could have more integrated information. Also, the measure is hard to compute for real systems.",
        "read": "Tononi & Koch 2015, Consciousness: Here, There and Everywhere?",
    },
    "IITCOMPUTER": {
        "for": "Suppose consciousness is integrated information and digital computers have almost none. Then they are not conscious by running programs.",
        "against": "The conditional is valid given its premises. Doubt falls on the theory and on the measurement.",
        "read": "Tononi & Koch 2015, Consciousness: Here, There and Everywhere?",
    },
    "FISHPAIN": {
        "for": "In experiments, injured trout rub the injured place and lose interest in new objects. They recover when they get morphine.",
        "against": "Such responses may be reflexes or nociception without experience. Also, some replications are disputed.",
        "read": "Sneddon, Braithwaite & Gentle 2003, Do Fishes Have Nociceptors?; Braithwaite 2010, Do Fish Feel Pain?",
    },
    "ANALOGY": {
        "for": "The argument from analogy: our own behaviour comes from our consciousness. So similar behaviour in others probably has the same cause.",
        "against": "The analogy rests on one case. Also, machines and simple organisms can behave as if conscious without being so.",
        "read": "Mill 1865, An Examination of Sir William Hamilton's Philosophy",
    },
    "CORTEX": {
        "for": "In humans, damage to the cortex removes conscious experience, while lower structures keep reflexes. So the cortex seems needed.",
        "against": "Children born without a cortex show signs of experience. Birds show conscious-seeming behaviour with a differently organized brain.",
        "read": "Key 2016, Why Fish Do Not Feel Pain",
    },
    "CORTEXFISH": {
        "for": "Fish brains lack a layered neocortex. So if a cortex is needed, fish are not conscious.",
        "against": "Parts of the fish pallium may do similar work. So it is unclear what counts as a cortex like ours.",
        "read": "Key 2016, Why Fish Do Not Feel Pain",
    },
    # Aesthetic experience
    "AESTHETICKINDS": {
        "for": "The hedonic, perceptual and sui generis accounts are the three main theories of aesthetic experience.",
        "against": "Some theorists deny that there is any special aesthetic experience at all. So the list may assume too much.",
        "read": "Beardsley 1958, Aesthetics: Problems in the Philosophy of Criticism; Dickie 1964, The Myth of the Aesthetic Attitude",
    },
    "TRAGEDY": {
        "for": "The paradox of tragedy: audiences feel grief and fear at tragedies, which are painful states. Yet they choose to see tragedies.",
        "against": "The pain may change into pleasure or mix with it. Then the experience as a whole is still pleasant.",
        "read": "Hume 1757, Of Tragedy",
    },
    "TRAGEDYPLEASURE": {
        "for": "If aesthetic experience is pleasure, every aesthetic experience is pleasant. So none is painful and not pleasant.",
        "against": "A hedonic theory can count mixed experiences as aesthetic. These are painful in part and pleasant in part.",
        "read": "Hume 1757, Of Tragedy; Feagin 1983, The Pleasures of Tragedy",
    },
    "LITERATURE": {
        "for": "Readers appreciate the plot and ideas of a novel and the elegance of a proof. They do not appreciate the look of the letters.",
        "against": "Reading involves perceiving words. Also, imagined sensory content in reading may count as perceptual attention.",
        "read": "",
    },
    "LITERATUREPERCEPTION": {
        "for": "If aesthetic experience is perceptual attention, every aesthetic experience includes perception by definition.",
        "against": "Perceptual theories may count imagination of sensible qualities as quasi-perception. This saves the literary cases.",
        "read": "",
    },
    "NOSPECIALSTATE": {
        "for": "The supposed aesthetic attitude is only attention. A distracted listener does not attend in a different way, only less.",
        "against": "Attending to an object for its own sake may feel different from attending for practical purposes. Many reports suggest this.",
        "read": "Dickie 1964, The Myth of the Aesthetic Attitude",
    },
    "SPECIALSTATE": {
        "for": "A special kind of experience should show itself to the subject who has it. Introspection is what reveals experiences.",
        "against": "Introspection is unreliable and may miss real kinds of experience. It also misses many features of perception.",
        "read": "Bullough 1912, 'Psychical Distance' as a Factor in Art and an Aesthetic Principle; Dickie 1964, The Myth of the Aesthetic Attitude",
    },
    # Units of selection
    "SOMEUNIT": {
        "for": "Natural selection acts on something. Genes and whole organisms are the main candidates, and many views accept both.",
        "against": "Selection might act only on groups, cells or species. Then it would act on neither genes nor organisms.",
        "read": "Okasha 2006, Evolution and the Levels of Selection",
    },
    "REPLICATORS": {
        "for": "Cumulative selection needs something that lasts over generations to collect change. Only faithful copies last that long.",
        "against": "Selection needs only heritable differences in fitness. Organisms and groups can have these without exact copying.",
        "read": "Williams 1966, Adaptation and Natural Selection; Dawkins 1976, The Selfish Gene",
    },
    "ORGANISMSNOTCOPIED": {
        "for": "Each organism is unique and dies, and meiosis shuffles its genome. So only its genes pass to offspring, not the organism.",
        "against": "Offspring resemble parents in heritable traits. That is all that selection on organisms needs.",
        "read": "Dawkins 1976, The Selfish Gene",
    },
    "GENECONTEXT": {
        "for": "One copy of the sickle-cell allele protects against malaria, but two copies cause anaemia. So its effect depends on context.",
        "against": "Most causes depend on context. Gene fitness can still be an average over contexts.",
        "read": "Sober & Lewontin 1982, Artifact, Cause and Genic Selection",
    },
    "BOOKKEEPING": {
        "for": "Suppose a gene's fitness is an average over contexts. Then it only summarizes selection on whole genotypes, so in such cases selection acts on organisms.",
        "against": "Genic pluralists say that the genic and organismic descriptions are equally good. So the average still tracks real causes, and selection need not act on organisms at all.",
        "read": "Sober & Lewontin 1982, Artifact, Cause and Genic Selection; Sterelny & Kitcher 1988, The Return of the Gene",
    },
    "NOGENESELECTION": {
        "for": "Selection sees only phenotypes: whole bodies that survive and reproduce. A gene has no phenotype of its own apart from the body it helps build.",
        "against": "Outlaw genes, such as meiotic drive genes, spread against the interest of their carriers. In such cases selection acts on the genes themselves.",
        "read": "Gould 1980, Caring Groups and Selfish Genes (in The Panda's Thumb); Mayr 1997, The Objects of Selection",
    },
    "OUTLAWGENES": {
        "for": "Meiotic drive genes and selfish genetic elements spread through populations. Yet they lower the fertility of their carriers.",
        "against": "Such genes may be rare. Suppressor genes, working at the level of the organism, may control their spread.",
        "read": "Burt & Trivers 2006, Genes in Conflict",
    },
    "OUTLAWSELECTION": {
        "for": "Suppose a gene spreads while it harms its carriers. Then its spread comes from a benefit to the gene, not to the organism.",
        "against": "The case may show selection among chromosomes or cells, not genes as such. So it supports multilevel selection.",
        "read": "Dawkins 1982, The Extended Phenotype",
    },
    # Values in science
    "ACCEPTANCE": {
        "for": "Scientists publish conclusions, build on hypotheses and advise on policy. This shows that they accept hypotheses.",
        "against": "Scientists may only give probabilities to hypotheses. They may leave acceptance for practical purposes to others.",
        "read": "Rudner 1953, The Scientist Qua Scientist Makes Value Judgments; Jeffrey 1956, Valuation and Acceptance of Scientific Hypotheses",
    },
    "ALLRISKY": {
        "for": "Any hypothesis may come into use in technology or policy. So wrong acceptance could always cause harm later.",
        "against": "Some hypotheses seem to have no foreseeable practical use, for example hypotheses about distant galaxies.",
        "read": "Rudner 1953, The Scientist Qua Scientist Makes Value Judgments; Douglas 2009, Science, Policy, and the Value-Free Ideal",
    },
    "PURERESEARCH": {
        "for": "Wrong acceptance of hypotheses in cosmology or pure mathematics would cause no harm. Nothing practical depends on them.",
        "against": "Pure research often finds unexpected uses. Also, wrong acceptance can waste resources or mislead later research.",
        "read": "Hempel 1965, Science and Human Values",
    },
    "INDUCTIVERISK": {
        "for": "The argument from inductive risk: evidence never proves a hypothesis. So the threshold for acceptance must reflect the costs of error.",
        "against": "Scientists may report probabilities and error rates. They can leave value-laden thresholds to policy makers.",
        "read": "Rudner 1953, The Scientist Qua Scientist Makes Value Judgments; Douglas 2000, Inductive Risk and Values in Science",
    },
    "PUREFREE": {
        "for": "If no harm follows from error, there is no non-epistemic cost to weigh. So values have no role in setting the threshold.",
        "against": "Values may still affect the choice of research topics, methods and concepts, even where error does no harm.",
        "read": "Hempel 1965, Science and Human Values; Douglas 2009, Science, Policy, and the Value-Free Ideal",
    },
    "EVERYSOME": {
        "for": "Universal instantiation: if values affect every acceptance and some acceptance exists, they affect some.",
        "against": "The step fails only if no acceptances exist. Those who deny that scientists accept hypotheses hold exactly this.",
        "read": "Jeffrey 1956, Valuation and Acceptance of Scientific Hypotheses",
    },
    "TOXICOLOGY": {
        "for": "In rat studies of dioxin, scientists must classify unclear tissue samples. How they classify them depends on which error they judge worse: underestimating or overestimating harm.",
        "against": "Classification can follow fixed, conventional standards. Regulators, not scientists, can make the value judgments.",
        "read": "Douglas 2000, Inductive Risk and Values in Science",
    },
    "TOXICLADEN": {
        "for": "If the evidence threshold depends on how bad an error is, a non-epistemic value affects acceptance.",
        "against": "The value may affect what regulators do with the hypothesis. It need not affect whether scientists accept it.",
        "read": "Douglas 2000, Inductive Risk and Values in Science",
    },
    "VALUEFREEIDEAL": {
        "for": "If values affect acceptance, science loses its authority as an impartial guide. Wishful thinking can then enter.",
        "against": "The argument from inductive risk shows that values are unavoidable in setting thresholds. Hiding them only makes them less transparent.",
        "read": "Lacey 1999, Is Science Value Free?; Betz 2013, In Defence of the Value Free Ideal",
    },
    # Panpsychism
    "NOEMERGENCE": {
        "for": "The intelligibility argument: liquidity can be derived from molecular motion. But experiential properties cannot be derived from non-experiential ones.",
        "against": "Brute emergence or future physics may explain consciousness from non-conscious things. Life once seemed to need a vital force too. Or basic things may have proto-experiential properties, which are not experiences but give rise to them.",
        "read": "Nagel 1979, Panpsychism; G. Strawson 2006, Realistic Monism; Chalmers 2015, Panpsychism and Panprotopsychism",
    },
    "PANPSYCHISMARGUMENT": {
        "for": "Suppose wholes have no properties beyond what their parts and relations give. We are conscious wholes, so the parts must have experiential properties.",
        "against": "Dualists deny that we are wholly made of fundamental physical things. A soul could be the subject of experience.",
        "read": "Nagel 1979, Panpsychism; G. Strawson 2006, Realistic Monism",
    },
    "MICROCOMBINATION": {
        "for": "Constitutive panpsychism explains macro-experience by micro-experience, as chemistry explains molecules by atoms.",
        "against": "Cosmopsychism says that the universe as a whole is the basic subject. Our minds come from it, not from combined parts.",
        "read": "Goff 2009, Why Panpsychism Doesn't Help Us Explain Consciousness; Chalmers 2017, The Combination Problem for Panpsychism",
    },
    "COMBINATIONPROBLEM": {
        "for": "Take a hundred feelings, each in a separate subject, and shuffle them as much as one likes. No further subject's feeling appears.",
        "against": "Phenomenal bonding or new relations among subjects might unite experiences. Physical relations unite particles into objects in a similar way.",
        "read": "James 1890, The Principles of Psychology; Goff 2009, Why Panpsychism Doesn't Help Us Explain Consciousness",
    },
    # Foundations of mathematics
    "LOGICISM": {
        "for": "Arithmetic seems analytic and applies everywhere. Second-order logic with an abstraction principle for numbers derives the axioms of arithmetic.",
        "against": "The first logicist system was inconsistent. Later systems need axioms of infinity or abstraction that are not clearly logical.",
        "read": "Frege 1884, The Foundations of Arithmetic; Hale & Wright 2001, The Reason's Proper Study",
    },
    "LOGICINFINITY": {
        "for": "Arithmetic proves that every number has a successor. So if logic proves arithmetic, logic proves that infinitely many things exist.",
        "against": "Logic could prove only conditional statements. An example: if an infinity of objects exists, arithmetic holds of them.",
        "read": "Russell 1919, Introduction to Mathematical Philosophy",
    },
    "LOGICNOEXISTENCE": {
        "for": "Logic is topic-neutral and holds in every domain, including small finite ones. So it cannot prove that many things exist.",
        "against": "Abstraction principles may be analytic truths that introduce objects. So logic in a broad sense could prove existence.",
        "read": "Russell 1919, Introduction to Mathematical Philosophy; Boolos 1997, Is Hume's Principle Analytic?",
    },
    "FORMALISM": {
        "for": "Mathematics proceeds by working with symbols according to rules. No further objects are needed to explain proof.",
        "against": "A game about nothing cannot explain why arithmetic applies to counting objects in the world.",
        "read": "Frege 1903, Basic Laws of Arithmetic, Vol. II; Curry 1951, Outlines of a Formalist Philosophy of Mathematics",
    },
    "LOGICNOTGAME": {
        "for": "Laws of logic are literally true and about everything. A game about nothing makes no true statements.",
        "against": "A formalist about logic could treat logical rules as a game too. Then the two views need not conflict.",
        "read": "Frege 1903, Basic Laws of Arithmetic, Vol. II",
    },
    "INTUITIONISM": {
        "for": "People know mathematical objects only by constructing them. So a statement with no construction has no ground for truth.",
        "against": "Classical mathematics uses non-constructive proofs and is consistent. It is indispensable to science, and nearly all mathematicians practise it.",
        "read": "Brouwer 1908, The Unreliability of the Logical Principles",
    },
    "INTUITIONISTLEM": {
        "for": "For unsolved problems, we have neither a proof nor a refutation. An example: whether a pattern appears in the decimal expansion of pi.",
        "against": "Excluded middle is a statement about truth, not proof. So lack of a construction does not refute it.",
        "read": "Dummett 1975, The Philosophical Basis of Intuitionistic Logic",
    },
    "LEM": {
        "for": "Bivalence: every statement is true or false, so 'S or not S' is always true. Classical mathematics uses this law with success.",
        "against": "Vague statements, the semantic paradoxes and future contingents seem to lack a truth value. So the law may fail.",
        "read": "Frege 1879, Begriffsschrift",
    },
    "SETFOUNDATION": {
        "for": "All of ordinary mathematics can be built in set theory. This gives a single foundation for proof.",
        "against": "Category theory and type theory give rival foundations. Also, numbers can be built from sets in different ways. This shows that sets are not their nature.",
        "read": "Maddy 1997, Naturalism in Mathematics",
    },
    "WHICHSETS": {
        "for": "If 2 is a set, it has particular members. So some fact must fix what they are.",
        "against": "Which sets the numbers are could be indeterminate, like the reference of a vague term.",
        "read": "Benacerraf 1965, What Numbers Could Not Be",
    },
    "NOFACT": {
        "for": "The rival reductions of numbers to sets serve arithmetic equally well. Nothing in arithmetic favours one of them.",
        "against": "A practical or conventional choice of one reduction could still make the identification true by stipulation.",
        "read": "Benacerraf 1965, What Numbers Could Not Be",
    },
    "STRUCTURALISM": {
        "for": "What mathematics says about numbers concerns only their relations. So any system with the right structure will do.",
        "against": "Places in a structure seem to be strange objects, and only relations fix their identity. This raises problems with symmetric structures.",
        "read": "Shapiro 1997, Philosophy of Mathematics: Structure and Ontology; Resnik 1997, Mathematics as a Science of Patterns",
    },
    "LOGICNOTSTRUCT": {
        "for": "Logicism treats numbers as definite logical objects, not as mere places. An example is classes of equinumerous concepts.",
        "against": "A neo-logicist could derive arithmetic from logic and hold that the derived thing is only a structure.",
        "read": "Frege 1884, The Foundations of Arithmetic; Hale & Wright 2001, The Reason's Proper Study",
    },
    "FORMALISMNOTRUTH": {
        "for": "Truth needs aboutness. A string of symbols with no subject matter cannot be true of anything.",
        "against": "A formalist can define truth as derivability inside the game. Then mathematical statements are true in that sense.",
        "read": "Frege 1903, Basic Laws of Arithmetic, Vol. II",
    },
    # Philosophical naturalism
    "METHODNATURALISM": {
        "for": "The natural sciences are our most successful ways of knowing. Philosophy has no separate source of knowledge.",
        "against": "Philosophy uses analysis, intuition and logic, which are not methods of any natural science. These methods seem to give knowledge.",
        "read": "Quine 1969, Epistemology Naturalized; Kornblith 2002, Knowledge and Its Place in Nature",
    },
    "NATURALEMPIRICAL": {
        "for": "The methods of the natural sciences are empirical. So a philosophy that uses only them gives only empirical knowledge.",
        "against": "Mathematics and logic are part of natural science, yet they give a priori knowledge. So the step fails.",
        "read": "Quine 1969, Epistemology Naturalized",
    },
    "INTUITIONEVIDENCE": {
        "for": "Philosophers often reject theories that conflict with intuitions about cases. An example is cases of justified true belief without knowledge.",
        "against": "Intuitions may be only judgments or beliefs. Philosophers can argue from premises without treating intuitions as evidence.",
        "read": "Bealer 1998, Intuition and the Autonomy of Philosophy; Cappelen 2012, Philosophy without Intuitions",
    },
    "INTUITIONAPRIORI": {
        "for": "Intuitions are intellectual seemings that present necessary truths. They do not depend on perceptual experience.",
        "against": "Intuitions are ordinary judgments that use the same abilities as empirical knowledge. So the a priori distinction is shallow.",
        "read": "BonJour 1998, In Defense of Pure Reason; Williamson 2007, The Philosophy of Philosophy",
    },
    "VARIATION": {
        "for": "Experimental studies found differences in intuitions about knowledge cases across cultural groups. They also found order effects in trolley cases.",
        "against": "Large cross-cultural replications found that these knowledge intuitions are stable. So the original differences may not be real.",
        "read": "Weinberg, Nichols & Stich 2001, Normativity and Epistemic Intuitions; Machery et al. 2017, Gettier Across Cultures",
    },
    "VARIATIONDEFEATS": {
        "for": "If a judgment changes with the order of presentation, its source does not track truth. So it cannot be evidence.",
        "against": "Irrelevant factors also affect perception, yet perception is evidence. Small effects lower reliability but do not destroy it.",
        "read": "Weinberg 2007, How to Challenge Intuitions Empirically Without Risking Skepticism",
    },
    "PHILAPRIORI": {
        "for": "Philosophical knowledge is knowledge. So if some of it is a priori, some of our knowledge is a priori.",
        "against": "The step is trivially valid. The dispute is about the antecedent.",
        "read": "BonJour 1998, In Defense of Pure Reason; Williamson 2007, The Philosophy of Philosophy",
    },
    "NATMETHOD": {
        "for": "If reality contains only natural facts, only the methods that discover natural facts have anything to find.",
        "against": "Even if only natural things exist, people may discover mathematics, logic and conceptual truths a priori.",
        "read": "Quine 1969, Epistemology Naturalized",
    },
    # Hard problem
    "STRUCTURE": {
        "for": "Physics describes things by their mass, charge and laws. That is, it describes what they do and how they relate.",
        "against": "Physical properties may be categorical and intrinsic, not only structural. This is possible even if physics describes them by their roles.",
        "read": "Russell 1927, The Analysis of Matter; Chalmers 2003, Consciousness and Its Place in Nature",
    },
    "GAPARGUMENT": {
        "for": "Explaining structure and function explains only structure and function. The question of why it is felt remains.",
        "against": "Type-B physicalists accept an epistemic gap but deny a gap in reality. The gap between water and H2O was once epistemic too.",
        "read": "Levine 1983, Materialism and Qualia: The Explanatory Gap; Chalmers 1995, Facing Up to the Problem of Consciousness",
    },
    "CONCEIVEPOSSIBLE": {
        "for": "Two-dimensional semantics shows that conceivability fails to show possibility only because of hidden natures. Without such natures, it does show possibility.",
        "against": "Strong necessities could break the connection. An example is a posteriori necessary identities of mental and physical properties.",
        "read": "Chalmers 2002, Does Conceivability Entail Possibility?; Chalmers 2009, The Two-Dimensional Argument Against Materialism",
    },
    "NOINTRINSICNATURES": {
        "for": "To posit hidden natures that physics cannot detect is speculative. Such a view also faces the combination problem.",
        "against": "Physics describes only structure, and structure needs something to be structured. Consciousness is a natural candidate.",
        "read": "Stoljar 2006, Ignorance and Imagination",
    },
    "METAPROBLEM": {
        "for": "Our reports about consciousness are physical behaviour. Closure suggests that they have complete physical explanations through introspective mechanisms.",
        "against": "A complete physical explanation of the reports may still involve consciousness, if consciousness is physical.",
        "read": "Chalmers 2018, The Meta-Problem of Consciousness",
    },
    "DEBUNKING": {
        "for": "Our judgments would be the same whether or not consciousness exists. So they do not track it, and give no evidence for it.",
        "against": "Acquaintance gives direct justification for belief in consciousness. This does not depend on the causal history of the judgment.",
        "read": "Frankish 2016, Illusionism as a Theory of Consciousness; Chalmers 2018, The Meta-Problem of Consciousness",
    },
    "NOREASONNOQ": {
        "for": "Belief should follow reasons. If no reason supports belief in consciousness, simplicity favours denying it.",
        "against": "The absence of reasons justifies suspending judgment, not believing the negation. A thing can exist without reasons to believe in it.",
        "read": "Frankish 2016, Illusionism as a Theory of Consciousness",
    },
    "PHENOMENALCONCEPTS": {
        "for": "The phenomenal concept strategy: special recognitional concepts of experience are conceptually isolated from physical concepts. This explains the gap.",
        "against": "A physicalist might explain the gap in another way. One example is ignorance of the intrinsic natures that physics leaves out.",
        "read": "Loar 1990, Phenomenal States; Papineau 2002, Thinking about Consciousness",
    },
    "MASTERARGUMENT": {
        "for": "The master argument: suppose zombies with our phenomenal concepts are conceivable. Then physics does not explain the concepts. If not, the concepts do not explain the gap.",
        "against": "Phenomenal concepts can be described in topic-neutral terms. Then they can both explain the gap and be physical.",
        "read": "Chalmers 2007, Phenomenal Concepts and the Explanatory Gap",
    },
    # Which beings are conscious
    "HIGHERORDERTHOUGHT": {
        "for": "Unconscious perception, as in blindsight, shows that a mental state can exist without being conscious. A thought about the state explains the difference.",
        "against": "The theory implies that infants and animals without higher-order thought have no conscious states. This seems false.",
        "read": "Rosenthal 2005, Consciousness and Mind; Carruthers 2000, Phenomenal Consciousness",
    },
    "HOTEXCLUDES": {
        "for": "Newborns and cats seem to lack the concepts to think about their own mental states.",
        "against": "The higher-order thoughts that are needed may be simple and non-conceptual. Newborns and cats could have such thoughts.",
        "read": "Carruthers 1989, Brute Experience; Rosenthal 2005, Consciousness and Mind",
    },
    "NEWBORNS": {
        "for": "The thalamocortical connections that support consciousness in adults work at birth. Also, newborns respond to pain.",
        "against": "Newborn responses may be subcortical reflexes. The markers of adult consciousness develop months later.",
        "read": "Lagercrantz & Changeux 2009, The Emergence of Human Consciousness",
    },
    "CATS": {
        "for": "Cats have cortical and subcortical structures homologous to ours. They show pain behaviour, play and learning.",
        "against": "Behaviour and homology are indirect evidence. The problem of other minds applies to all non-human animals.",
        "read": "Low et al. 2012, The Cambridge Declaration on Consciousness",
    },
    "INSECTS": {
        "for": "The insect central complex combines sensory and motor information into a model of the body in space. The vertebrate midbrain does the same.",
        "against": "Robots can have integrated sensorimotor models without consciousness. So the analogy is weak.",
        "read": "Barron & Klein 2016, What Insects Can Tell Us about the Origins of Consciousness",
    },
    "SMALLBRAINS": {
        "for": "Insect brains have about a million neurons, far fewer than vertebrate brains. This may be too few for the necessary complexity.",
        "against": "Neuron count is a crude measure. Insects show complex learning and dense neural integration.",
        "read": "Adamo 2016, Do Insects Feel Pain?",
    },
    "SMALLNOTCONSCIOUS": {
        "for": "If consciousness needs more neurons than insects have, insects cannot be conscious.",
        "against": "The conditional is valid. The question is whether the antecedent holds.",
        "read": "Adamo 2016, Do Insects Feel Pain?; Barron & Klein 2016, What Insects Can Tell Us about the Origins of Consciousness",
    },
    "PLANTS": {
        "for": "Plants sense light, gravity and damage, and they integrate signals. They show habituation and associative learning.",
        "against": "Sensing and learning can happen without experience, as thermostats and simple networks show. Also, plants lack neurons.",
        "read": "Calvo 2017, What Is It Like to Be a Plant?",
    },
    "NERVOUSSYSTEM": {
        "for": "Every being with good evidence of consciousness has a nervous system. Consciousness depends on specific neural structures.",
        "against": "Functionalism allows consciousness in any substrate with the right organization, including non-neural ones.",
        "read": "Taiz et al. 2019, Plants Neither Possess nor Require Consciousness",
    },
    "AISPEECH": {
        "for": "Language models report experiences fluently. Verbal report is our main evidence for consciousness in humans.",
        "against": "Language models learn to copy human text. So their training, not experience, explains their reports.",
        "read": "Chalmers 2023, Could a Large Language Model Be Conscious?",
    },
    "AIINDICATORS": {
        "for": "Leading scientific theories connect consciousness to recurrent processing or a global workspace. Current models lack these.",
        "against": "The theories are uncertain. Also, some current systems may have functional analogues of these features.",
        "read": "Butlin et al. 2023, Consciousness in Artificial Intelligence; Chalmers 2023, Could a Large Language Model Be Conscious?",
    },
    "PROGRAMDIGITAL": {
        "for": "Present AI systems run on digital hardware. So if one is conscious, a digital computer is conscious by running a program.",
        "against": "Consciousness might come from the specific hardware, not the program. Then the same program on other hardware might not be enough.",
        "read": "Searle 1980, Minds, Brains, and Programs; Chalmers 2023, Could a Large Language Model Be Conscious?",
    },
    "CORTEXEXCLUDES": {
        "for": "Insects, plants and programs have no cortex like ours. So the conditional follows from the premise.",
        "against": "The conditional is valid. The dispute is about whether consciousness needs a cortex.",
        "read": "Key 2016, Why Fish Do Not Feel Pain",
    },
}
