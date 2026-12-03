"""Everyday phrasings: for each debate, short lines that people say in real arguments
(both sides, casual wording). The site's search matches a query against them, so a person
mid-argument finds the debate in their own words. Lower case, no end punctuation, plain
English, neutral and respectful. The site does not show them; export.py writes them as each
debate's `phrasings`. test_lattice.py checks: 8 to 15 per debate, unique within a debate,
and no line in two debates.
"""

PHRASINGS = {
    "freewill": (
        "free will is an illusion", "we don't choose anything", "do we have free will",
        "everything is already determined", "we don't have free will", "my brain made me do it",
        "can anyone really choose", "if everything is caused nobody is to blame",
        "people are responsible for their choices", "determinism is true", "we make our own choices",
        "free will and determinism", "is everything predetermined"),
    "mind": (
        "the mind is just the brain", "is the mind physical", "we are just atoms",
        "thoughts are just chemicals", "the soul is separate from the body", "is there a soul",
        "consciousness is just neurons firing", "mind and body are different things",
        "materialism is true", "mind body problem"),
    "metaethics": (
        "morality is subjective", "is morality objective", "right and wrong are just opinions",
        "there are moral facts", "morality is relative", "who decides what is right",
        "some things are just wrong", "morals are made up", "moral truths exist",
        "ethics is just feelings"),
    "theology": (
        "god isn't real", "why does god allow suffering", "does god exist", "there is no god",
        "if god is good why is there evil", "god exists", "why would a loving god let children suffer",
        "why doesn't god show himself", "the problem of evil", "atheism is right",
        "religion vs atheism", "god is real"),
    "epistemology": (
        "how do we know anything", "we can't know anything for sure", "how do i know i'm not dreaming",
        "maybe the world isn't real", "can we trust our senses", "nothing is certain",
        "of course we know things", "skepticism is self defeating", "do we know the outside world exists"),
    "time_fatalism": (
        "what will be will be", "the future is already written", "everything is fate",
        "is the future fixed", "it was meant to be", "can we change the future",
        "fate isn't real", "if it's true tomorrow it's already decided", "is everything predestined"),
    "identity": (
        "am i the same person i was as a kid", "people change completely", "what makes me me",
        "is it still me if i lose my memories", "personal identity over time", "you're not the same person anymore",
        "memories make us who we are", "we are our bodies", "is a person their brain"),
    "mathematics": (
        "is math invented or discovered", "do numbers exist", "math is made up",
        "numbers are real", "math is just a language", "is math real",
        "where do numbers come from", "maths is discovered not invented", "platonism about numbers"),
    "punishment": (
        "prison should be about rehabilitation", "criminals deserve to suffer", "why do we punish people",
        "punishment is just revenge", "lock them up and throw away the key", "do criminals deserve punishment",
        "prisons should reform not punish", "an eye for an eye", "is punishment justified",
        "deterrence works"),
    "ethics": (
        "is it ok to kill one to save five", "the trolley problem", "would you pull the lever",
        "the ends justify the means", "the greater good", "you can't kill an innocent person",
        "sacrifice one to save many", "numbers matter in ethics", "push the fat man off the bridge",
        "kill one to save five", "utilitarianism vs rights"),
    "death": (
        "death isn't bad for the dead", "is death bad", "why fear death",
        "death is nothing to us", "dying young is a tragedy", "being dead isn't scary",
        "death robs us of the future", "is it bad to die", "the dead don't suffer"),
    "laws": (
        "laws of nature are just patterns", "why does nature follow laws", "do the laws of physics make things happen",
        "laws of physics are just descriptions", "what are laws of nature", "nature obeys laws",
        "physics just describes regularities", "could the laws of nature change"),
    "moral_luck": (
        "the drunk driver who hit a child is worse", "is it fair to blame people for bad luck",
        "only intentions matter", "results matter not intentions", "moral luck",
        "you can't help where you were born", "was it just bad luck", "blame depends on what happened",
        "two drunk drivers one kills someone"),
    "science": (
        "science tells us the truth", "science is just a theory", "are electrons real",
        "science keeps changing its mind", "scientific theories are just models", "trust the science",
        "science only gives useful fictions", "do scientists know what's real",
        "science is always provisional", "do atoms really exist"),
    "language": (
        "meaning is in the head", "meanings aren't in the head", "can i know my own thoughts",
        "twin earth", "do words mean what we think they mean", "does my environment shape my thoughts",
        "how do we know what we mean", "content externalism"),
    "justice": (
        "the rich should pay more", "inequality is unfair", "people earned their money",
        "redistribute wealth", "is inequality wrong", "what is a fair share",
        "equality of outcome vs opportunity", "billionaires shouldn't exist", "everyone deserves a basic income",
        "is it fair that some people are rich"),
    "politics": (
        "why should i obey the government", "the state has no right to rule", "anarchy is better",
        "governments are legitimate", "do we have to follow the law", "taxes are the price of society",
        "consent of the governed", "nobody consented to the state",
        "anarchism vs the state"),
    "action": (
        "i knew it was bad but did it anyway", "weakness of will", "why do people procrastinate",
        "knowing better and doing it anyway", "willpower", "can you act against your own judgment",
        "nobody does wrong willingly", "i couldn't help myself", "akrasia"),
    "composition": (
        "is a table really one thing", "are there tables or just atoms", "when do parts make a whole",
        "do ordinary objects exist", "a heap of atoms isn't a chair", "is a car more than its parts",
        "the whole is more than its parts", "only particles really exist", "is a pile of bricks a house"),
    "vagueness": (
        "when does a heap stop being a heap", "how many hairs make someone bald", "the sorites paradox",
        "there's no sharp line", "when does a child become an adult", "fuzzy boundaries",
        "is there an exact point where it changes", "vague words", "where do you draw the line"),
    "aesthetics": (
        "beauty is in the eye of the beholder", "art is subjective", "taste is just opinion",
        "some art is objectively better", "there's no accounting for taste", "good taste exists",
        "is beauty objective", "is shakespeare better than a soap opera", "everyone's taste is equally valid"),
    "finetuning": (
        "the universe is fine tuned for life", "the universe is too perfect to be an accident",
        "is the universe fine tuned", "the constants of physics are just right", "we're just lucky to exist",
        "the multiverse explains fine tuning", "design argument", "if things were slightly different we wouldn't exist",
        "intelligent design"),
    "truth": (
        "this statement is false", "the liar paradox", "can something be true and false",
        "i am lying right now", "everything i say is a lie", "true contradictions",
        "a sentence that says it's false", "paradoxes of self reference"),
    "causation": (
        "what does it mean to cause something", "correlation isn't causation", "what is a cause",
        "would it have happened anyway", "two causes of one thing", "cause and effect",
        "does the cause have to make a difference", "overdetermination"),
    "population": (
        "should we have more children", "is a bigger population better", "the repugnant conclusion",
        "overpopulation", "is it good to bring people into existence", "should we care about future people",
        "having kids is selfish", "more happy people is better", "quality of life vs number of people"),
    "persistence": (
        "the ship of theseus", "if you replace every part is it the same ship", "do things stay the same over time",
        "is a thing the same after it changes", "objects have temporal parts", "how can something change and stay the same",
        "the same river twice", "four dimensionalism"),
    "machine_minds": (
        "can machines think", "can ai be conscious", "chatgpt doesn't understand anything",
        "computers can't think", "ai is just predicting words", "is ai sentient",
        "the chinese room", "could a robot have feelings", "ai will become conscious",
        "machines just follow rules", "does ai really understand"),
    "euthyphro": (
        "is something good because god commands it", "morality comes from god", "god decides what's right",
        "would murder be right if god commanded it", "divine command theory", "the euthyphro dilemma",
        "good is good whether god says so or not", "does god make things right", "does morality need religion"),
    "libet": (
        "the brain decides before we know it", "the libet experiment", "neuroscience disproves free will",
        "brain scans predict choices", "our choices are made unconsciously", "consciousness comes too late",
        "is conscious will an illusion", "the readiness potential"),
    "lucas_penrose": (
        "godel proves the mind isn't a computer", "the human mind is not a machine", "godel's incompleteness and ai",
        "can a computer do what a mathematician does", "humans can see truths computers can't",
        "penrose on consciousness", "godel's theorem", "minds aren't algorithms"),
    "veil": (
        "the veil of ignorance", "what if you didn't know who you'd be", "rawls",
        "design society without knowing your place", "would you choose this society", "fairness behind a veil",
        "the original position", "choose rules before you know your position"),
    "hedonism": (
        "would you plug into the experience machine", "happiness is all that matters", "pleasure is the only good",
        "the matrix but happy", "is a fake happy life good", "only feelings matter",
        "the experience machine", "pleasure isn't everything", "hedonism"),
    "reference": (
        "what do names mean", "is a name just a description", "how do names refer",
        "names are just labels", "what makes a name pick someone out", "names and descriptions",
        "does aristotle mean the teacher of alexander", "kripke on names"),
    "modality": (
        "are other possible worlds real", "the multiverse of possibilities", "what does possible mean",
        "do possible worlds exist", "things could have been different", "what is a possible world",
        "modal realism", "is everything that could happen real somewhere", "do parallel universes exist"),
    "induction": (
        "the sun will rise tomorrow", "past performance doesn't predict the future", "the problem of induction",
        "why trust patterns", "just because it happened before doesn't mean it will again",
        "how do we know the future will be like the past", "inductive reasoning", "all swans are white",
        "science relies on induction"),
    "mctaggart": (
        "time is an illusion", "is time real", "only the present exists",
        "past present and future are equally real", "does time flow", "the block universe",
        "is now special", "time doesn't really pass"),
    "molinism": (
        "does god know what i would do", "god knows the future", "if god knows everything are we free",
        "god knows every choice in advance", "middle knowledge", "molinism",
        "god knows what free people would choose", "can god know free choices"),
    "knowledge_analysis": (
        "knowledge is justified true belief", "the gettier problem", "what is knowledge",
        "can you know something by luck", "true belief isn't knowledge", "what counts as knowing",
        "the stopped clock", "gettier cases", "knowing versus believing"),
    "justification": (
        "what makes a belief justified", "reliable sources", "is it enough that the process is reliable",
        "can you be justified without knowing why", "internalism vs externalism", "justified belief",
        "you have to be able to give reasons", "a belief from a reliable method is fine"),
    "regress": (
        "what justifies the justification", "infinite regress", "where do reasons stop",
        "every belief needs a reason", "foundationalism", "coherentism",
        "some beliefs need no reason", "turtles all the way down", "circular reasoning", "but why is that true"),
    "contextualism": (
        "it depends on the context", "does knowing depend on what's at stake", "the bank case",
        "high stakes change what we know", "knowledge depends on the situation", "contextualism",
        "standards for knowing change", "do you really know the bank is open"),
    "apriori": (
        "can we know anything without experience", "are we born with knowledge", "innate ideas",
        "everything comes from experience", "the mind is a blank slate", "a priori knowledge",
        "logic is known without looking", "rationalism vs empiricism"),
    "credence": (
        "belief comes in degrees", "how sure are you", "do you believe it or not",
        "probabilities vs beliefs", "i'm 90 percent sure", "credence",
        "is belief all or nothing", "degrees of belief"),
    "disagreement": (
        "agree to disagree", "smart people disagree with me", "should i change my mind if experts disagree",
        "when equally smart people disagree", "stick to your guns", "peer disagreement",
        "split the difference", "who is right when we disagree"),
    "sleeping_beauty": (
        "sleeping beauty problem", "is it a half or a third", "probability of heads after waking",
        "the coin is fair so it's a half", "it's a third", "self locating belief",
        "anthropic reasoning", "how likely is it i'm in this situation"),
    "double_effect": (
        "intended harm vs side effect", "is collateral damage different", "doctrine of double effect",
        "it's worse to use someone as a means", "foreseen but not intended", "killing vs letting die",
        "the intention behind the harm", "bombing a factory knowing civilians will die", "does intention matter"),
    "virtue": (
        "what would a good person do", "character matters more than rules", "virtue ethics",
        "be a good person not follow rules", "aristotle", "what makes someone virtuous",
        "the right thing is what a good person does", "ethics is about character"),
    "particularism": (
        "there are no moral rules", "every situation is different", "ethics can't be reduced to rules",
        "moral principles", "lying is always wrong", "it depends on the situation",
        "rules have exceptions", "moral particularism", "rules or case by case", "is it ok to lie"),
    "ought_can": (
        "ought implies can", "you can't be blamed for what you couldn't do", "is it fair to demand the impossible",
        "do you have a duty you can't fulfil", "nobody is obliged to do the impossible", "duty and ability",
        "you can only do your best", "impossible obligations"),
    "normative": (
        "what is a reason", "what does should mean", "is value more basic than ought",
        "reasons first", "what makes something good", "normativity",
        "where do oughts come from", "fitting attitudes"),
    "meaning_of_life": (
        "what's the point of life", "life is meaningless", "what is the meaning of life",
        "nothing matters", "we make our own meaning", "life has no purpose",
        "does life have meaning without god", "why are we here", "life is absurd"),
    "wellbeing": (
        "money can't buy happiness", "what makes a good life", "is happiness the goal",
        "getting what you want doesn't make you happy", "living well", "well being",
        "is a good life a happy life", "the good life", "what's good for a person"),
    "capital": (
        "death penalty is wrong", "should we have the death penalty", "capital punishment",
        "murderers deserve to die", "the death penalty deters crime", "the state shouldn't kill",
        "execution is justice", "what if they're innocent", "bring back hanging"),
    "animals": (
        "is eating meat wrong", "meat is murder", "vegans are right", "animals don't have feelings",
        "go vegan", "eating animals is natural", "should we eat meat", "animals feel pain",
        "factory farming is cruel", "humans are at the top of the food chain", "vegetarianism",
        "is it ok to eat animals", "vegetarian ethics", "veganism"),
    "abortion": (
        "is abortion murder", "abortion is a woman's right", "my body my choice", "pro life vs pro choice",
        "life begins at conception", "is a fetus a person", "abortion should be legal",
        "abortion is wrong", "should abortion be allowed", "abortion", "roe v wade"),
    "enhancement": (
        "designer babies", "should parents edit their kids' genes", "genetic engineering of children",
        "playing god with genes", "crispr babies", "is it ok to make kids smarter",
        "gene editing humans", "should we enhance humans", "genetic enhancement", "sole author of your life"),
    "environment": (
        "nature has value in itself", "nature only matters for us", "do trees have rights",
        "save the planet for its own sake", "is nature valuable without people", "environmental ethics",
        "species extinction matters", "the environment only matters for humans", "should we protect wilderness",
        "does climate change matter beyond humans"),
    "communitarianism": (
        "community comes before the individual", "individualism is wrong", "can a state be neutral about the good life",
        "liberalism vs communitarianism", "we are shaped by our community", "the government shouldn't impose values",
        "there's no neutral state", "the self is social", "do we need shared values"),
    "selfownership": (
        "taxation is theft", "i own my body", "my body belongs to me", "do people own their talents",
        "self ownership", "is it my money", "taxes are forced labour", "libertarianism",
        "can i sell my kidney"),
    "capitalism": (
        "socialism doesn't work", "capitalism is exploitation", "capitalism vs socialism",
        "the free market is best", "capitalism lifts people out of poverty", "communism failed",
        "workers should own the means of production", "is capitalism evil", "socialism is fairer",
        "free markets"),
    "law": (
        "an unjust law is no law", "the law is the law", "is law based on morality",
        "legal doesn't mean right", "laws are just rules", "natural law",
        "legal positivism", "is the law always moral"),
    "gender": (
        "what is a woman", "trans women are women", "gender is a social construct",
        "gender is biological", "sex and gender are different", "what makes someone a man",
        "gender identity", "is gender just biology", "is gender a feeling"),
    "gender_categories": (
        "should we get rid of gender", "abolish gender", "gender roles should go",
        "we need gender categories", "should gender categories change", "non binary",
        "gender labels", "is gender still useful"),
    "race": (
        "race is a social construct", "is race real", "race is biological",
        "race doesn't exist", "is race just skin colour", "there is only one human race",
        "race is about ancestry", "race and genetics", "is race biology or society"),
    "race_categories": (
        "should we stop talking about race", "colour blindness", "race categories on forms",
        "should we keep racial categories", "abolish race", "race labels",
        "race conscious policies", "is race still useful"),
    "ideal": (
        "perfect is the enemy of the good", "we need an ideal to aim for", "utopia",
        "fix real problems first", "ideal theory", "is a perfect society the goal",
        "small reforms vs big visions", "non ideal theory"),
    "properties": (
        "what makes two things the same colour", "what is redness", "properties",
        "are two red things sharing something", "resemblance", "do properties exist",
        "what things have in common", "tropes"),
    "forms": (
        "plato's forms", "do universals exist", "is there a perfect circle somewhere",
        "is redness a thing", "universals", "the theory of forms",
        "do abstract things exist outside space", "nominalism"),
    "sufficient_reason": (
        "everything happens for a reason", "why is there something rather than nothing",
        "does everything have an explanation", "some things just are", "the universe just exists",
        "principle of sufficient reason", "brute facts", "what caused the universe",
        "the universe needs an explanation"),
    "quantum": (
        "schrodinger's cat", "the observer creates reality", "many worlds",
        "quantum physics is weird", "does measuring change reality", "the collapse of the wave function",
        "quantum mechanics interpretation", "is the cat dead or alive"),
    "spacetime": (
        "is space a thing", "is empty space nothing", "does space exist without matter",
        "spacetime is real", "space is just relations between things", "what is space",
        "what is spacetime", "absolute space"),
    "time_travel": (
        "is time travel possible", "the grandfather paradox", "could i go back and kill my grandfather",
        "time travel", "can you change the past", "going back in time",
        "time travel paradoxes", "back to the future"),
    "coincidence": (
        "is a statue the same as the clay", "statue and lump", "two things in one place",
        "is the clay the statue", "the statue and the clay", "material constitution",
        "if you squash a statue is it gone", "same matter different object"),
    "metaontology": (
        "do tables exist", "what exists is just a matter of words", "is existence a real question",
        "ontology debates are verbal", "metaontology", "questions about existence are empty",
        "what exists depends on language", "deep questions about what exists"),
    "transcendental": (
        "can we know things as they really are", "kant", "the thing in itself",
        "we only see appearances", "reality behind appearances", "the mind shapes reality",
        "things in themselves", "we can never know reality itself"),
    "continuum": (
        "the continuum hypothesis", "infinity comes in sizes", "are there different infinities",
        "is every maths question answerable", "undecidable questions in maths", "set theory",
        "cantor's infinities", "does every math statement have an answer"),
    "perception": (
        "do we see the world directly", "is colour real", "we only see our brain's picture",
        "is the world as it looks", "direct realism", "perception",
        "what do we actually see", "hallucinations", "the world is just in our heads"),
    "intentionality": (
        "how can thoughts be about things", "what makes a thought about something", "intentionality",
        "aboutness", "can a brain state be about something", "mental content",
        "what gives thoughts meaning", "representation"),
    "attitudes": (
        "what is a belief", "beliefs are dispositions", "do beliefs exist",
        "what does believing mean", "belief is a brain state", "folk psychology",
        "propositional attitudes", "eliminativism"),
    "propositions": (
        "what is a proposition", "do propositions exist", "what do sentences say",
        "same thought in different languages", "propositions", "what is said",
        "meaning of a sentence", "abstract meanings", "what is a statement"),
    "semantic_content": (
        "it depends what you mean", "context changes what words say", "what did she actually say",
        "literal meaning", "semantics vs pragmatics", "meaning depends on context",
        "what is said vs what is meant", "implied meaning"),
    "truth_theories": (
        "what is truth", "truth is relative", "truth is what works",
        "truth is correspondence with reality", "there's no such thing as truth", "my truth",
        "theories of truth", "true for you not for me", "what makes something true"),
    "rules": (
        "rule following", "how do we know what a word means", "private language",
        "meaning is use", "kripkenstein", "plus or quus",
        "what fixes meaning", "wittgenstein on rules"),
    "saying_showing": (
        "some things can't be said", "whereof one cannot speak", "the limits of language",
        "the tractatus", "can logic be described", "showing vs saying",
        "language can't describe itself", "wittgenstein's ladder"),
    "extended_mind": (
        "my phone is part of my mind", "is my notebook my memory", "the extended mind",
        "does the mind stop at the skull", "google is my memory", "technology extends the mind",
        "is the mind in the head", "cognition outside the brain", "is my phone part of my mind"),
    "other_minds": (
        "how do i know other people are conscious", "other minds", "what if everyone else is a zombie",
        "can we know what others feel", "solipsism", "maybe i'm the only conscious one",
        "how do we test for consciousness", "how do we know others have minds"),
    "aesthetic_experience": (
        "what is aesthetic experience", "why does music move us", "what happens when we enjoy art",
        "the experience of beauty", "being moved by art", "is aesthetic pleasure special",
        "losing yourself in music", "the sublime"),
    "newcomb": (
        "newcomb's problem", "one box or two boxes", "take both boxes",
        "the predictor problem", "should you one box", "two boxing is rational",
        "can a prediction affect a choice", "decision theory paradox"),
    "selection": (
        "the selfish gene", "does evolution act on genes", "group selection",
        "natural selection", "are we just vehicles for our genes", "units of selection",
        "evolution works on individuals", "genes vs organisms"),
    "science_values": (
        "science should be value free", "science is political", "values in science",
        "scientists should stay neutral", "is science objective", "politics in science",
        "how much evidence is enough", "science and values"),
    "panpsychism": (
        "everything is conscious", "do electrons have experiences", "panpsychism",
        "consciousness is everywhere", "is a rock conscious", "is consciousness fundamental",
        "matter has a mind", "plants are conscious"),
    "idealism": (
        "the world is all in the mind", "does a tree falling make a sound", "is reality mental",
        "matter doesn't exist", "berkeley", "idealism",
        "does the world exist when nobody looks", "the world only exists when observed", "is everything in the mind"),
    "wager": (
        "pascal's wager", "believe in god just in case", "better safe than sorry with god",
        "what if you're wrong about god", "you lose nothing by believing", "betting on god",
        "is it rational to believe for the rewards", "choosing to believe"),
    "skeptic_responses": (
        "brain in a vat", "are we living in a simulation", "how do i know i'm not in the matrix",
        "simulation theory", "the matrix", "we could be brains in vats",
        "how do we know we're not in a simulation", "here is a hand", "how do you know you're not dreaming"),
    "logic": (
        "is logic universal", "classical logic", "can logic be wrong",
        "the law of excluded middle", "is everything either true or false", "different logics",
        "non classical logic", "logic is just made up", "can contradictions be true"),
    "foundations": (
        "what is maths about", "is maths just logic", "maths is a game with symbols",
        "foundations of mathematics", "logicism", "formalism in maths",
        "what grounds mathematics", "set theory is the foundation of maths"),
    "metaphilosophy": (
        "philosophy is useless", "science has replaced philosophy", "is philosophy just armchair speculation",
        "what is philosophy for", "philosophy is dead", "does philosophy make progress",
        "naturalism", "is philosophy a science"),
    "survival": (
        "does teleporting kill you", "would a teleporter kill me", "mind uploading",
        "would an upload be me", "the star trek teleporter", "could i live forever in a computer",
        "is a copy of me me", "uploading your brain", "teleportation"),
    "hard_problem": (
        "the hard problem of consciousness", "why does anything feel like something",
        "science can't explain consciousness", "consciousness will be explained by science",
        "why are we conscious at all", "philosophical zombies", "what is it like to be a bat",
        "the explanatory gap", "qualia", "what is consciousness"),
    "ontological": (
        "the ontological argument", "can you prove god exists by logic", "god is the greatest possible being",
        "god must exist by definition", "existence isn't a property", "proving god from an idea",
        "anselm", "a perfect being must exist"),
    "moral_argument": (
        "without god everything is permitted", "where does morality come from without god",
        "you can be good without god", "atheists can't have morals", "do we need god to be good",
        "objective morality proves god", "the moral argument for god", "morality without religion"),
    "necessity": (
        "do causes force their effects", "hume on causation", "is there a necessary connection",
        "we never see causation", "causes must bring about effects", "constant conjunction",
        "can we know causes", "why does one thing follow another"),
    "interlevel": (
        "is chemistry just physics", "does biology reduce to physics", "emergence",
        "is everything just particles", "reductionism", "grounding",
        "higher level facts", "the whole depends on the parts", "emergent properties"),
    "conscious_beings": (
        "do fish feel pain", "are insects conscious", "are babies conscious", "is my dog conscious",
        "which animals are conscious", "can octopuses feel", "are plants sentient",
        "animal consciousness", "which beings feel anything"),
    "practical_reason": (
        "why be rational", "why be moral", "where do reasons to act come from",
        "is it irrational to be immoral", "desires give us reasons", "practical reason",
        "why should i do what i should do", "the authority of reason"),
    "free_speech": (
        "can platforms ban people for their opinions", "should hate speech be illegal", "free speech means you can say anything",
        "words are violence", "offence is not harm", "first amendment",
        "free speech doesn't mean freedom from consequences",
        "it's a private company they can ban who they want", "big tech censorship", "hate speech laws",
        "deplatforming", "who decides what counts as hate speech", "the answer to bad speech is more speech",
        "paradox of tolerance", "is censorship ever ok"),
    "assisted_dying": (
        "should assisted dying be legal", "euthanasia", "right to die", "my life my choice",
        "assisted suicide", "doctors should never kill", "euthanasia is a slippery slope",
        "we put dogs down so why not people", "dying with dignity", "people will feel like a burden",
        "only god can take a life", "maid in canada", "mercy killing",
        "palliative care is the answer", "dignitas"),
    "drug_laws": (
        "should drugs be legal", "legalise cannabis", "the war on drugs has failed", "drugs ruin lives",
        "alcohol is worse than weed", "decriminalize drugs", "my body my choice drugs",
        "addiction is a disease", "addiction is a choice", "portugal decriminalized drugs",
        "drug users should go to prison", "legalizing drugs sends the wrong message",
        "drug addicts hurt their families", "safe injection sites", "harm reduction"),
    "immigration": (
        "open borders", "can a country keep people out", "immigrants take our jobs",
        "every country has the right to control its borders",
        "immigration is good for the economy", "we should look after our own first", "no one is illegal",
        "build the wall", "where you are born is just luck", "immigrants change our culture",
        "too much immigration", "illegal immigration", "stop the boats",
        "immigration puts pressure on housing", "freedom of movement"),
    "war": (
        "is war ever justified", "war is never the answer", "war is sometimes necessary",
        "pacifism", "just war theory", "should we intervene to stop genocide",
        "a country has the right to defend itself", "was hiroshima justified", "collateral damage",
        "there's always a peaceful option", "bombing civilians is never ok", "should we send troops",
        "what makes a war just", "humanitarian intervention", "is nuclear deterrence moral"),
    "giving": (
        "should i give to charity", "charity begins at home", "is it wrong not to give to charity",
        "effective altruism", "the drowning child argument", "aid doesn't work",
        "i don't owe strangers anything", "how much should i give", "the rich should help the poor",
        "foreign aid is wasted", "giving is a choice not a duty", "does distance matter morally",
        "should i tithe", "my money my choice",
        "do we have a duty to help the poor"),
    "guns": (
        "gun control", "should guns be banned", "guns don't kill people people do",
        "the right to bear arms", "more guns less crime", "background checks for guns",
        "i need a gun to protect my family", "only the police should have guns", "second amendment",
        "gun laws save lives", "is owning a gun a right", "why does anyone need a gun",
        "armed citizens stop tyranny", "hunting rifles", "assault weapons ban"),
    "affirmative": (
        "is affirmative action fair", "affirmative action", "positive discrimination", "reverse racism",
        "hire the best person for the job", "should race matter in college admissions", "racial quotas",
        "colour blind admissions", "dei", "racial preferences in hiring",
        "level the playing field", "merit not race", "diversity hiring", "equal opportunity",
        "does affirmative action help minorities"),
    "minimum_wage": (
        "minimum wage", "raise the minimum wage", "fight for 15", "living wage",
        "does the minimum wage cost jobs", "minimum wage kills jobs", "nobody who works should be poor",
        "small businesses can't afford higher wages", "should the minimum wage go up",
        "pay workers enough to live on", "tax credits instead of minimum wage", "earned income tax credit",
        "freedom of contract wages", "monopsony", "higher wages will close my shop"),
    "wealth_tax": (
        "wealth tax", "tax the rich", "billionaire tax",
        "the rich should pay their fair share", "the rich will just leave the country", "capital flight",
        "double taxation", "taxing wealth not income", "billionaires buy elections", "oligarchy",
        "wealth inequality is getting worse", "the one percent own too much", "unrealized gains tax",
        "it's their money"),
    "basic_income": (
        "universal basic income", "ubi", "basic income", "free money for everyone",
        "robots will take our jobs", "people won't work if they get free money",
        "can we afford a basic income", "money with no strings attached", "guaranteed income",
        "handouts make people lazy", "should people have to work for benefits", "means tested benefits",
        "negative income tax", "the benefits poverty trap", "automation and jobs"),
    "trade": (
        "free trade", "tariffs", "protectionism", "buy american", "cheap imports take our jobs",
        "china took our jobs", "do tariffs work", "trade war", "protect our industries",
        "tariffs are a tax on consumers", "infant industry", "globalization", "bring back manufacturing",
        "comparative advantage", "how poor countries got rich"),
    "healthcare": (
        "is healthcare a right", "universal healthcare", "medicare for all", "single payer healthcare",
        "should the government pay for healthcare", "free healthcare", "nhs waiting lists",
        "why should i pay for other people's healthcare", "public vs private healthcare",
        "health insurance mandate", "socialized medicine", "taxes for healthcare",
        "free at the point of use", "obamacare", "right to health care"),
    "climate": (
        "who should pay for climate change", "net zero by 2050", "is net zero worth the cost",
        "climate loss and damage", "carbon tax", "climate reparations", "polluter pays",
        "future generations", "should china pay for climate change", "climate discount rate",
        "climate justice", "rich countries should pay for climate change", "global warming",
        "green new deal", "green policies cost jobs"),
    "surveillance": (
        "mass surveillance", "nothing to hide nothing to fear", "government spying", "right to privacy",
        "nsa surveillance", "is surveillance justified", "privacy vs security",
        "should the government read my messages", "bulk data collection", "phone records",
        "counter terrorism surveillance", "surveillance state", "big brother",
        "can the police read my texts",
        "snoopers charter"),
    "policing": (
        "defund the police", "abolish the police", "should prisons punish or rehabilitate",
        "prison reform", "tough on crime", "rehabilitation vs punishment", "do more police reduce crime",
        "law and order", "prison abolition", "mass incarceration", "soft on crime",
        "black lives matter police",
        "mental health instead of police", "reoffending rates", "longer prison sentences"),
    "inheritance": (
        "inheritance tax", "death tax", "estate tax", "should inheritance be taxed", "tax the heirs",
        "kids of rich parents get a head start", "old money", "generational wealth",
        "family farms and the estate tax", "taxed twice when you die", "inherited wealth",
        "tax on gifts and bequests", "unrealized gains escape tax at death", "do heirs work less",
        "the right to leave money to your children"),
    "billionaires": (
        "billionaires", "should billionaires exist", "do billionaires deserve their money",
        "does anyone deserve a billion dollars",
        "every billionaire is a policy failure", "self made billionaires",
        "nobody earns a billion dollars", "i built my company", "is wealth earned", "meritocracy",
        "entrepreneurs create value", "billionaires create jobs", "luck or hard work",
        "do ceos deserve their pay", "great fortunes"),
    "rent_control": (
        "rent control", "rent cap", "rent freeze", "rent stabilization", "housing crisis",
        "housing is a human right", "my landlord raised my rent", "can the government set my rent",
        "build more homes", "yimby", "zoning", "upzoning", "stop evictions", "affordable housing",
        "renting out my flat"),
    "automation": (
        "automation", "ai taking jobs", "will ai take my job", "robots taking jobs", "robot tax",
        "jobs lost to machines", "luddites", "the right to work", "future of work",
        "retraining and skills training", "should we slow down ai", "technological unemployment",
        "what do we owe workers who lose their jobs", "earnings losses after layoffs",
        "wage insurance for displaced workers"),
    "gouging": (
        "price gouging", "is price gouging wrong", "should price gouging be illegal",
        "free market in a disaster", "price gouging after a hurricane", "can shops raise prices in an emergency",
        "selling water after a hurricane", "profiteering in a crisis", "supply and demand in a disaster",
        "hand sanitizer prices in the pandemic", "anti gouging laws cause shortages",
        "price caps in an emergency", "is it fair to charge more in a disaster", "scalpers in a crisis",
        "greedy sellers in emergencies"),
    "epistocracy": (
        "epistocracy", "should experts decide", "experts vs voters", "should voters pass a test",
        "experts should run the country", "rule by experts and technocrats", "technocracy", "is democracy the best system",
        "against democracy", "should uninformed people vote", "most voters are ignorant",
        "one person one vote", "independent central bank", "wisdom of crowds democracy",
        "should some people have more votes"),
    "compulsory_voting": (
        "compulsory voting", "mandatory voting", "should voting be compulsory", "fines for not voting",
        "should young people be made to vote", "civic duty to vote", "spoil the ballot", "right not to vote",
        "low voter turnout", "should everyone have to vote", "is it my choice not to vote",
        "voter turnout and the poor", "do i have to vote", "the australian voting system",
        "should non voters be fined"),
    "nationalism": (
        "nationalism", "globalism", "patriotism", "nationalism vs globalism", "is globalism bad",
        "is the nation state worth keeping", "take back control", "world government", "should we put our own country first",
        "is patriotism good", "is patriotism a virtue", "brexit sovereignty",
        "my country right or wrong", "the european union and sovereignty", "cosmopolitanism"),
    "disobedience": (
        "civil disobedience", "is it ok to break unjust laws", "should you always obey the law",
        "letter from birmingham jail", "breaking the law for a good cause",
        "is breaking the law ever right", "an unjust law is no law at all", "climate protesters blocking roads",
        "do we have a duty to obey the law", "just stop oil", "is it ever right to disobey the government",
        "the salt march", "hiding refugees from the police", "underground railroad", "whistleblowers breaking the law"),
    "political_violence": (
        "is violence ever justified in protest", "is property damage violence", "riots",
        "a riot is the language of the unheard", "are riots ever justified", "looting during protests",
        "black lives matter riots", "smashing windows in protest", "violent protest",
        "peaceful protest vs violent protest", "nonviolence", "how to blow up a pipeline",
        "sabotage for the climate", "do riots work", "shops burned in riots"),
    "term_limits": (
        "term limits", "age limits for politicians", "are our leaders too old", "should presidents serve two terms only",
        "lame duck president", "gerontocracy", "too old to be president",
        "term limits for congress", "presidents for life", "mandatory retirement age for politicians",
        "leaders who cling to power", "let the voters choose", "cognitive tests for politicians",
        "leaders who refuse to leave", "a third term"),
    "reparations": (
        "reparations", "reparations for slavery", "i never owned slaves", "should britain pay reparations",
        "the case for reparations", "is the west rich because of colonialism", "the racial wealth gap",
        "forty acres and a mule", "should descendants of slaves be paid", "redlining",
        "are we responsible for our ancestors", "historical injustice", "sins of the fathers",
        "did slavery make britain rich", "universal programmes instead of reparations"),
    "school_choice": (
        "school choice", "school vouchers", "should private schools be banned", "grammar schools",
        "are private schools fair", "abolish private schools", "vat on private school fees",
        "charter schools", "selective schools and social mobility", "should parents choose their school",
        "eleven plus exam", "exam schools", "do vouchers work", "failing public schools",
        "elite schools"),
    "public_theology": (
        "separation of church and state", "religion in politics", "should religion influence laws",
        "faith schools", "should the state fund religious schools", "established church",
        "the church of england", "secularism", "public reason", "christian nation",
        "can politicians vote by their faith", "religion in public life", "is the state neutral",
        "laws based on the bible", "bishops in the house of lords"),
    "social_media": (
        "social media and children", "ban social media for under 16s", "smartphones in schools",
        "is social media bad for teenagers", "the anxious generation", "phone ban for kids",
        "age verification online", "screen time", "teen mental health and phones",
        "should kids have smartphones", "instagram and teen girls", "tiktok ban for children",
        "online safety act", "my kid is addicted to their phone", "parental controls"),
    "family_policy": (
        "marriage tax break", "should the state promote marriage", "child benefit", "two child limit",
        "pay people to have kids", "child tax credit", "married couples allowance", "single parents and benefits",
        "should marriage be privatized", "cohabitation vs marriage", "falling birth rate",
        "the marriage penalty", "do children need two parents", "universal child benefit",
        "is marriage better for children"),
    "cancel_culture": (
        "cancel culture", "can you be fired for your opinions", "is cancel culture real",
        "social media pile on", "consequence culture", "fired for a tweet", "should people lose their jobs for opinions",
        "old tweets resurfacing", "accountability or cancel culture", "boycott a company over its views",
        "call out culture", "self censorship", "political views at work",
        "should people be forgiven for old statements", "public shaming online"),
}
