"""Reasons for and against the metaphysics and theology claims."""

REASONS = {
    # Free will
    "LEEWAY": {
        "for": "When people deliberate, they assume that several options are open. Choice shows several paths as available. Conditional analyses say an agent can do otherwise if she would act otherwise after a different choice.",
        "against": "The Consequence Argument: under determinism, every act follows from the distant past and the laws of nature. No one can change these.",
        "read": "van Inwagen 1983, An Essay on Free Will; Lewis 1981, Are We Free to Break the Laws?",
    },
    "SOURCE": {
        "for": "Many acts come from the agent's own reasons and character. Reactive attitudes such as resentment treat agents as the true origin of their acts.",
        "against": "The Basic Argument: to be the true source of an act, an agent must make itself. But this leads to an infinite regress of self-making.",
        "read": "G. Strawson 1994, The Impossibility of Moral Responsibility; Kane 1996, The Significance of Free Will",
    },
    "RESP": {
        "for": "Reactive attitudes such as resentment, gratitude and moral anger are central to human life. No general theory gives good reason to stop having them.",
        "against": "Hard incompatibilism: both determinism and indeterminism remove the control that basic desert needs. So no one deserves blame in the basic sense.",
        "read": "P. F. Strawson 1962, Freedom and Resentment; Pereboom 2001, Living without Free Will",
    },
    "PAP": {
        "for": "Blame seems unfair when an agent could not avoid the act. Excuses such as threats and compulsion work because they remove the other options.",
        "against": "Hidden-controller cases: a controller would force the act if needed, but never steps in. The agent still seems responsible, although she had no alternative.",
        "read": "Frankfurt 1969, Alternate Possibilities and Moral Responsibility; Widerker 1995, Libertarianism and Frankfurt's Attack on the Principle of Alternative Possibilities",
    },
    "NEEDSRC": {
        "for": "Manipulation cases: a scientist puts values into an agent's mind. The agent then does not seem responsible. So responsibility seems to need that the act really comes from the agent.",
        "against": "Rejecting this claim means rejecting the atlas's reading of 'source freedom': our acts come from us in whatever way responsibility needs. On that reading, the claim holds by definition. A critic gives source freedom a thicker sense, such as an origin with no outside causes, and denies that responsibility needs it. Compatibilists say that responsibility needs only that the act comes from the agent's own mechanism that responds to reasons.",
        "read": "Pereboom 2001, Living without Free Will; Fischer & Ravizza 1998, Responsibility and Control",
    },
    "KEEPPAST": {
        "for": "The past is fixed. No one now has any power over events before their birth. So no available act can make the past different.",
        "against": "Multiple-pasts compatibilism: under determinism, if the agent acted otherwise, the past would be slightly different. This harmless ability is all that freedom needs.",
        "read": "van Inwagen 1983, An Essay on Free Will",
    },
    "KEEPLAWS": {
        "for": "Laws of nature mark the limits of what is physically possible. So no agent can act in a way that breaks them.",
        "against": "Local-miracle compatibilism: if an agent did something else, a law would be slightly different. But she does not break any law.",
        "read": "Lewis 1981, Are We Free to Break the Laws?; Beebee & Mele 2002, Humean Compatibilism",
    },
    "CONSEQ": {
        "for": "Under determinism, every act follows from the past and the laws. No one has a choice about these. So no one has a choice about what follows from them.",
        "against": "Rejecting this claim means rejecting the atlas's reading of 'can' in 'could have done otherwise': some available act leads only to worlds where the act does not happen. On that reading, the claim follows from the definitions, with no transfer rule. Conditional analyses read 'can' in another way: the agent would have done otherwise if she had chosen otherwise. On that reading, a fixed past and fixed laws leave this ability in place.",
        "read": "van Inwagen 1983, An Essay on Free Will; Lewis 1981, Are We Free to Break the Laws?",
    },
    "NOULTIMACY": {
        "for": "Suppose every act follows from conditions before the agent existed. Then the agent is not the ultimate origin of the act. Its source lies outside the agent.",
        "against": "Source compatibilists deny that an ultimate source must be an uncaused origin. A self-governing mechanism is source enough, even under determinism.",
        "read": "Kane 1996, The Significance of Free Will; Pereboom 2001, Living without Free Will",
    },
    "SOURCEULT": {
        "for": "Manipulation arguments: a determined agent is no different, in any relevant way, from a manipulated agent. So a real source seems to need that nothing outside the agent fixes the act.",
        "against": "Reasons-responsiveness views place source freedom in how the act comes from the agent's own mechanism. This needs no break in the causal history.",
        "read": "Kane 1996, The Significance of Free Will; Pereboom 2001, Living without Free Will",
    },
    "REASONSRESP": {
        "for": "Ordinary agents change their behaviour when they get good reasons. In most of what they do, they follow incentives, arguments and evidence.",
        "against": "Research on situations and automatic behaviour shows a different picture. Many acts come from factors that agents do not notice. Agents would not count these factors as reasons.",
        "read": "Fischer & Ravizza 1998, Responsibility and Control",
    },
    "SOURCERR": {
        "for": "Responsibility seems to depend on the agent's own mechanism. Does it recognize reasons and respond to some of them? Cases of compulsion and manipulation show this pattern.",
        "against": "Manipulation arguments: a manipulated agent can have a mechanism that responds moderately to reasons. She can see it as her own. Yet she seems not to be the source.",
        "read": "Fischer & Ravizza 1998, Responsibility and Control; Pereboom 2001, Living without Free Will",
    },
    "LUCK": {
        "for": "The rollback case: suppose the world replays many times from the same state. An undetermined act then comes out differently on different replays. Nothing about the agent fixes which outcome comes.",
        "against": "Rejecting this claim means rejecting the atlas's reading of 'source freedom' as two-way control: some available act guarantees the act, and some other act guarantees its absence. On that reading, the claim follows from the definitions. Event-causal libertarians read source freedom in another way: effort can make an undetermined outcome the agent's own without a guarantee. An undetermined hit on a target, if intended, is not mere luck.",
        "read": "van Inwagen 2000, Free Will Remains a Mystery; Mele 2006, Free Will and Luck",
    },
    "GUARANTEE": {
        "for": "Suppose the agent's state leaves it open whether an outcome comes. Then something other than the agent seems to fix it. So control seems to need a guarantee.",
        "against": "Probabilistic control: a marksman controls a hit, although his aim does not guarantee it. So control can be partial and depend on chance.",
        "read": "Mele 2006, Free Will and Luck; Clarke 2003, Libertarian Accounts of Free Will",
    },
    "NATURAL": {
        "for": "Physics finds only causation by events. A substance that starts causal chains without a cause would not fit into the natural world.",
        "against": "Agent-causal views argue that causation by events alone cannot make the agent the source of an act. They hold that agent causation is coherent.",
        "read": "Chisholm 1964, Human Freedom and the Self; O'Connor 2000, Persons and Causes",
    },
    "DETERM": {
        "for": "Classical mechanics and general relativity are deterministic theories. In large brain processes, quantum chance may average out.",
        "against": "Standard quantum mechanics gives only probabilities for measurement outcomes. Even classical mechanics has some indeterministic solutions.",
        "read": "Earman 1986, A Primer on Determinism",
    },
    # God, evil and hiddenness
    "THEISM": {
        "for": "Cosmological, design and moral arguments each point to a source of the world. This source is necessary, intelligent and good. Together the arguments support the existence of God.",
        "against": "The problem of evil counts against a perfect God. The lack of clear evidence also counts against God. A perfect God would make itself more evident.",
        "read": "Swinburne 1979, The Existence of God; Mackie 1982, The Miracle of Theism",
    },
    "EVIL": {
        "for": "Intense suffering, cruelty and torture are clear cases of something bad. Nearly every moral view counts them as bad.",
        "against": "Moral anti-realists deny that objective evil exists at all. Illusionist views say that evil is not real: Christian Science calls it an error of the mind, and some readings of maya call the world of suffering an illusion.",
        "read": "Mackie 1955, Evil and Omnipotence; Mackie 1977, Ethics: Inventing Right and Wrong; Eddy 1875, Science and Health",
    },
    "BESTCREATION": {
        "for": "A perfectly good and omnipotent being does the best it can. So it creates a world that no other feasible world beats.",
        "against": "There may be no best world, because for every world a better one may exist. Then God can create a good world without any fault.",
        "read": "R. M. Adams 1972, Must God Create the Best?; Leibniz 1710, Theodicy",
    },
    "ALLFEASIBLE": {
        "for": "Omnipotence is the power to bring about any possible state of affairs. So it seems that God can create every possible world.",
        "against": "The free will defense: if creatures have libertarian freedom, God does not control what they freely do. So some possible worlds are not feasible for God.",
        "read": "Plantinga 1974, God, Freedom, and Evil; Mackie 1955, Evil and Omnipotence",
    },
    "BETTERNOEVIL": {
        "for": "A world just like ours, but without some cruel act, seems better. Free agents who always choose well involve no contradiction.",
        "against": "Soul-making theodicy: virtues such as courage and compassion need real danger and suffering. So a world without evil may lack great goods.",
        "read": "Mackie 1955, Evil and Omnipotence; Hick 1966, Evil and the God of Love",
    },
    "NOEVILIFBEST": {
        "for": "The inference is valid. Suppose God creates an unbeaten world, and a better world without evil is feasible. Then the created world has no evil.",
        "against": "It rests on the definitions of an unbeaten creation, feasibility and betterness. To reject it, read the terms another way: 'better' as not strict, or 'feasible' as more than God can bring about. Most critics of the logical problem reject a premise instead, mainly that every world is feasible.",
        "read": "Mackie 1955, Evil and Omnipotence (this step is the atlas's reconstruction: Mackie argues that a wholly good being eliminates evil as far as it can, and that an omnipotent being can do anything); Plantinga 1974, God, Freedom, and Evil",
    },
    "INFEASIBLEFREE": {
        "for": "Only logic limits God's power. The only relevant limit for creation seems to be this one. God cannot cause creatures to act freely in a given way.",
        "against": "Other limits are possible: God's nature, goods that cannot be compared, or the lack of a best world. None of these needs libertarian freedom.",
        "read": "Plantinga 1974, God, Freedom, and Evil",
    },
    "GODNONNAT": {
        "for": "God is the creator of the whole natural order. A part of that order cannot create the whole, and it cannot create itself.",
        "against": "Pantheism and some process views say that God is nature. Or they treat the divine as continuous with nature.",
        "read": "Swinburne 1977, The Coherence of Theism; Spinoza 1677, Ethics I",
    },
    "NATONLY": {
        "for": "Science gives natural explanations of more and more things. It has never needed anything non-natural. So parsimony favours naturalism.",
        "against": "Normative, mathematical and conscious facts resist natural explanation. Also, the evolutionary argument against naturalism says naturalism weakens trust in reasoning.",
        "read": "Papineau 1993, Philosophical Naturalism; Plantinga 1993, Warrant and Proper Function",
    },
    "NATEVIL": {
        "for": "Earthquakes, cancer and predation cause great suffering. No human choice causes them.",
        "against": "Few deny it. Some theists say that fallen free creatures cause such evil. Then it is not natural in origin.",
        "read": "Plantinga 1974, God, Freedom, and Evil",
    },
    "NATURALISEVIL": {
        "for": "Suffering from disease is as bad for its victims as suffering from cruelty. How bad something is depends on the harm, not on its source.",
        "against": "Some hold that evil, in the strict sense, needs a wrongful will. A natural event can be bad without being evil.",
        "read": "Swinburne 1998, Providence and the Problem of Evil",
    },
    "GRATUITOUSISEVIL": {
        "for": "Gratuitous evil is a bad thing that no greater good needs. It is evil in the plainest sense.",
        "against": "It rests on the definition: gratuitous evil is evil that no greater good needs. To reject it, read 'gratuitous' as 'without purpose' only, so that a pointless event that harms no one would count. On the atlas's reading, the debate is about whether any gratuitous evil exists.",
        "read": "Rowe 1979, The Problem of Evil and Some Varieties of Atheism",
    },
    "NATFREE": {
        "for": "The free will defense explains moral evil by the freedom of creatures. It covers natural evil only if free creatures cause that evil too.",
        "against": "Natural evil may serve other goods. Stable natural laws let agents predict consequences and act responsibly. This holds even when those laws cause harm.",
        "read": "Plantinga 1974, God, Freedom, and Evil; Swinburne 1998, Providence and the Problem of Evil",
    },
    "NOANGELS": {
        "for": "No evidence shows that free agents other than humans cause earthquakes or disease. Science explains these by natural causes alone.",
        "against": "The defense needs only that fallen angels could possibly cause natural evil. This possibility is logically consistent.",
        "read": "Plantinga 1974, God, Freedom, and Evil",
    },
    "GRATUITOUS": {
        "for": "The fawn case: a fawn burns in a forest fire and suffers for days. No one sees it. No greater good seems to need that suffering.",
        "against": "Skeptical theism: human knowledge is limited. So there is no reason to expect to see the goods that justify such suffering. Theists who accept that God creates the best feasible world conclude that no evil is gratuitous.",
        "read": "Rowe 1979, The Problem of Evil and Some Varieties of Atheism; Wykstra 1984, The Humean Obstacle to Evidential Arguments from Suffering",
    },
    "INSCRUTABLE": {
        "for": "We have looked hard for a good that the fawn's slow death in the fire serves, and found none. Many theists grant that for some evils they cannot name the good that justifies them.",
        "against": "Theodicies say that we do know such goods. Soul-making needs real and sometimes unexplained suffering (Hick 1966). Free choice and stable laws of nature explain the rest (Swinburne 1998).",
        "read": "Rowe 1979, The Problem of Evil and Some Varieties of Atheism; Hick 1966, Evil and the God of Love; Swinburne 1998, Providence and the Problem of Evil",
    },
    "NOSEEUM": {
        "for": "Rowe's inductive step: when a careful search for a good finds none, that is good reason to think that there is none. We infer in this way about many unseen things.",
        "against": "Skeptical theism: we may infer that there is no good only if we would likely see the good if it existed (Wykstra's condition). God's reasons may be beyond us, as a parent's reasons are beyond an infant. The goods we know may not represent all the goods there are (Bergmann 2001).",
        "read": "Rowe 1979, The Problem of Evil and Some Varieties of Atheism; Wykstra 1984, The Humean Obstacle to Evidential Arguments from Suffering; Bergmann 2001, Skeptical Theism and Rowe's New Evidential Argument from Evil",
    },
    "NOGRATUITOUS": {
        "for": "Suppose a better feasible world lacked some evil. Then God would create that world instead. So if God creates an unbeaten world, God allows no gratuitous evil.",
        "against": "No-minimum argument: for any amount of evil that serves a good, slightly less might serve as well. So some gratuitous evil may be unavoidable.",
        "read": "van Inwagen 2006, The Problem of Evil",
    },
    "HIDDEN": {
        "for": "Some people seek God sincerely and resist no evidence, but they still do not believe. Isolated nonbelievers and honest seekers are examples.",
        "against": "Some theists argue that all nonbelief involves some resistance, conscious or not.",
        "read": "Schellenberg 1993, Divine Hiddenness and Human Reason",
    },
    "LOVENOHIDING": {
        "for": "A perfectly loving being always seeks a personal relationship with others. Such a relationship needs belief. So the being would make itself evident to anyone open to it.",
        "against": "Hiddenness may serve goods: room for a free response, moral growth and real seeking. Clear and immediate evidence of God could remove these goods.",
        "read": "Schellenberg 1993, Divine Hiddenness and Human Reason; Howard-Snyder & Moser 2002, Divine Hiddenness: New Essays",
    },
    # Fatalism
    "BIVALENCE": {
        "for": "Classical logic gives simple semantics. 'There will be a sea battle tomorrow' is true just if the battle comes. So it is already true or false now.",
        "against": "The open future view: statements about future contingents are not yet true or false. Or they are all false, since nothing now makes them true.",
        "read": "Aristotle, De Interpretatione 9; Prior 1967, Past, Present and Future",
    },
    "TRUTHFIX": {
        "for": "Suppose the past is fixed, and a past truth is only about the past. Then nobody has power over it. So nobody has power over what it entails.",
        "against": "The soft-fact view: a past truth about a future act is a soft fact. It depends on that act. So it does not share the fixity of the past.",
        "read": "Aristotle, De Interpretatione 9; M. M. Adams 1967, Is the Existence of God a 'Hard' Fact?",
    },
    "PASTTRUTH": {
        "for": "That a statement was true yesterday seems a fact about yesterday. It is like the fact that someone said it then.",
        "against": "The soft-fact view: 'it was true that A will happen' is a soft fact. It depends on what happens later. So it is not only about the past.",
        "read": "M. M. Adams 1967, Is the Existence of God a 'Hard' Fact?",
    },
    "ETERNAL": {
        "for": "The relativity of simultaneity: no present exists that is independent of a frame. So events in the future in one frame are present in another.",
        "against": "Presentists reply with a special, privileged frame. Or they deny that the present must be a physical relation of simultaneity.",
        "read": "Putnam 1967, Time and Physical Geometry; Markosian 2004, A Defense of Presentism",
    },
    "ETERNALBIV": {
        "for": "If future events exist, statements about them have truthmakers. So these statements are already true or false.",
        "against": "In a block universe, truth is tenseless. So 'already true' adds a tensed fact, and the block view itself rejects tensed facts.",
        "read": "Putnam 1967, Time and Physical Geometry; Sider 2001, Four-Dimensionalism",
    },
    "OMNISCIENT": {
        "for": "Omniscience means knowing all truths. If statements about future contingents are true, an omniscient God knows them, from outside time or before they happen.",
        "against": "Open theism: even if statements about future free acts are true or false, they cannot be known. Omniscience covers only what can be known. Open theists who deny that such statements are yet true can keep this claim, since it is conditional on bivalence.",
        "read": "Hasker 1989, God, Time, and Knowledge",
    },
    "FOREFIX": {
        "for": "The foreknowledge argument: God's past belief cannot change and cannot be wrong. So the act that God foresees must happen.",
        "against": "The soft-fact view says God's belief is a soft fact about the future. The timelessness view says God is outside time, so God has no past beliefs.",
        "read": "Pike 1965, Divine Omniscience and Voluntary Action; Zagzebski 1991, The Dilemma of Freedom and Foreknowledge",
    },
    "INTIME": {
        "for": "God acts in history and answers prayer, so God seems to be in time. A God who knew our acts yesterday held beliefs before we act.",
        "against": "The timeless view: God is outside time and sees all times at once in an eternal present. So God has no past beliefs about our acts, and the foreknowledge argument has no past fact to start from.",
        "read": "Boethius c. 524, The Consolation of Philosophy, book V; Stump & Kretzmann 1981, Eternity; Wolterstorff 1975, God Everlasting",
    },
    "PASTBELIEF": {
        "for": "A belief is a mental state. If God held a belief yesterday, that state at a past time seems as fixed as any other past event.",
        "against": "The soft-fact view: 'God believed yesterday that A will happen' entails A. So this fact depends on the future, and it is soft, even though God's belief is in time.",
        "read": "M. M. Adams 1967, Is the Existence of God a 'Hard' Fact?; Plantinga 1986, On Ockham's Way Out; Zagzebski 1991, The Dilemma of Freedom and Foreknowledge",
    },
    "FIXNOLEEWAY": {
        "for": "If no one has any choice about the future, no alternatives are open. So no one could do otherwise.",
        "against": "Conditional analyses of ability: an agent can do otherwise if she would do so after choosing so. This is true even if the future is fixed.",
        "read": "van Inwagen 1983, An Essay on Free Will",
    },
    # Personal identity
    "PSYCH": {
        "for": "Imagine that a prince's memories and character move into a cobbler's body. Most people judge that the prince goes with the psychology.",
        "against": "The fission problem: psychological continuity can branch, but identity cannot. So continuity alone cannot be identity.",
        "read": "Locke 1694, An Essay Concerning Human Understanding; Parfit 1984, Reasons and Persons",
    },
    "FISSION": {
        "for": "Split-brain cases show that one half of the brain can support a mind. So it seems possible, in principle, to transplant each half into a new body.",
        "against": "Some deny that one mind can divide. Others hold that our concepts cannot describe the case.",
        "read": "Parfit 1971, Personal Identity",
    },
    "ONEORIGINAL": {
        "for": "Before the operation, one body, one brain and one stream of thought exist. Counting one person there is the ordinary way to count.",
        "against": "Multiple occupancy: a person is a whole made of temporal parts, joined by continuity. Before fission, two such wholes share their early parts, so two people share one body.",
        "read": "Lewis 1976, Survival and Identity; Perry 1972, Can the Self Divide?",
    },
    "BRANCH": {
        "for": "Each later person is psychologically continuous with the original, just as after a single transplant. If continuity is enough and the original is one person, each later person is the original.",
        "against": "Identity is one-one, so the original cannot be both people. A non-branching clause says continuity is enough only when it does not branch.",
        "read": "Parfit 1971, Personal Identity; Shoemaker 1984, Personal Identity: A Materialist's Account",
    },
    "ONEONE": {
        "for": "Identity is transitive: if A is B and A is C, then B is C. But the two later people are distinct.",
        "against": "Rejecting this claim means rejecting the atlas's reading of 'identical to both' as strict identity with each later person. Identity is one-one, so on that reading the claim follows. On another reading, the original continues as one scattered person whose two parts are the later people. Multiple occupancy does not reject this claim: two people shared the body before fission, and each is identical to one later person.",
        "read": "Lewis 1976, Survival and Identity",
    },
    "FISSIONGOOD": {
        "for": "Double success: one successful transplant is survival. It seems strange that a second successful transplant makes the outcome worse.",
        "against": "Many feel that fission is a kind of death. No future person will be the original, and self-concern is about identity.",
        "read": "Parfit 1971, Personal Identity; Parfit 1984, Reasons and Persons",
    },
    "IDMATTERS": {
        "for": "Only identity keeps what matters: concern for oneself and anticipation seem tied to being the very same person. No one anticipates the experiences of a mere copy. So if fission keeps what matters and the original is one person, that person must be both later people.",
        "against": "The fission argument: what matters is present in fission, but identity is not. So psychological connection, not identity, is what matters.",
        "read": "Parfit 1984, Reasons and Persons; Johnston 1997, Human Concerns without Superlative Selves",
    },
    "SHAREDSTAGES": {
        "for": "Two people can share one body only if they share parts. Before fission, they share no spatial part that the other lacks, so they share temporal parts: the stages before the split.",
        "against": "An endurantist may count by tense: before fission, there will be two people, so 'two' holds of the later count only. On this view, no shared stages are needed.",
        "read": "Lewis 1976, Survival and Identity; Sider 2001, Four-Dimensionalism",
    },
    "BRAIN": {
        "for": "The brain is what keeps memory and character going. In a brain transplant, the person seems to go with the brain, and a copy of the mind in a new brain seems to be a copy only.",
        "against": "The psychological view: what matters is the mind that the brain supports, so a working copy would also be the person. Animalism: the animal can lose its upper brain and live on.",
        "read": "Nagel 1986, The View from Nowhere; McMahan 2002, The Ethics of Killing: Problems at the Margins of Life; Williams 1970, The Self and the Future",
    },
    "BRAINPSY": {
        "for": "If having the same brain is what personal identity consists in, a person with my memory and character but a new brain is not me. So psychological continuity is not enough.",
        "against": "The brain view could say that the same brain is needed only when nothing else carries the mind. Then psychological continuity through the brain is enough after all.",
        "read": "Unger 1990, Identity, Consciousness and Value; McMahan 2002, The Ethics of Killing: Problems at the Margins of Life",
    },
    "ANIMALBRAIN": {
        "for": "The transplant case: if the upper brain moves into another body, the animal stays behind, still breathing. So if we are animals, we do not go with the brain.",
        "against": "An animalist could say that the animal goes where its brain stem goes, or that a removed brain is a small animal. Then animals do go where their brains go.",
        "read": "Olson 1997, The Human Animal: Personal Identity without Psychology",
    },
    "SOULBRAIN": {
        "for": "A soul is not physical, so moving or keeping a brain cannot by itself decide where a soul goes.",
        "against": "A dualist could hold that God, or a law of nature, keeps each soul joined to one brain. Then the soul goes where its brain goes.",
        "read": "Swinburne 1984, Personal Identity: The Dualist Theory",
    },
    "ANIMAL": {
        "for": "The thinking animal argument: a human animal thinks each of our thoughts. If we are not animals, then two thinkers share every thought.",
        "against": "The transplant intuition: if a cerebrum moves into another body, the person goes with it. But the animal stays behind.",
        "read": "Olson 1997, The Human Animal: Personal Identity without Psychology",
    },
    "ANIMALBIO": {
        "for": "Organisms persist by continuing their biological life. An animal in a persistent vegetative state survives, although it lost all psychology.",
        "against": "Cerebrum transplant cases lead some to a different view. The organism goes where its upper brain goes. Then biology and psychology do not separate cleanly.",
        "read": "Olson 1997, The Human Animal: Personal Identity without Psychology",
    },
    "SOUL": {
        "for": "Conceivability arguments: it seems conceivable to survive the total destruction of one's body. This suggests that we are not bodies.",
        "against": "Brain damage changes the mind. Also, soul views do not explain how an immaterial thing can have causal contact with matter.",
        "read": "Descartes 1641, Meditations on First Philosophy; Shoemaker & Swinburne 1984, Personal Identity",
    },
    "SOULNOTPSY": {
        "for": "A soul is a simple substance, so its identity is primitive. It does not depend on memory or character, and a soul can lose these.",
        "against": "The ancient-king case: a soul was once in a king of ancient Greece. It is now in someone with no memories of him. That person seems not to be the king.",
        "read": "Locke 1694, An Essay Concerning Human Understanding; Shoemaker & Swinburne 1984, Personal Identity",
    },
    "SOULNONPHYS": {
        "for": "A soul is immaterial by definition. So if we are souls, the subject of our mental states is non-physical.",
        "against": "A non-physical subject could still have some mental states that depend on the body. So not every mental state needs to be non-physical.",
        "read": "Descartes 1641, Meditations on First Philosophy",
    },
    "ONEKIND": {
        "for": "Animals are material and souls are immaterial. Nothing can be both, because it would have contrary properties.",
        "against": "Hylomorphism: a human is one substance. The soul is its form, and the body is its matter. So both descriptions fit one thing.",
        "read": "Olson 1997, The Human Animal: Personal Identity without Psychology; Oderberg 2005, Hylemorphic Dualism",
    },
    # Death
    "DEATHBAD": {
        "for": "The deprivation account: death takes away the goods that a longer life would contain. So death is bad for its victim.",
        "against": "An ancient argument: while we exist, death is absent. When death is present, we do not exist. So death is nothing to us.",
        "read": "Nagel 1970, Death; Epicurus, Letter to Menoeceus",
    },
    "HARMNEEDSSUBJ": {
        "for": "Harm seems to need someone who is harmed. With no subject, no one's life goes worse.",
        "against": "Betrayal and broken promises seem to harm people who never learn of them. This includes the dead. So the subject need not exist at that time.",
        "read": "Nagel 1970, Death; Feldman 1991, Some Puzzles About the Evil of Death",
    },
    "NOSOULENDS": {
        "for": "Suppose no immaterial part of us survives, and the body and brain stop working. Then nothing remains to be us.",
        "against": "Materialist views of resurrection say God could make the same person live again, without a soul.",
        "read": "van Inwagen 1978, The Possibility of Resurrection",
    },
    "NOSUBJECT": {
        "for": "If death ends existence, no one exists after death to suffer a harm.",
        "against": "The subject exists before death. The harm can be a timeless fact that compares that whole life with a longer one.",
        "read": "Feldman 1991, Some Puzzles About the Evil of Death",
    },
    "SYMMETRY": {
        "for": "The symmetry argument: non-existence before birth and after death are mirror images. So they should have the same value.",
        "against": "Replies about asymmetry: no one could be born much earlier and still be the same person. Also, future goods matter more to us than past ones.",
        "read": "Lucretius, De Rerum Natura III; Nagel 1970, Death",
    },
    "NOPRENATAL": {
        "for": "Almost no one regrets not existing earlier, and such regret seems unreasonable.",
        "against": "Some deprivation theorists accept the symmetry. They say late birth is also a loss of goods, although no one feels it as a loss.",
        "read": "Nagel 1970, Death",
    },
    "SOULSURVIVE": {
        "for": "Suppose we are immaterial souls, and souls do not depend on bodies. Then bodily death does not end our existence.",
        "against": "A soul could depend on its body, or it could stop existing at death. Being immaterial does not alone ensure survival.",
        "read": "Plato, Phaedo 70c-107b",
    },
    "NOSOUL": {
        "for": "Neuroscience finds that every mental function depends on the brain. So an immaterial soul has no role left in explanation.",
        "against": "The unity of consciousness and conceivability arguments still give some reason to think the subject is not material.",
        "read": "Churchland 1984, Matter and Consciousness",
    },
    "MORELIFE": {
        "for": "If death is bad because it removes goods, then each further stretch of good life adds value. This has no upper limit.",
        "against": "The endless-life case: an endless life would use up the categorical desires that give reason to live. So more life is not always good.",
        "read": "Williams 1973, The Makropulos Case; Nagel 1970, Death",
    },
    "TEDIUM": {
        "for": "An endless life would grow tedious: a fixed character must at last use up the projects that give it reason to live. A changing character would no longer be the same person.",
        "against": "Pleasures that can repeat, such as friendship, music and food, do not wear out. A character that changes slowly can still be the same person.",
        "read": "Williams 1973, The Makropulos Case; Fischer 1994, Why Immortality Is Not So Bad",
    },
    # Laws of nature
    "SUMMARYLAWS": {
        "for": "The best-system view: laws are the theorems of the best summary of the world's history. This view avoids mysterious necessary connections.",
        "against": "Summaries cannot explain their instances. A regularity cannot explain why each event fits it, because the events make up the regularity.",
        "read": "Lewis 1983, New Work for a Theory of Universals; Armstrong 1983, What Is a Law of Nature?",
    },
    "SUMMARYCHOICE": {
        "for": "If laws only summarize what happens, our acts are part of what they summarize. If we acted otherwise, the best summary would be different.",
        "against": "Our acts are a tiny part of the whole history. A different act need not change which summary is best.",
        "read": "Beebee & Mele 2002, Humean Compatibilism; Lewis 1981, Are We Free to Break the Laws?",
    },
    "GOVERNING": {
        "for": "Only governing laws explain why the world is regular. On a summary view, the regularity is a cosmic coincidence.",
        "against": "Governing needs a relation of necessitation, and its nature is unclear. The name 'necessitation' does not explain how it forces anything.",
        "read": "Armstrong 1983, What Is a Law of Nature?; Maudlin 2007, The Metaphysics Within Physics",
    },
    "RIVALS": {
        "for": "Summary views deny that laws produce or explain events. Governing views say that they do. So the two views cannot both be true.",
        "against": "Hybrid views say that laws summarize powers that also govern. Or they say that the two ideas answer different questions.",
        "read": "Beebee 2000, The Non-Governing Conception of Laws of Nature",
    },
    "GOVKEEP": {
        "for": "If laws govern, nothing in the world can break them. So no act leads to a world where they fail.",
        "against": "Local-miracle compatibilism: if the agent acted otherwise, a governing law would be slightly different. But the agent breaks no law.",
        "read": "van Inwagen 1983, An Essay on Free Will; Lewis 1981, Are We Free to Break the Laws?",
    },
    # Composition
    "COMPOSITES": {
        "for": "Common sense and science both speak of tables, organisms and molecules. If these do not exist, most ordinary beliefs are false.",
        "against": "The overdetermination argument: atoms arranged like a table do all the causal work. So a table would do no extra causal work.",
        "read": "van Inwagen 1990, Material Beings; Merricks 2001, Objects and Persons",
    },
    "RESTRICTED": {
        "for": "Common sense finds no object made of a nose and the Eiffel Tower. Such sums serve no purpose in any theory.",
        "against": "Universalism: any limit on composition is arbitrary or vague. So every collection of things has a sum.",
        "read": "van Inwagen 1990, Material Beings; Lewis 1986, On the Plurality of Worlds",
    },
    "VAGUECOMP": {
        "for": "A series from scattered particles to a table changes by tiny steps. So any restricted principle of composition has borderline cases.",
        "against": "Some restricted views may give sharp boundaries, even if no one knows them. One example is brutal composition: a sharp line divides the cases, though no principle states it.",
        "read": "Lewis 1986, On the Plurality of Worlds; Sider 2001, Four-Dimensionalism; Markosian 1998, Brutal Composition",
    },
    "NOVAGUE": {
        "for": "Counting sentences use only logical words, and logical words are not vague. So the number of things that exist cannot be vague.",
        "against": "Ontic vagueness: the world itself may contain borderline objects. The word 'composite' may be vague, although logical words are not.",
        "read": "Sider 2001, Four-Dimensionalism; Evans 1978, Can There Be Vague Objects?",
    },
    "ANIMALCOMP": {
        "for": "An animal is made of many cells and particles. So if animals exist, at least one composite object exists.",
        "against": "Few reject it. Some say that 'animal' refers to particles arranged like an animal, not to one composite object.",
        "read": "Olson 1997, The Human Animal: Personal Identity without Psychology; van Inwagen 1990, Material Beings",
    },
    # Vagueness
    "GENBIV": {
        "for": "Classical logic gives simple semantics that are well tested. Every change to it costs principles that we use in reasoning.",
        "against": "Borderline cases: 'this man is bald' seems neither true nor false for a borderline case. Supervaluationism models this gap.",
        "read": "Williamson 1994, Vagueness; Fine 1975, Vagueness, Truth and Logic",
    },
    "BIVSHARP": {
        "for": "Suppose each statement 'n grains make a heap' is true or false. The series starts true at a large heap and ends false at 0 grains. So for some number n, 'n grains make a heap' is false and 'n + 1 grains make a heap' is true. Lean proves this least-number step.",
        "against": "Few reject this step: it is a theorem of classical logic. A view that keeps bivalence yet denies a true cutoff number gives up classical reasoning about numbers. Supervaluationism gives up bivalence instead.",
        "read": "Williamson 1994, Vagueness",
    },
    "INSTANCECUTOFF": {
        "for": "Suppose one statement 'n grains are no heap and n + 1 grains are a heap' is true. Then the general statement 'some number is the cutoff' is true too: a true instance makes the general statement true.",
        "against": "Few reject it; the main theories of vagueness keep it. The disputed step is the converse. Supervaluationism makes 'some number is the cutoff' true while no single instance is true.",
        "read": "Keefe 2000, Theories of Vagueness",
    },
    "NOCUTOFF": {
        "for": "No use of 'heap' fixes one number as the cutoff. Each way of making 'heap' sharp puts the cutoff at a different number. So no single statement 'this number is the cutoff' is true.",
        "against": "Epistemicism: with bivalence, some single number is the cutoff. We cannot know which number, since our use of 'heap' leaves no margin for error.",
        "read": "Fine 1975, Vagueness, Truth and Logic; Williamson 1994, Vagueness",
    },
    "TOLERANCE": {
        "for": "Vague words are tolerant. No competent speaker counts a single grain as the difference between a heap and a non-heap. This is the tolerance premise of the sorites.",
        "against": "Take tolerance, a heap of ten thousand grains and the fact that 0 grains are no heap. Repeated steps then lead to a contradiction: the sorites paradox. Epistemicism and supervaluationism call the premise false; degree theory calls it nearly true, not fully true.",
        "read": "Wright 1975, On the Coherence of Vague Predicates",
    },
    "HEAPS": {
        "for": "Ordinary language and perception show heaps of sand and grain everywhere.",
        "against": "Nihilism about vague objects: the sorites shows that nothing fits vague predicates such as 'heap'.",
        "read": "Unger 1979, There Are No Ordinary Things",
    },
    "GENBIVFUT": {
        "for": "General bivalence says that every meaningful statement is true or false. Statements about future contingents are meaningful.",
        "against": "Open future views say that statements about undetermined future events are meaningful, but not yet true or false.",
        "read": "Aristotle, De Interpretatione 9",
    },
    "GAPSHARP": {
        "for": "Suppose 'clear heap' is sharp. Then a gap of borderline cases only moves the sharp line. The line now lies between clear and borderline cases.",
        "against": "Higher-order vagueness: 'borderline' is itself vague. Gap theories can accept a hierarchy of borderline cases with no sharp line.",
        "read": "Williamson 1994, Vagueness; Keefe 2000, Theories of Vagueness",
    },
    "HIGHERORDER": {
        "for": "No one can find the last clear case of a heap. Competent judges also disagree at the edge of the borderline region.",
        "against": "Epistemicism: a sharp boundary exists. Our ignorance of it explains why it does not seem sharp.",
        "read": "Williamson 1994, Vagueness; Keefe 2000, Theories of Vagueness",
    },
    # Fine-tuning
    "FINETUNED": {
        "for": "Small changes in constants, such as the cosmological constant or the strong force, would make life impossible. Stars and chemistry would also be impossible.",
        "against": "Probability may not apply to constants with infinite ranges. Also, other forms of life might be possible with different values.",
        "read": "Barnes 2012, The Fine-Tuning of the Universe for Intelligent Life; Rees 1999, Just Six Numbers",
    },
    "EXPLAIN": {
        "for": "By chance, a universe that allows life is very improbable. Improbable coincidences need explanation. A royal flush in every hand of cards would need one too.",
        "against": "Observation selection effect: observers can only find a universe that allows life. So finding one needs no further explanation. Or the constants are a brute fact: every explanation stops somewhere. Also, a multiverse may not explain why this universe is fine-tuned (the inverse gambler's fallacy).",
        "read": "Leslie 1989, Universes; Hacking 1987, The Inverse Gambler's Fallacy; White 2000, Fine-Tuning and Multiple Universes; Sober 2003, The Design Argument",
    },
    "NOMULTIVERSE": {
        "for": "No direct evidence of other universes exists. Positing countless unobservable universes is costly by Ockham's razor.",
        "against": "Inflationary cosmology and string theory each predict many universes with different constants.",
        "read": "Ellis 2011, Does the Multiverse Really Exist?; Carr 2007, Universe or Multiverse?",
    },
    "DESIGNGOD": {
        "for": "A designer of the whole universe would be very powerful and intelligent. Simplicity favours one unlimited designer over many limited ones.",
        "against": "The design argument shows at most that some designer exists. The designer could be many, finite, imperfect or not divine.",
        "read": "Hume 1779, Dialogues Concerning Natural Religion",
    },
    # Causation
    "PRODUCTION": {
        "for": "On a generative view, a cause is what brings its effect about. If one cause already brings the effect about in full, another cause can bring it about only by being enough on its own.",
        "against": "Taken in general, the claim fails for partial causes: a spark causes a fire, but it is not enough without oxygen. Difference-making views count both the mental and the physical cause, each at its own level. On Hall's production concept, both of two overdetermining causes produce the effect.",
        "read": "Kim 1998, Mind in a Physical World; Hall 2004, Two Concepts of Causation",
    },
    "DIFFMAKING": {
        "for": "Scientists test causes by changing one factor and keeping others the same. A cause is what makes a difference in such tests, even when a backup would act without it.",
        "against": "The process theory: causation is a physical link between events. Some causes make no difference (two causes that are each enough), and some differences come with no link (an absence that 'causes' a death).",
        "read": "Woodward 2003, Making Things Happen; Lewis 2000, Causation as Influence; Dowe 2000, Physical Causation",
    },
    "SIMPLEDEP": {
        "for": "The simple counterfactual analysis: c causes e when e would not have happened without c. It fits many ordinary cases.",
        "against": "Preemption cases: a backup assassin would kill the victim if the first one failed. So the first shot makes no simple difference, but it causes the death.",
        "read": "Hume 1748, An Enquiry Concerning Human Understanding; Lewis 1973, Causation",
    },
    "SIMPLEISDIFF": {
        "for": "Simple dependence is difference-making with no other fact kept the same. So if causation is simple dependence, every cause makes a difference.",
        "against": "This follows from what the two terms mean. Rejecting it means reading 'difference-making' so that it does not include simple dependence.",
        "read": "Woodward 2003, Making Things Happen",
    },
    "TRANSFER": {
        "for": "Physics describes causes as exchanges of energy and momentum. A collision passes a conserved quantity from one ball to another, and this explains why one event brings about the other.",
        "against": "Causation by absence: not watering a plant causes its death, but nothing passes from the absence to the plant. And in mental and social causation, no conserved quantity is clearly passed.",
        "read": "Salmon 1984, Scientific Explanation and the Causal Structure of the World; Dowe 2000, Physical Causation",
    },
    "PROCESSNOTDIFF": {
        "for": "Transfer and difference-making come apart. Two causes that are each enough both pass energy, but neither makes a difference. A cause by absence makes a difference, but passes nothing.",
        "against": "A hybrid view: causation is transfer in physics and difference-making in general, or 'causation' has two concepts, production and dependence.",
        "read": "Dowe 2000, Physical Causation; Hall 2004, Two Concepts of Causation",
    },
    "NOCOMPETE": {
        "for": "Proportionality: a mental cause and its physical base each make a difference, relative to different contrasts. So both are causes, and they do not compete.",
        "against": "Exclusion reasoning: if the physical cause alone is enough, a second cause adds nothing. So the higher-level cause does no extra work.",
        "read": "List & Menzies 2009, Nonreductive Physicalism and the Limits of the Exclusion Principle; Yablo 1992, Mental Causation",
    },
    "PREEMPTION": {
        "for": "Backup cases: one rock breaks the bottle, and a second rock would break it anyway. So the first throw makes no difference, but it causes the break.",
        "against": "Fine-grained events: without the first throw, the bottle would break later or in a different way. So the first throw does make a difference.",
        "read": "Hall 2004, Two Concepts of Causation; Lewis 2000, Causation as Influence",
    },
    "PREEMPTFAIL": {
        "for": "A preempting cause is a cause, but it makes no difference. So making a difference is not necessary for causation.",
        "against": "Rejecting this claim means rejecting the atlas's reading of 'simple counterfactual dependence': the effect would not have happened without the cause. The claim follows from that definition. Interventionist and influence analyses keep difference-making in a richer sense. They hold some facts fixed, or count a difference to how and when the effect happens. On these readings, a preempting cause does make a difference, and they reject simple dependence instead.",
        "read": "Hall 2004, Two Concepts of Causation; Paul & Hall 2013, Causation: A User's Guide",
    },
    # Persistence
    "CHANGE": {
        "for": "A poker is hot, then cold. A person sits, then stands. Experience shows one object with different intrinsic properties.",
        "against": "Perdurantism: different temporal parts have the properties. The whole object changes only in a derived sense.",
        "read": "Lewis 1986, On the Plurality of Worlds; Haslanger 1989, Endurance and Temporary Intrinsics",
    },
    "TEMPINTR": {
        "for": "The problem of temporary intrinsics: shape is not a relation to times. So shapes that cannot hold together need distinct parts, or only one time can be real.",
        "against": "Relationalism: a shape is a relation to a time, so an object is bent-at-one-time and straight-at-another. Adverbialism about temporary intrinsics: an object has a shape in a time-relative way. Neither needs temporal parts or presentism.",
        "read": "Lewis 1986, On the Plurality of Worlds; Johnston 1987, Is There a Problem about Persistence?",
    },
    "PRESENTNOTETERNAL": {
        "for": "If only present things exist, future things do not exist. So they are not as real as present things.",
        "against": "This is close to a definition, and few reject it. Some argue that 'as real as' has no clear meaning, so the debate is only about words.",
        "read": "Markosian 2004, A Defense of Presentism",
    },
    "ENDURANCE": {
        "for": "Common sense treats a person as wholly present at each moment. A person is not a mere slice of a four-dimensional worm.",
        "against": "Relativity and the problem of temporary intrinsics favour four-dimensional objects with temporal parts.",
        "read": "Sider 2001, Four-Dimensionalism; Merricks 1994, Endurance and Indiscernibility",
    },
    "OCCUPANCY": {
        "for": "Two later people cannot both be one enduring thing. Two temporal worms that share early stages make the case consistent.",
        "against": "Stage theory, or counting by tense, may describe fission without overlapping worms.",
        "read": "Lewis 1976, Survival and Identity",
    },
    "GENUINECHANGE": {
        "for": "Change means that something was one way and is now another way. If different things have the properties, there is difference, not change.",
        "against": "Perdurantism: change is a difference between later and earlier temporal parts of one worm. In the same way, a road changes along its length.",
        "read": "Haslanger 1989, Endurance and Temporary Intrinsics; Lewis 1986, On the Plurality of Worlds",
    },
    "PARTSCHANGE": {
        "for": "On perdurance, the poker is hot by having a hot part. It is cold by having a cold part. So the parts have the properties, not the poker.",
        "against": "The whole has a property at a time through a part that has it. Perdurantists say that this is still real change.",
        "read": "Thomson 1983, Parthood and Identity Across Time; Haslanger 1989, Endurance and Temporary Intrinsics",
    },
    # Possible worlds
    "POSSWORLDS": {
        "for": "Possible-worlds semantics gives clear truth conditions for modal logic, counterfactuals and content. No rival theory does as much work.",
        "against": "Modalism takes modal operators as primitive. Fictionalism treats worlds as useful fictions. Both use talk of worlds without belief in worlds.",
        "read": "Lewis 1986, On the Plurality of Worlds; Kripke 1963, Semantical Considerations on Modal Logic",
    },
    "ERSATZFAIL": {
        "for": "Ersatz worlds need modal primitives such as consistency. Or they cannot represent alien properties. Either way, they cannot reduce modality.",
        "against": "Ersatzists accept primitive modality as a small cost. Worlds as propositions or states of affairs still do most modal work.",
        "read": "Lewis 1986, On the Plurality of Worlds; Stalnaker 1976, Possible Worlds",
    },
    "CONCRETEWORLDS": {
        "for": "Modal realism reduces modality to non-modal facts about concrete universes. This gives a large theoretical gain.",
        "against": "The incredulous stare: infinitely many concrete universes, some with talking donkeys, strongly conflict with common sense.",
        "read": "Lewis 1986, On the Plurality of Worlds; Stalnaker 1976, Possible Worlds",
    },
    "MRMULTIVERSE": {
        "for": "Modal realism says that many concrete universes exist besides ours, with every possible set of physical constants. That seems to be a physical multiverse with different constants.",
        "against": "Modal realist worlds have no causal or spatiotemporal contact with each other. So they differ from a physical multiverse that might explain fine-tuning.",
        "read": "Lewis 1986, On the Plurality of Worlds",
    },
    "WORLDBOUND": {
        "for": "If worlds are concrete and do not overlap, no individual is in two worlds. So modal facts about an individual concern similar counterparts.",
        "against": "Transworld overlap: an individual might be part of several worlds, just as a road passes through several towns.",
        "read": "Lewis 1968, Counterpart Theory and Quantified Modal Logic; Lewis 1986, On the Plurality of Worlds",
    },
    "COUNTERPARTNOTSELF": {
        "for": "The losing-candidate objection: a candidate who lost cares that he himself could have won. He does not care whether someone like him wins elsewhere.",
        "against": "Counterpart theory: a counterpart's win is exactly what makes it true that the candidate himself could have won.",
        "read": "Kripke 1980, Naming and Necessity; Lewis 1986, On the Plurality of Worlds",
    },
    "DERE": {
        "for": "Ordinary modal talk is about individuals themselves. 'That candidate could have won' gives a possibility to the person, not to a description.",
        "against": "Deflationists hold that de re modality depends on the description that picks out the individual.",
        "read": "Kripke 1980, Naming and Necessity",
    },
    # The reality of time
    "TIMEREAL": {
        "for": "Experience, causation and physics all involve time. To deny time seems self-defeating, since reasoning itself takes time.",
        "against": "The A-series argument: real time needs A-properties, and A-properties lead to contradiction. So time is unreal.",
        "read": "McTaggart 1908, The Unreality of Time",
    },
    "NEEDSA": {
        "for": "Without past, present and future, B-relations hold forever, so nothing really changes. Time without change is not time.",
        "against": "B-theory: change is having different properties at different times. B-relations alone give that.",
        "read": "McTaggart 1908, The Unreality of Time; Mellor 1998, Real Time II",
    },
    "ACONTRA": {
        "for": "McTaggart's argument: objective A-properties would give events incompatible features. B-theorists add that physics needs no objective present: relativity gives no single present for all observers.",
        "against": "Experience seems to show time passing, and the present seems special. A-theorists hold that being present is an objective feature of events.",
        "read": "McTaggart 1908, The Unreality of Time; Mellor 1998, Real Time II; Prior 1967, Past, Present and Future",
    },
    "MCTAGGART": {
        "for": "Every event is past, present and future, but these properties cannot all hold together. Attempts to fix this with tenses lead to an infinite regress.",
        "against": "No event is past, present and future at once. It is future, then present, then past. The regress does no harm. Many B-theorists also reject the argument: they deny A-properties for other reasons.",
        "read": "McTaggart 1908, The Unreality of Time; Dummett 1960, A Defense of McTaggart's Proof of the Unreality of Time; Mellor 1998, Real Time II",
    },
    "NOINCOMPAT": {
        "for": "Incompatible properties are properties that nothing has together. So no event has incompatible A-properties.",
        "against": "Rejecting this claim means rejecting the atlas's reading of 'incompatible' as 'never had together'. The claim follows from that definition. A dialetheist might hold that some contradictions are true.",
        "read": "McTaggart 1908, The Unreality of Time; Dummett 1960, A Defense of McTaggart's Proof of the Unreality of Time",
    },
    "BETERNAL": {
        "for": "If no time is objectively present, nothing marks one time as more real than others. So all times are equally real.",
        "against": "Some views give times a different status without an objective present. One is Tooley's growing block, on which the present is only relative to a time. Another is a branching future.",
        "read": "Sider 2001, Four-Dimensionalism; Tooley 1997, Time, Tense, and Causation",
    },
    "APRESENT": {
        "for": "Most A-theories with an objective present connect it to what exists. Presentism and the growing block do this.",
        "against": "The moving spotlight theory: all times exist equally. But one time has the objective property of being present.",
        "read": "Skow 2015, Objective Becoming; Cameron 2015, The Moving Present and Ourselves; Sullivan 2012, The Minimal A-Theory",
    },
    "RELIEFPAST": {
        "for": "Relief after a headache is natural. 'Thank goodness that's over' seems to express a rational attitude to the fact that the pain is past.",
        "against": "Some argue that the relief is only a bias toward the future. Reason does not support this bias.",
        "read": "Prior 1959, Thank Goodness That's Over",
    },
    "THANKGOODNESS": {
        "for": "'Thank goodness that's over' is not thanks that the pain is earlier than the words. Only the tensed fact that the pain is past explains the relief.",
        "against": "Tenseless theories explain the relief by a tensed belief. The truth conditions of that belief are tenseless facts about dates.",
        "read": "Prior 1959, Thank Goodness That's Over; Mellor 1998, Real Time II",
    },
    # Middle knowledge
    "MIDDLEKNOW": {
        "for": "Middle knowledge explains how God can plan a world of creatures with libertarian freedom. God can do so without fixing their choices.",
        "against": "The grounding objection: before creation, nothing seems to make counterfactuals of freedom true.",
        "read": "Flint 1998, Divine Providence: The Molinist Account; R. M. Adams 1977, Middle Knowledge and the Problem of Evil",
    },
    "MKCCF": {
        "for": "Middle knowledge is knowledge of what free creatures would do in each circumstance. Knowledge needs truth.",
        "against": "God might know only the probabilities of free choices. That needs no true counterfactuals of freedom.",
        "read": "Flint 1998, Divine Providence: The Molinist Account",
    },
    "TRANSWORLD": {
        "for": "It seems possible that every creaturely essence would go wrong at least once. This would hold in any world God could create.",
        "against": "Nothing ensures that every possible person would do wrong somewhere. The defense needs only its possibility. Molinists such as Flint keep middle knowledge without it.",
        "read": "Plantinga 1974, The Nature of Necessity; Plantinga 1974, God, Freedom, and Evil",
    },
    "TWCCF": {
        "for": "Transworld depravity says what each creature would freely do if God placed it in some situation. Such statements are counterfactuals of creaturely freedom, so if it holds, some of them are true.",
        "against": "An open theist could read depravity as a tendency: every creature would probably go wrong. That needs no true counterfactuals of freedom.",
        "read": "Plantinga 1974, The Nature of Necessity; Hasker 1989, God, Time, and Knowledge",
    },
    "CCFINFEAS": {
        "for": "Suppose a creature would freely do wrong in some situation. Then God cannot make a world where it freely does right there. If it would freely do right, God cannot make the world where it freely does wrong.",
        "against": "Few reject the step, given libertarian freedom. If God could cause a free choice, every world would be feasible, but then the choice would not be free in the libertarian sense.",
        "read": "Plantinga 1974, God, Freedom, and Evil; Flint 1998, Divine Providence: The Molinist Account",
    },
    "TWDNOGOOD": {
        "for": "Transworld depravity says that in every world God could make, some creature freely goes wrong. So every such world has moral evil.",
        "against": "Few reject the step, because it follows from what transworld depravity means. Critics reject transworld depravity itself.",
        "read": "Plantinga 1974, The Nature of Necessity; Plantinga 1974, God, Freedom, and Evil",
    },
    "GOODFEASIBLE": {
        "for": "Free creatures who always choose the good involve no contradiction. So an omnipotent God, it seems, could make such creatures.",
        "against": "The free will defense: what free creatures would do is not up to God. Possibly, every creature God could make would go wrong at least once.",
        "read": "Mackie 1955, Evil and Omnipotence; Plantinga 1974, God, Freedom, and Evil",
    },
    "GROUNDING": {
        "for": "The truthmaker principle: every truth is true because of something that exists. So contingent counterfactuals need something to make them true.",
        "against": "Defenders reply that counterfactuals need no ground beyond themselves. On presentism, tensed truths also need none.",
        "read": "R. M. Adams 1977, Middle Knowledge and the Problem of Evil; Hasker 1989, God, Time, and Knowledge",
    },
    "NOGROUNDS": {
        "for": "Libertarian freedom means that nothing fixes what a creature would do. So neither its character nor God's will can ground the counterfactual.",
        "against": "Defenders say that the creature's hypothetical free choice grounds the counterfactual. They add that the objection uses a truthmaker principle that is too strong.",
        "read": "R. M. Adams 1977, Middle Knowledge and the Problem of Evil; Flint 1998, Divine Providence: The Molinist Account",
    },
    "HARDCCF": {
        "for": "True counterfactuals of freedom are true before creation. They do not depend on anything that creatures do later.",
        "against": "Defenders hold that these counterfactuals are soft facts, because what the creature would do makes them true.",
        "read": "Hasker 1989, God, Time, and Knowledge",
    },
    "HARDCCFFIX": {
        "for": "Suppose a counterfactual that entails the act is a hard fact, and the past is fixed. Then no one can act otherwise. This matches the foreknowledge argument.",
        "against": "Agents may have counterfactual power over such facts. If they acted otherwise, a different counterfactual would be true.",
        "read": "Hasker 1989, God, Time, and Knowledge; Flint 1998, Divine Providence: The Molinist Account",
    },
    # Properties
    "ONEOVERMANY": {
        "for": "Two red balls are alike. This likeness seems to need an explanation in what they have. It does not seem a brute fact.",
        "against": "Ostrich nominalism: 'a is red' is true just because a is red. Nothing further is needed to explain it.",
        "read": "Armstrong 1978, Universals and Scientific Realism; Devitt 1980, 'Ostrich Nominalism' or 'Mirage Realism'?",
    },
    "PROPKINDS": {
        "for": "The three options cover the standard theories: repeatable universals, particular tropes, or classes of particulars.",
        "against": "Other options exist. Properties may be functions from worlds to extensions, primitive powers, or just meanings of predicates.",
        "read": "Armstrong 1989, Universals: An Opinionated Introduction; Lewis 1983, New Work for a Theory of Universals",
    },
    "INSTRELATION": {
        "for": "A universal and its instance are distinct. When two distinct things join in a fact, some relation seems to join them.",
        "against": "The non-relational tie: instantiation is a primitive nexus, not a relation. So it starts no regress.",
        "read": "Armstrong 1989, Universals: An Opinionated Introduction; Armstrong 1997, A World of States of Affairs",
    },
    "INSTREGRESS": {
        "for": "If instantiation is a universal, a further instantiation must relate it to its relata. This goes on without end. So no relation can do the job.",
        "against": "The regress may be harmless. Each step is a further fact that the first fact entails. It is not something that explains the first fact.",
        "read": "Bradley 1893, Appearance and Reality; Vallicella 2002, Relations, Monism, and the Vindication of Bradley's Regress",
    },
    "TROPELIKENESS": {
        "for": "Tropes are particulars, so two red tropes share no universal. Their likeness can only be a basic fact about them.",
        "against": "Some trope theorists explain likeness by the natures of the tropes. Critics say that this brings universals back.",
        "read": "Williams 1953, On the Elements of Being; Campbell 1990, Abstract Particulars",
    },
    "CLASSLIKENESS": {
        "for": "Class nominalism cannot tell natural classes from artificial ones. Primitive resemblance among the members marks the difference.",
        "against": "Natural classes may be primitive. Some classes are just natural, and nothing further makes them so.",
        "read": "Rodriguez-Pereyra 2002, Resemblance Nominalism; Lewis 1983, New Work for a Theory of Universals",
    },
    "RESEMBLANCEREGRESS": {
        "for": "Resemblance holds between many pairs. So it is one thing that many things have, and that is exactly what a universal is.",
        "against": "Resemblance nominalism replies that resemblances resemble each other. It says that this regress is harmless.",
        "read": "Russell 1912, The Problems of Philosophy; Rodriguez-Pereyra 2002, Resemblance Nominalism",
    },
    "COEXTENSION": {
        "for": "The standard example is this. Perhaps all creatures with a heart have a kidney, and all with a kidney have a heart. Yet having a heart is not having a kidney.",
        "against": "Few reject it. Some note that biology has exceptions, but other coextensive pairs are easy to find.",
        "read": "Quine 1951, Two Dogmas of Empiricism; Lewis 1986, On the Plurality of Worlds",
    },
    "CLASSPOSSIBLE": {
        "for": "Distinct properties must be distinct classes. But coextensive properties have the same actual members. So the classes must include possible members.",
        "against": "Class nominalists can use ersatz possible things. Or they can deny that coextensive properties are distinct.",
        "read": "Lewis 1986, On the Plurality of Worlds",
    },
    "ACTUALISM": {
        "for": "Common sense says that there are no talking donkeys. Whatever exists, actually exists.",
        "against": "Modal realism: 'actual' is indexical, like 'here'. So merely possible things exist, but not in our world.",
        "read": "R. M. Adams 1974, Theories of Actuality; Plantinga 1976, Actualism and Possible Worlds",
    },
    # Universals
    "UNIVERSALS": {
        "for": "One over many: many things share the same charge or mass. One property that they all share best explains this sameness.",
        "against": "Nominalism: a universal that is wholly present in many places is strange. Resemblance or tropes can do the same work.",
        "read": "Plato, Republic V-VII; Armstrong 1978, Universals and Scientific Realism",
    },
    "UNINSTANTIATED": {
        "for": "We know of perfect equality, although no two sticks are perfectly equal. Also, some laws may concern properties that nothing has.",
        "against": "Immanent realism: only instantiated universals exist. Talk of uninstantiated ones is about concepts or possible universals.",
        "read": "Plato, Phaedo 74a-c; Tooley 1977, The Nature of Laws",
    },
    "NOWHERE": {
        "for": "A universal with no instances has no instance to be located in. So it is in no place and at no time.",
        "against": "An uninstantiated universal might be a mere possibility. It need not be a real thing outside space and time.",
        "read": "Armstrong 1978, Universals and Scientific Realism",
    },
    "IMMANENTLOCATION": {
        "for": "Immanent universals exist only in their instances, and each instance has the whole universal. So the universal is wholly in many places.",
        "against": "Some immanent realists treat universals as non-spatial parts of states of affairs. Then the talk of location is loose.",
        "read": "Armstrong 1978, Universals and Scientific Realism; Armstrong 1989, Universals: An Opinionated Introduction",
    },
    "NOMULTILOCATION": {
        "for": "A thing wholly in two places would be at a distance from itself. This seems absurd.",
        "against": "Multilocation is coherent for universals. Universals belong to a different category from particulars.",
        "read": "Lewis 1986, On the Plurality of Worlds",
    },
    "ABSTRACTNONNATURAL": {
        "for": "Naturalism counts as natural only what is in space and time. Transcendent universals are outside both.",
        "against": "Some naturalists accept abstract objects such as numbers, because science quantifies over them.",
        "read": "Armstrong 1978, Universals and Scientific Realism; Armstrong 1989, Universals: An Opinionated Introduction",
    },
    "SELFPREDICATION": {
        "for": "If largeness makes large things large, it seems large itself, even perfectly large. Some ancient dialogues speak of the forms in this way.",
        "against": "The distributive reading: 'largeness is large' means that whatever has largeness is large. It does not say that largeness itself is large.",
        "read": "Plato, Parmenides 132a; Vlastos 1954, The Third Man Argument in the Parmenides",
    },
    "THIRDMAN": {
        "for": "Suppose largeness is large. Then largeness and the large things form a new group of large things. One over many then gives a further universal, without end.",
        "against": "Reject self-predication or non-identity. A universal is not one of the things it is over. Then no new group of large things appears.",
        "read": "Plato, Parmenides 132a-b; Vlastos 1954, The Third Man Argument in the Parmenides",
    },
    # Sufficient reason
    "PSR": {
        "for": "Science and philosophy always look for reasons. Without the principle, the place where explanation stops is arbitrary.",
        "against": "The modal collapse argument: the principle, together with explanations that necessitate, makes every truth necessary.",
        "read": "Della Rocca 2010, PSR; Pruss 2006, The Principle of Sufficient Reason",
    },
    "CONTINGENCY": {
        "for": "It seems possible that nothing existed, or that the world had other things. Conceivability and physics both suggest that some facts are contingent.",
        "against": "Necessitarianism: every fact is necessary, so modal collapse is no objection.",
        "read": "Della Rocca 2010, PSR",
    },
    "NECESSITATION": {
        "for": "An explanation that leaves the fact open seems not to explain it. It does not say why the fact holds and not its alternative.",
        "against": "Probabilistic and contrastive explanation: chance events and free acts get real explanations without necessitation.",
        "read": "Pruss 2006, The Principle of Sufficient Reason; van Inwagen 1983, An Essay on Free Will",
    },
    "MODALCOLLAPSE": {
        "for": "Take the conjunction of all contingent facts. A necessary explanation makes it necessary. A contingent explanation would have to explain itself.",
        "against": "Reject explanation that necessitates. Then a necessary being can explain contingent facts without making them necessary.",
        "read": "van Inwagen 1983, An Essay on Free Will; Pruss 2006, The Principle of Sufficient Reason",
    },
    "COSMOLOGICAL": {
        "for": "The conjunction of contingent facts needs an explanation outside itself. Only a necessary being can give it.",
        "against": "If each contingent thing has an explanation in another, that may explain the whole. Or the whole may have no explanation at all.",
        "read": "Leibniz 1714, Monadology; Clarke 1705, A Demonstration of the Being and Attributes of God",
    },
    "NONECESSARYBEING": {
        "for": "Whatever we can conceive as existing, we can also conceive as not existing. So no being exists necessarily.",
        "against": "Some argue that a necessary concrete being is coherent. Conceivability is a poor guide to metaphysical possibility.",
        "read": "Hume 1779, Dialogues Concerning Natural Religion",
    },
    "CHANCE": {
        "for": "Quantum mechanics gives only probabilities for many measurement outcomes, such as when a radioactive atom decays. On standard readings, nothing earlier fixes which outcome happens.",
        "against": "Deterministic readings deny irreducible chance. In Bohmian mechanics hidden positions fix the outcome; on the many-worlds view every outcome happens.",
        "read": "Born 1926, Zur Quantenmechanik der Stoßvorgänge; Albert 1992, Quantum Mechanics and Experience",
    },
    "CHANCEBRUTE": {
        "for": "If an outcome is chancy, earlier conditions are compatible with its absence. So nothing gives a necessitating explanation of it.",
        "against": "Probabilistic explanation: a high or raised chance explains an outcome, although it does not necessitate it.",
        "read": "van Inwagen 1983, An Essay on Free Will; Pruss 2006, The Principle of Sufficient Reason",
    },
    # Spacetime
    "ABSOLUTEROTATION": {
        "for": "The bucket case: water curves when it spins, but not when it only moves relative to the bucket. And two globes joined by a cord show tension when they rotate, even in otherwise empty space. So rotation seems absolute.",
        "against": "Relational accounts: inertial effects may depend on distant matter in the universe. Or they may depend on spacetime structure that is not a substance.",
        "read": "Newton 1687, Principia; Earman 1989, World Enough and Space-Time",
    },
    "BUCKET": {
        "for": "If rotation is not relational, something beyond material bodies fixes it. The natural candidate is spacetime itself, as a substance.",
        "against": "Rotation may need only spacetime structure, such as an affine connection. A substance made of points is not needed.",
        "read": "Newton 1687, Principia; Earman 1989, World Enough and Space-Time",
    },
    "SHIFTDISTINCT": {
        "for": "If spacetime points are real things, which body is at which point is a fact. Rearranged worlds differ in that fact.",
        "against": "Sophisticated substantivalism: points have no identity beyond their relations. So rearranged worlds are one and the same possibility.",
        "read": "Earman & Norton 1987, What Price Spacetime Substantivalism? The Hole Story",
    },
    "SHIFTNOREASON": {
        "for": "The shift argument: no reason could favour one placement over another. So sufficient reason rules out distinct shifted possibilities.",
        "against": "The principle of sufficient reason may be false. Or shifted worlds may be distinct but indiscernible, and no reason is needed to choose between them.",
        "read": "Earman & Norton 1987, What Price Spacetime Substantivalism? The Hole Story",
    },
    "HOLE": {
        "for": "The hole argument: a smooth rearrangement of a solution inside a region is also a solution. So the past does not fix the future in that region.",
        "against": "The argument needs rearranged worlds to be distinct possibilities. Sophisticated substantivalism rejects this, so determinism survives.",
        "read": "Earman & Norton 1987, What Price Spacetime Substantivalism? The Hole Story",
    },
    "GRDETERMINISM": {
        "for": "Laws should not leave open which point gets which field value. That difference cannot be observed and does no physical work.",
        "against": "General relativity may be indeterministic in other ways. So determinism may be a poor test for a metaphysics of spacetime.",
        "read": "Earman & Norton 1987, What Price Spacetime Substantivalism? The Hole Story; Earman 1986, A Primer on Determinism",
    },
    # Time travel
    "TIMETRAVEL": {
        "for": "General relativity has solutions with closed timelike curves, such as a rotating universe. So time travel seems physically possible, and the paradoxes show no contradiction in the idea itself.",
        "against": "Chronology protection: quantum effects may forbid closed timelike curves. Also, these solutions may not describe our universe.",
        "read": "Gödel 1949, An Example of a New Type of Cosmological Solutions of Einstein's Field Equations of Gravitation; Lewis 1976, The Paradoxes of Time Travel; Hawking 1992, Chronology Protection Conjecture",
    },
    "CANKILL": {
        "for": "The traveller has the gun, the skill and the opportunity. Relative to these facts, nothing prevents the killing.",
        "against": "The grandfather does in fact survive, so every attempt must fail. An ability that must fail seems no real ability.",
        "read": "Lewis 1976, The Paradoxes of Time Travel; Vihvelin 1996, What Time Travelers Cannot Do",
    },
    "CANNOTKILL": {
        "for": "The grandfather in fact survives, so his death would change the past. Changing the past is impossible.",
        "against": "This shows only that the killing does not happen. It does not show that the traveller lacks the ability.",
        "read": "Lewis 1976, The Paradoxes of Time Travel",
    },
    "NOBOTH": {
        "for": "If both 'can' and 'cannot' apply to one act, a contradiction follows. Only a hidden relativity in 'can' could prevent it.",
        "against": "Contextualism about 'can': ability holds relative to a set of facts. So the traveller can and cannot kill, relative to different sets.",
        "read": "Lewis 1976, The Paradoxes of Time Travel",
    },
    "NOPASTTOVISIT": {
        "for": "Travel needs a destination. On presentism, past times do not exist, so there is no past to travel to.",
        "against": "Presentists can treat time travel as a pattern in tensed facts about where the traveller was. This needs no past times.",
        "read": "Grey 1999, Troubles with Time Travel; Keller & Nelson 2001, Presentists Should Believe in Time-Travel",
    },
    # Statue and lump
    "STATUELUMP": {
        "for": "Ordinary speech and art recognize both the statue and the lump of clay that makes it up.",
        "against": "Eliminativism denies that statues or lumps exist. So the puzzle has nothing to work on.",
        "read": "Gibbard 1975, Contingent Identity; Wiggins 1968, On Being in the Same Place at the Same Time",
    },
    "STATUECOMPOSITE": {
        "for": "Statues and lumps are made of many clay particles. So if they exist, composite objects exist.",
        "against": "Few reject it. Some treat the clay as a mass, not a sum of particles. This may avoid composition.",
        "read": "van Inwagen 1990, Material Beings",
    },
    "MODALDIFFERENCE": {
        "for": "Squashing the statue destroys it, but the clay survives. This is common sense about artworks and their material.",
        "against": "Counterpart theory: statue and lump are one object. 'Could survive squashing' is true or false depending on the description used.",
        "read": "Gibbard 1975, Contingent Identity; Lewis 1971, Counterparts of Persons and Their Bodies",
    },
    "MODALINDISCERNIBLE": {
        "for": "The indiscernibility of identicals says one thing cannot both have and lack a property. So if statue and lump are one, modal predicates must change with the description.",
        "against": "Constitution views reject the identity. They accept two objects that coincide but have different modal properties. Or claims about what a thing could survive may hold only relative to a kind, such as statue or lump; then identity needs no counterparts (Gibbard 1975).",
        "read": "Lewis 1971, Counterparts of Persons and Their Bodies; Lewis 1986, On the Plurality of Worlds; Gibbard 1975, Contingent Identity",
    },
    "NOCOINCIDENCE": {
        "for": "The grounding problem: statue and lump share all their particles and microphysical properties. So nothing can ground their different modal properties.",
        "against": "Constitution views ground the modal differences in sortal kinds. Or they ground them in the history and social setting of the statue.",
        "read": "Bennett 2004, Spatio-temporal Coincidence and the Grounding Problem; Burke 1992, Copper Statues and Pieces of Copper",
    },
    "OVERLAPPINGWORMS": {
        "for": "Temporal parts make coincidence harmless. Two worms can share a present stage and differ at other times. Two roads can share a stretch in the same way.",
        "against": "Suppose a statue and a lump are made and destroyed together. Then they share all stages, and the worms still coincide completely.",
        "read": "Heller 1990, The Ontology of Physical Objects; Lewis 1971, Counterparts of Persons and Their Bodies",
    },
    # Metaontology
    "JOINTS": {
        "for": "Some predicates, such as natural-kind terms, carve nature at its joints. The quantifier is probably no different.",
        "against": "Quantifier variance: several existential quantifiers fit the facts equally well. None of them has a special status.",
        "read": "Sider 2009, Ontological Realism; Sider 2011, Writing the Book of the World",
    },
    "VARIANCE": {
        "for": "Debates about whether sums exist seem verbal. Each side can translate the other side's sentences and match all observations.",
        "against": "Ontological realism: some quantifier carves nature best. So the debate is not merely verbal.",
        "read": "Hirsch 2011, Quantifier Variance and Realism; Putnam 1987, The Many Faces of Realism",
    },
    "EASY": {
        "for": "Trivial inferences: 'there is a table' entails 'there is an object'. So conceptual rules answer questions about existence.",
        "against": "Easy answers assume that the terms refer. But that is exactly what the ontological debate is about.",
        "read": "Thomasson 2015, Ontology Made Easy; Schiffer 2003, The Things We Mean",
    },
    "EASYCOMPOSITES": {
        "for": "'There is a table' is true in the ordinary sense, and a table is composite. So composite objects exist by an easy inference.",
        "against": "Nihilists deny 'there is a table' in the strict ontological sense. So the easy inference assumes what it needs to prove against them.",
        "read": "Thomasson 2007, Ordinary Objects",
    },
    "UNOBSERVABLE": {
        "for": "Nihilism and universalism predict the same observations. Particles arranged like a table look just like a table.",
        "against": "Theory choice also uses simplicity and explanation. These can favour one view even when observations are the same.",
        "read": "Bennett 2009, Composition, Colocation, and Metaontology",
    },
    "VERIFICATION": {
        "for": "Verificationism: a meaningful question must be answerable by possible observation. So unobservable questions about existence have no answers.",
        "against": "The verification principle fails its own test. Also, science answers questions that once seemed beyond observation.",
        "read": "Ayer 1936, Language, Truth and Logic; Carnap 1950, Empiricism, Semantics, and Ontology",
    },
    # Wagering on God
    "NOEVIDENCEEITHERWAY": {
        "for": "Experts still disagree about the arguments for and against God's existence. This suggests that the evidence is balanced.",
        "against": "Many people on each side judge the evidence decisive. Some point to the problem of evil, others to cosmological and design arguments.",
        "read": "Pascal 1670, Pensées; James 1896, The Will to Believe",
    },
    "WAGERVALUE": {
        "for": "Expected value: any positive probability times an infinite gain is infinite. That beats any finite loss.",
        "against": "Mixed strategies: any strategy with some chance of belief also has infinite expected value. So belief has no special advantage.",
        "read": "Pascal 1670, Pensées; Hájek 2003, Waging War on Pascal's Wager",
    },
    "VALUERATIONAL": {
        "for": "Practical rationality maximizes expected value. If belief has the larger expected value, belief is practically rational.",
        "against": "Evidentialism: rational belief depends only on evidence. Practical value cannot make a belief rational.",
        "read": "Pascal 1670, Pensées; Kelly 2002, The Rationality of Belief and Some Other Propositional Attitudes",
    },
    "MANYGODS": {
        "for": "The many-gods objection: each possible god may reward only its own believers. So the infinite gains cancel out.",
        "against": "Some gods are more probable than others. So the expected values do not cancel, and the wager favours the most probable god.",
        "read": "Mackie 1982, The Miracle of Theism; Hájek 2003, Waging War on Pascal's Wager",
    },
    "WILLTOBELIEVE": {
        "for": "Sometimes evidence is balanced and the option is live, forced and momentous. Then refusing belief is itself a risky choice.",
        "against": "Evidentialism: belief on insufficient evidence is always wrong. The case of the careless shipowner shows this.",
        "read": "James 1896, The Will to Believe; Clifford 1877, The Ethics of Belief",
    },
    "EVIDENTIALISM": {
        "for": "Belief aims at truth, so only reasons that indicate truth make it rational. A bribe to believe that 2+2=5 makes no belief rational.",
        "against": "Pragmatism: practical stakes can make belief rational. Examples are will-to-believe cases and pragmatic encroachment on knowledge.",
        "read": "Clifford 1877, The Ethics of Belief; Kelly 2002, The Rationality of Belief and Some Other Propositional Attitudes",
    },
    "EVIDENCEONLY": {
        "for": "If neither evidence nor practical reasons support belief, nothing remains to make it rational.",
        "against": "Reformed epistemology: belief in God can be properly basic. Then it is rational without evidence or practical reasons.",
        "read": "Plantinga 1983, Reason and Belief in God",
    },
    # Teleportation and uploading
    "REPLICACONTINUOUS": {
        "for": "The replica has the same memories, character and intentions. The scan of the original reliably causes each of them.",
        "against": "Narrow views say that continuity needs its ordinary physical cause, which is the same brain. The replica lacks this cause.",
        "read": "Parfit 1984, Reasons and Persons",
    },
    "TELEPSYCH": {
        "for": "If continuity is enough for survival, and the replica has continuity, nothing more is needed.",
        "against": "Many judge that teletransportation is death plus copying. This counts against the view that continuity is enough.",
        "read": "Parfit 1984, Reasons and Persons",
    },
    "DUPLICATION": {
        "for": "The only x and y principle: identity should depend only on the two people. It should not depend on whether a rival copy exists.",
        "against": "Closest-continuer views let identity depend on rivals. Without a rival, the replica is the original.",
        "read": "Williams 1956-57, Personal Identity and Individuation; Noonan 1989, Personal Identity",
    },
    "ANIMALTELE": {
        "for": "The scan destroys the animal, and the machine builds a new organism. So if we are animals, we stop existing.",
        "against": "Few reject the conditional. Some argue that the new organism continues the life processes of the old one.",
        "read": "Olson 1997, The Human Animal: Personal Identity without Psychology",
    },
    "UPLOADCONSCIOUS": {
        "for": "Fading qualia: replace neurons one by one with chips that work the same way. Behaviour stays the same, so consciousness should not fade.",
        "against": "The Chinese room and biological views: computation alone lacks the causal powers of brains. Consciousness needs those powers.",
        "read": "Chalmers 2010, The Singularity: A Philosophical Analysis; Searle 1980, Minds, Brains, and Programs",
    },
    "UPLOADPSYCH": {
        "for": "If the emulation is conscious and continuous with the person, psychological continuity holds. By hypothesis, that is enough.",
        "against": "Destructive uploading may break the causal chain of continuity. Also, if the brain survived, the upload would be a mere copy.",
        "read": "Chalmers 2010, The Singularity: A Philosophical Analysis",
    },
    "UPLOADTELE": {
        "for": "Destructive uploading scans and destroys the brain, and builds the mind elsewhere. Each step matches teletransportation.",
        "against": "Uploading changes the substrate from biological to digital. This may matter for survival in a way that teletransportation does not.",
        "read": "Chalmers 2010, The Singularity: A Philosophical Analysis",
    },
    "GRADUAL": {
        "for": "Replacing one neuron at a time keeps function at each step. No single neuron seems to mark the end of a person.",
        "against": "Sorites reasoning: the lack of a sharp line does not show that no line exists. The person might end somewhere in the series.",
        "read": "Chalmers 2010, The Singularity: A Philosophical Analysis",
    },
    "SAMEEND": {
        "for": "Both paths end in the same state. So it seems arbitrary that one path ends the person and the other does not.",
        "against": "Survival may depend on the path. Gradual change keeps causal continuity, but destructive uploading does not.",
        "read": "Chalmers 2010, The Singularity: A Philosophical Analysis",
    },
    "ANIMALUPLOAD": {
        "for": "A computer is not an organism. If silicon parts replace an animal's cells, the animal no longer exists as an animal.",
        "against": "Some argue that an organism can continue with artificial parts, such as pacemakers and artificial limbs.",
        "read": "Olson 1997, The Human Animal: Personal Identity without Psychology",
    },
    "EMULATIONDIGITAL": {
        "for": "Brains are physical systems. Digital computers can simulate physical dynamics to any accuracy. So an emulation can run on a possible digital computer.",
        "against": "Brain processes may depend on continuous or quantum dynamics. Perhaps no digital computer can emulate these exactly.",
        "read": "Chalmers 2010, The Singularity: A Philosophical Analysis",
    },
    # Ontological arguments
    "GREATESTIDEA": {
        "for": "Even the fool who denies God understands the phrase 'a being than which no greater can be thought'.",
        "against": "Greatness may have no maximum, just as there is no greatest number. Then the idea may be incoherent.",
        "read": "Anselm, Proslogion 2; Oppy 1995, Ontological Arguments and Belief in God",
    },
    "REALPREDICATE": {
        "for": "A painting in reality seems greater than the same painting only in the painter's mind.",
        "against": "Existence is not a real predicate. A hundred real coins contain no more than a hundred possible coins.",
        "read": "Anselm, Proslogion 2; Kant 1781, Critique of Pure Reason",
    },
    "ANSELM": {
        "for": "Suppose the greatest thinkable being existed only in thought. Then a greater being, existing in reality, could be thought. That is a contradiction.",
        "against": "Existence adds nothing to a concept. Also, parodies with the same form show that the argument proves too much.",
        "read": "Anselm, Proslogion 2; Oppy 1995, Ontological Arguments and Belief in God",
    },
    "ISLANDPARODY": {
        "for": "The island argument has the same form. If the form is valid, the argument stays valid when 'island' replaces 'being'.",
        "against": "Islands have no intrinsic maximum: for any island, a better one can be thought. So the parody does not fit.",
        "read": "Gaunilo, On Behalf of the Fool; Plantinga 1974, God, Freedom, and Evil",
    },
    "NOISLAND": {
        "for": "No such island exists anywhere, and its existence would be absurd.",
        "against": "Almost no one rejects it. The parody depends on this premise being obvious.",
        "read": "Gaunilo, On Behalf of the Fool",
    },
    "POSSIBLEGREAT": {
        "for": "The idea of a being with all perfections contains no contradiction. So such a being seems possible.",
        "against": "Symmetry: it seems just as plausible that possibly no maximally great being exists. In S5, these two possibilities cannot both hold.",
        "read": "Plantinga 1974, The Nature of Necessity; Oppy 1995, Ontological Arguments and Belief in God",
    },
    "MODALONTOLOGICAL": {
        "for": "In S5, whatever is possibly necessary is necessary. A maximally great being exists necessarily if it exists at all.",
        "against": "Some reject S5 for metaphysical possibility and necessity (Salmon 1989). Others deny that maximal greatness includes necessary existence.",
        "read": "Hartshorne 1962, The Logic of Perfection; Plantinga 1974, The Nature of Necessity; Salmon 1989, The Logic of What Might Have Been",
    },
    "POSSIBLENOGREAT": {
        "for": "It seems conceivable that nothing has all perfections, just as it seems conceivable that something does.",
        "against": "If a maximally great being is possible, then by S5 it is necessary. So the conceivability of its absence must mislead.",
        "read": "Oppy 1995, Ontological Arguments and Belief in God",
    },
    "MODALSYMMETRY": {
        "for": "In S5, if a necessary being possibly fails to exist, it necessarily fails to exist.",
        "against": "Few dispute the logic. The debate moves to which possibility premise is more plausible.",
        "read": "Oppy 1995, Ontological Arguments and Belief in God",
    },
    "GREATISGOD": {
        "for": "The perfections include omnipotence, omniscience and moral goodness. So a maximally great being has the divine attributes.",
        "against": "These attributes may not fit together. The paradox of the stone and puzzles about divine freedom suggest this.",
        "read": "Anselm, Proslogion 5; Plantinga 1974, The Nature of Necessity",
    },
    # Moral arguments
    "MORALFACTS": {
        "for": "Torture for fun seems wrong, whatever anyone believes. Moral disagreement looks like disagreement about facts.",
        "against": "The argument from queerness says that objective values would be strange. Evolutionary debunking says our moral beliefs come from processes that do not track truth.",
        "read": "R. M. Adams 1999, Finite and Infinite Goods; Shafer-Landau 2003, Moral Realism: A Defence; Mackie 1977, Ethics: Inventing Right and Wrong",
    },
    "MORALGROUND": {
        "for": "Objective moral facts either have a ground or are brute. God's nature or commands seem the main alternative to brute facts.",
        "against": "Natural facts might ground moral facts. So the dilemma leaves out a third option.",
        "read": "R. M. Adams 1999, Finite and Infinite Goods; Evans 2013, God and Moral Obligation",
    },
    "NOBRUTEMORALS": {
        "for": "Obligation seems to need an authority who can demand it. A brute fact cannot command or hold anyone responsible.",
        "against": "Robust non-theistic realism: basic moral truths are necessary and need no ground, like mathematical truths.",
        "read": "R. M. Adams 1999, Finite and Infinite Goods; Wielenberg 2014, Robust Ethics",
    },
    # Necessary connection
    "CAUSALNECESSITY": {
        "for": "Dispositional essentialism: properties are powers, and their nature fixes their effects. So causes must bring about their effects.",
        "against": "Quantum chance gives causes without necessitation. Regularity and counterfactual theories also explain causation without it.",
        "read": "Armstrong 1983, What Is a Law of Nature?; Bird 2007, Nature's Metaphysics",
    },
    "KNOWABLENECESSITY": {
        "for": "Science seems to discover necessary connections, such as that salt must dissolve in water.",
        "against": "Sceptical realism: necessary connections may exist, but perception and reasoning cannot reach them.",
        "read": "G. Strawson 1989, The Secret Connexion; Bird 2007, Nature's Metaphysics",
    },
    "KNOWNEEDSIDEA": {
        "for": "Knowledge of a feature needs a concept of it. So we can know about necessary connection only if we can think of it.",
        "against": "We may know about necessary connection by description, as 'whatever grounds the regularity'. This needs no positive idea of it.",
        "read": "G. Strawson 1989, The Secret Connexion",
    },
    "COPYPRINCIPLE": {
        "for": "The copy principle: every simple idea comes from an earlier impression. So an idea of connection needs an impression of connection.",
        "against": "The missing shade of blue: some ideas form without a matching impression.",
        "read": "Hume 1739, A Treatise of Human Nature; Hume 1748, An Enquiry Concerning Human Understanding",
    },
    "NOIMPRESSION": {
        "for": "When we watch billiard balls, we see one move and then the other. We observe no connection between them.",
        "against": "Direct perception of causation: we seem to perceive causing when we push, pull or make an effort.",
        "read": "Hume 1748, An Enquiry Concerning Human Understanding; Anscombe 1971, Causality and Determination",
    },
    "NECESSITYGOVERNS": {
        "for": "If causes necessitate their effects, laws do more than summarize. Necessitation is a governing relation.",
        "against": "Dispositional essentialism: necessity comes from properties. So laws describe powers, and they do not govern them.",
        "read": "Armstrong 1983, What Is a Law of Nature?; Bird 2007, Nature's Metaphysics",
    },
    "NECESSITYINDUCTION": {
        "for": "If causes must bring their effects, the future must resemble the past. So induction gets support that is not circular.",
        "against": "The inference that a necessary connection holds is itself inductive. So the circle comes back.",
        "read": "Hume 1748, An Enquiry Concerning Human Understanding; Armstrong 1983, What Is a Law of Nature?",
    },
    # Interlevel dependence
    "ONERELATION": {
        "for": "Physicalism and other dependence theses seem to share one form. So one general relation should state them all.",
        "against": "Dependence has many specific forms. No single relation does all the work.",
        "read": "Schaffer 2009, On What Grounds What; Wilson 2014, No Work for a Theory of Grounding",
    },
    "SUPERVENIENCEWEAK": {
        "for": "Supervenience is not asymmetric, and it explains nothing. Necessary facts trivially supervene on every fact.",
        "against": "Supervenience with extra conditions may state dependence well enough. One such condition is a robust explanation of the supervenience.",
        "read": "Kim 1993, Supervenience and Mind; Wilson 2005, Supervenience-Based Formulations of Physicalism",
    },
    "IDENTITYREDUCES": {
        "for": "If pain is identical to one brain state, anything in pain has that brain state. So multiple realization fails.",
        "against": "Local or species-specific identities let pain be different physical properties in different species.",
        "read": "Kim 1992, Multiple Realization and the Metaphysics of Reduction",
    },
    "MULTIPLEREALIZATION": {
        "for": "Octopuses and humans both feel pain, with very different nervous systems. Machines might feel pain too.",
        "against": "Fine-grained analysis shows that the realizers differ only in ways that do not matter. So real multiple realization is rare.",
        "read": "Putnam 1967, Psychological Predicates; Polger & Shapiro 2016, The Multiple Realization Book",
    },
    "REALIZATIONROLES": {
        "for": "Standard theories define realization as filling a functional role. So only roles are realized.",
        "against": "The subset view: realization is having a subset of causal powers. That need not be a functional role.",
        "read": "Kim 1998, Mind in a Physical World; Shoemaker 2007, Physical Realization",
    },
    "NONFUNCTIONAL": {
        "for": "Moral properties such as wrongness do not seem to be defined by causal roles. So they are not functional roles.",
        "against": "Moral functionalism defines moral properties by their roles in mature folk morality.",
        "read": "Jackson 1998, From Metaphysics to Ethics",
    },
    "GROUNDINGIDLE": {
        "for": "Each dependence statement is better stated with a specific relation. That relation brings its own explanatory detail.",
        "against": "Grounding unifies the specific relations. It captures the common metaphysical explanation that they all express.",
        "read": "Wilson 2014, No Work for a Theory of Grounding; Schaffer 2009, On What Grounds What",
    },
    "IDENTITYMIND": {
        "for": "If identity alone states mind-body dependence, then mental properties are physical properties. This is what the identity theory says.",
        "against": "Multiple realization: pain may have different physical bases. So identity alone cannot state the dependence.",
        "read": "Smart 1959, Sensations and Brain Processes",
    },
}
