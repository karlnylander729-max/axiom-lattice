"""Reasons for and against the knowledge, language, truth and logic claims."""

REASONS = {
    # Knowledge and skepticism
    "EXTKNOW": {
        "for": "This is the common-sense reply. We are more sure that we have hands than we are of any premise in a skeptical argument.",
        "against": "The skeptic says we cannot show that we are not brains in a vat. Yet to know we have hands, it seems we must show this.",
        "read": "Moore 1939, Proof of an External World",
    },
    "KCLOSURE": {
        "for": "Careful deduction seems to extend knowledge. Suppose someone knows p, knows that p entails q, and deduces q. It would make no sense to say they do not know q.",
        "against": "Tracking theories say knowledge must be sensitive to the truth. But sensitivity is not closed under known entailment. The zebra-and-mule case shows this: the belief 'it is not a painted mule' is not sensitive.",
        "read": "Dretske 1970, Epistemic Operators; Hawthorne 2004, Knowledge and Lotteries",
    },
    "NOBIV": {
        "for": "A brain in a vat would have the same experiences as we do. So our evidence cannot show which of the two cases is real. Contextualists also accept this sentence where the skeptic's case is in view.",
        "against": "Two views suggest otherwise: semantic externalism and safety theories of knowledge. On both, our belief that we are not brains in vats can be knowledge in the actual world.",
        "read": "Putnam 1981, Reason, Truth and History; Sosa 1999, How to Defeat Opposition to Moore; Williamson 2000, Knowledge and its Limits",
    },
    "EPISTREAL": {
        "for": "Any argument against epistemic reasons gives reasons to believe its conclusion. So the denial defeats itself.",
        "against": "An error theorist can say the argument causes belief but gives no reasons. So the charge of self-defeat does not refute the view.",
        "read": "Cuneo 2007, The Normative Web",
    },
    "PARITY": {
        "for": "Moral reasons and epistemic reasons share the features that make moral facts seem strange. Both are normative, categorical and not natural.",
        "against": "Epistemic reasons may reduce to facts about what leads to truth. Or they may be hypothetical norms. Moral reasons cannot be reduced in these ways.",
        "read": "Cuneo 2007, The Normative Web",
    },
    "EPNONNAT": {
        "for": "The open-question argument applies here. Take any natural property. It is still an open question whether that property gives a reason to believe.",
        "against": "Naturalized epistemology treats epistemic norms as instrumental norms. They say which methods reliably lead to truth, and these are natural facts.",
        "read": "Quine 1969, Epistemology Naturalized; Cuneo 2007, The Normative Web",
    },
    # Meaning and reference
    "EXTERNALISM": {
        "for": "In the Twin Earth case, two people are exactly alike inside. Yet one thinks about water and the other about XYZ. So what is in the head does not fix content.",
        "against": "Internalists reply that the twins share a narrow content. This shared content explains how they behave.",
        "read": "Putnam 1975, The Meaning of 'Meaning'; Burge 1979, Individualism and the Mental",
    },
    "PRIVACCESS": {
        "for": "People seem to know what they think without looking at their surroundings or behaviour. This self-knowledge seems to have special authority.",
        "against": "In the slow-switching case, a person is moved between Earth and Twin Earth without knowing it. It seems the person cannot tell by reflection which concept a thought uses.",
        "read": "Burge 1988, Individualism and Self-Knowledge",
    },
    "EXAPRIORI": {
        "for": "Thought experiments such as Twin Earth support externalism. This kind of philosophical reasoning seems to be a priori.",
        "against": "The thought experiments depend on empirical assumptions about how natural kind terms work. So externalism may be known only a posteriori.",
        "read": "McKinsey 1991, Anti-Individualism and Privileged Access",
    },
    "WATERCONDITIONAL": {
        "for": "Suppose externalism says that water thoughts depend on contact with water. Then the step from that thesis to the conditional seems a priori.",
        "against": "The Dry Earth reply imagines a planet with no water. People there could still have water thoughts through a theory of water. So the conditional fails.",
        "read": "Boghossian 1997, What the Externalist Can Know A Priori; McLaughlin & Tye 1998, Is Content-Externalism Compatible with Privileged Access?",
    },
    "APRIORIWATER": {
        "for": "A priori warrant seems to pass along known entailment. Deducing from a priori premises gives an a priori conclusion.",
        "against": "The failure-of-transmission reply says the premises are warranted only if the conclusion already is. So the inference does not pass warrant on.",
        "read": "McKinsey 1991, Anti-Individualism and Privileged Access; Brown 2004, Anti-Individualism and Knowledge",
    },
    "NOAPWATER": {
        "for": "Whether water exists is a contingent fact about the world. Only experience can tell us facts like this.",
        "against": "The incompatibilist argument seems valid, and its premises seem plausible. So some hold that a priori knowledge of contingent facts is possible.",
        "read": "McKinsey 1991, Anti-Individualism and Privileged Access",
    },
    "SEMANTICNOBIV": {
        "for": "A brain in a vat could not refer to real brains and vats. So the thought 'I am a brain in a vat' is false whenever someone thinks it.",
        "against": "At most, the argument shows that the sentence is false. It cannot show which world we are in or what our words refer to.",
        "read": "Putnam 1981, Reason, Truth and History; Brueckner 1986, Brains in a Vat",
    },
    # The liar
    "LIARMEANS": {
        "for": "The liar sentence is grammatical and made of meaningful words. Also, empirical liars show that contingent facts can make a sentence paradoxical.",
        "against": "If the liar were meaningless, the paradox would stop at its source. A sentence with no content cannot be true or false.",
        "read": "Kripke 1975, Outline of a Theory of Truth",
    },
    "TSCHEMA": {
        "for": "Truth seems to add nothing to content. To say that 'snow is white' is true is just to say that snow is white.",
        "against": "The liar paradox shows that freely swapping 'S is true' and S leads to contradiction in classical logic. So some instances must fail.",
        "read": "Tarski 1944, The Semantic Conception of Truth; Field 2008, Saving Truth from Paradox",
    },
    "LIAR": {
        "for": "The liar sentence says of itself that it is false. With the T-schema, it is true if and only if it is false. Bivalence says it is exactly one of the two, so the three cannot all hold.",
        "against": "Dialetheism accepts all three premises. It treats the liar as both true and false. It uses a paraconsistent logic to avoid triviality.",
        "read": "Tarski 1944, The Semantic Conception of Truth; Priest 1987, In Contradiction",
    },
    "EXPRESSIVE": {
        "for": "Some theorists say the liar is gappy. They then seem to state a truth: that the liar is not true.",
        "against": "A language that can say this produces revenge paradoxes. So the gap theorist may have to admit some facts cannot be stated in it.",
        "read": "Kripke 1975, Outline of a Theory of Truth; Beall 2007, Revenge of the Liar",
    },
    "REVENGE": {
        "for": "The strengthened liar says of itself that it is not true. If it is gappy, it is not true. Then by the T-schema it is true.",
        "against": "Hierarchy and contextualist views say the extension of 'not true' changes between levels or contexts. So no single inconsistent set arises.",
        "read": "Beall 2007, Revenge of the Liar",
    },
    # Proper names
    "DESCRIPT": {
        "for": "Description theories explain three things. They explain how names refer and how empty names have meaning. They also explain why identity statements can be informative.",
        "against": "The modal, epistemic and semantic arguments show that names are rigid. They also show that speakers can refer without a uniquely identifying description.",
        "read": "Russell 1905, On Denoting; Kripke 1980, Naming and Necessity",
    },
    "MODALARG": {
        "for": "Suppose the name meant the description. Then 'Aristotle taught Alexander' would be analytic, and so necessary.",
        "against": "Descriptions can take wide scope, or be rigidified ('the actual teacher of Alexander'). With such descriptions the sentence is not necessary, so the conditional fails.",
        "read": "Kripke 1980, Naming and Necessity",
    },
    "MODALINTUIT": {
        "for": "Aristotle could have died young or chosen another career. This seems plainly possible.",
        "against": "Few deny this. The dispute is whether it counts against descriptivism once descriptions take wide scope.",
        "read": "Kripke 1980, Naming and Necessity",
    },
    "CAUSALREF": {
        "for": "The causal-historical picture explains how speakers with poor or false information still refer. They borrow reference from others.",
        "against": "The Madagascar case shows that reference can shift even though the causal chain stays the same. So causal chains are not enough.",
        "read": "Kripke 1980, Naming and Necessity; Evans 1973, The Causal Theory of Names",
    },
    "CAUSALEXT": {
        "for": "Suppose reference depends on a chain back to an object. Then two people alike inside but connected to different objects refer differently.",
        "against": "A description in the head may fix the chain's role. An example is 'the object at the start of this chain'. This keeps content internal.",
        "read": "Putnam 1975, The Meaning of 'Meaning'",
    },
    "CAUSALMEANING": {
        "for": "If no description fixes reference, only the referent seems left to be the name's meaning. This view is Millianism.",
        "against": "A causal theory of reference is compatible with names having a sense. That sense could be a mode of presentation that is not descriptive.",
        "read": "Salmon 1986, Frege's Puzzle",
    },
    "INFORMATIVE": {
        "for": "That the morning star is the evening star was an empirical discovery. But 'Hesperus is Hesperus' is trivial.",
        "against": "Millians say the difference lies in pragmatics or in ways of believing. It does not lie in what the sentences say.",
        "read": "Frege 1892, On Sense and Reference",
    },
    "MEANINGNOINFO": {
        "for": "If the meaning of each name is the planet, the two sentences have the same meaning. So they convey the same information.",
        "against": "Informativeness may depend on guises or on the words used, not on semantic content. So the same meaning can give different information.",
        "read": "Frege 1892, On Sense and Reference; Salmon 1986, Frege's Puzzle",
    },
    # Induction
    "INDUCTIONJ": {
        "for": "Science and ordinary life depend on induction. Relying on it is part of what rationality is. This is the ordinary-language reply.",
        "against": "The problem of induction says any justification of induction is either deductively invalid or circular.",
        "read": "Hume 1748, An Enquiry Concerning Human Understanding; P. F. Strawson 1952, Introduction to Logical Theory",
    },
    "NEEDSNONCIRC": {
        "for": "A circular argument would support counter-induction just as well. So it cannot justify anything.",
        "against": "Rule circularity differs from premise circularity. Externalists hold that a reliable rule can justify, even when its support uses that same rule.",
        "read": "Van Cleve 1984, Reliability, Justification, and the Problem of Induction",
    },
    "NOINDJUST": {
        "for": "Deduction cannot get from observed cases to unobserved ones. And any probable argument for induction assumes that nature is uniform.",
        "against": "The pragmatic vindication argues that induction will find any limiting frequency that exists. It does not assume uniformity.",
        "read": "Hume 1748, An Enquiry Concerning Human Understanding; Reichenbach 1938, Experience and Prediction",
    },
    "CORROBORATION": {
        "for": "We must act on some theory. A theory that has survived hard tests that its rivals failed is the rational one to act on. For Popper, this holds even though no test gives a reason to believe the theory true.",
        "against": "Without induction, past survival of tests says nothing about future success. So it gives no reason to prefer the theory for any future use.",
        "read": "Popper 1959, The Logic of Scientific Discovery; Popper 1972, Objective Knowledge: An Evolutionary Approach",
    },
    "PREFERNEEDSIND": {
        "for": "Preferring a theory for prediction means expecting it to do well in the future. Only induction links past test results to future success.",
        "against": "A reason to prefer may be a reason to choose the theory that criticism has not yet refuted, with no claim about the future.",
        "read": "Salmon 1981, Rational Prediction; Popper 1972, Objective Knowledge: An Evolutionary Approach",
    },
    "IBEIND": {
        "for": "Explanatory inference goes beyond the evidence, just as induction does. So the same circularity problem applies to it.",
        "against": "Some argue that induction is a special case of inference to the best explanation. That kind of inference may have its own a priori support.",
        "read": "Harman 1965, The Inference to the Best Explanation; Lipton 1991, Inference to the Best Explanation",
    },
    # Analysis of knowledge
    "FALLIBLE": {
        "for": "Good evidence from perception or testimony sometimes misleads, yet it still justifies. Infallibilism would make most beliefs unjustified.",
        "against": "The knowledge-first view says one's evidence is what one knows. So justification may entail truth.",
        "read": "Cohen 1988, How to Be a Fallibilist",
    },
    "GETTIERCASE": {
        "for": "Suppose justification does not guarantee truth. Then a case can be built where a justified belief is true only because of an unrelated fact.",
        "against": "An infallibilist about justification blocks every such case. The cost is that far fewer beliefs count as justified.",
        "read": "Gettier 1963, Is Justified True Belief Knowledge?; Zagzebski 1994, The Inescapability of Gettier Problems",
    },
    "BARNCASE": {
        "for": "In fake-barn country, a person sees a real barn and directly believes it is a barn. But fakes nearby make the true belief lucky.",
        "against": "Many think the person in fake-barn country does know. What the person actually sees is a real barn.",
        "read": "Goldman 1976, Discrimination and Perceptual Knowledge",
    },
    "ANTILUCK": {
        "for": "Knowledge seems incompatible with getting things right by accident. This explains why people agree about Gettier cases.",
        "against": "Some kinds of luck are compatible with knowledge, such as luck in having evidence at all. Also, verdicts about fake barns are disputed.",
        "read": "Pritchard 2005, Epistemic Luck",
    },
    "JTB": {
        "for": "Justification, truth and belief each seem necessary for knowledge. The analysis also fits most ordinary cases.",
        "against": "Gettier cases give justified true beliefs that are not knowledge.",
        "read": "Gettier 1963, Is Justified True Belief Knowledge?",
    },
    "NOFALSELEMMA": {
        "for": "In the original Gettier cases, the person infers the true belief from a false one. A no-false-lemmas condition excludes these cases.",
        "against": "Fake-barn cases and stopped-clock cases involve no false lemma. Yet the person still seems not to know.",
        "read": "Clark 1963, Knowledge and Grounds; Goldman 1976, Discrimination and Perceptual Knowledge",
    },
    "ANALYSABLE": {
        "for": "Belief and truth are clearly necessary for knowledge. So it seems natural to look for further conditions that together are sufficient.",
        "against": "Every proposed analysis has met counterexamples for decades. This suggests that knowledge is basic and has no such analysis.",
        "read": "Williamson 2000, Knowledge and its Limits; Zagzebski 1994, The Inescapability of Gettier Problems",
    },
    "KMENTAL": {
        "for": "Knowledge does better than true belief in explaining behaviour. It is also the most general factive mental state.",
        "against": "Knowledge depends on external facts. But mental states seem to be what two people alike inside share.",
        "read": "Williamson 2000, Knowledge and its Limits",
    },
    "NOCONJANALYSIS": {
        "for": "Suppose knowing is mental and truth is not. Knowing is factive: it entails the truth of what is known. So it cannot be belief plus truth, a conjunction with a non-mental part.",
        "against": "Externalists about content already accept mental states with external conditions. So a mental state might include truth as a part.",
        "read": "Williamson 2000, Knowledge and its Limits",
    },
    "INFALLSKEP": {
        "for": "Take almost any belief about the external world. A deceiving-demon scenario shows that the evidence does not guarantee its truth.",
        "against": "Disjunctivists say veridical perception gives evidence that entails its object. So infallible perceptual knowledge is possible.",
        "read": "Descartes 1641, Meditations on First Philosophy; Unger 1975, Ignorance",
    },
    # Internalism and externalism
    "ACCESSJ": {
        "for": "Justification is about believing responsibly. A person can be responsible only for what reflection makes available.",
        "against": "Young children and animals seem to have justified beliefs. Yet they cannot reflect on their grounds.",
        "read": "Chisholm 1966, Theory of Knowledge; BonJour 1985, The Structure of Empirical Knowledge",
    },
    "RELIABILISM": {
        "for": "Reliability explains why justification connects to truth. It also covers believers who do not reflect, such as children and animals.",
        "against": "The new evil demon case and the clairvoyant case separate reliability from justification. They do so in both directions.",
        "read": "Goldman 1979, What Is Justified Belief?",
    },
    "RIVALJ": {
        "for": "Reliability depends on facts about the world, such as long-run frequencies. A person cannot discover these by reflection alone.",
        "against": "Mixed views say reliability and reflective access are each necessary. So the two need not compete.",
        "read": "Goldman 1979, What Is Justified Belief?; BonJour 1985, The Structure of Empirical Knowledge",
    },
    "NEWDEMON": {
        "for": "The demon's victim reasons as carefully as we do, from the same experiences. So it would be wrong to call the victim's beliefs unjustified.",
        "against": "The victim may be blameless without being justified. Blamelessness and justification are not the same thing.",
        "read": "Lehrer & Cohen 1983, Justification, Truth, and Coherence; Cohen 1984, Justification and Truth",
    },
    "DEMONREL": {
        "for": "In the demon world, perception produces mostly false beliefs. So perception is not a reliable process there.",
        "against": "Actual-world reliabilism and similar views measure reliability in our world. In our world, the victim's processes are reliable.",
        "read": "Cohen 1984, Justification and Truth; Goldman 1986, Epistemology and Cognition",
    },
    "CLAIRVOYANT": {
        "for": "Consider a person with a strange faculty and no reason to trust it. If the person believes it anyway, this seems epistemically irresponsible.",
        "against": "Externalists reply that the beliefs may be justified if no defeater is present. The same is true of ordinary perception in children.",
        "read": "BonJour 1980, Externalist Theories of Empirical Knowledge",
    },
    "CLAIRVOYREL": {
        "for": "Simple reliabilism says reliable production is enough for justification. By hypothesis, the clairvoyant's faculty is reliable.",
        "against": "Refined reliabilism adds a no-defeater condition. The clairvoyant has no record of past success, and this may count as a defeater.",
        "read": "BonJour 1980, Externalist Theories of Empirical Knowledge; Goldman 1986, Epistemology and Cognition",
    },
    "KIDSJUST": {
        "for": "A child who sees a ball and believes a ball is there seems to believe well. We also say animals have perceptual knowledge.",
        "against": "One can deny that children have justification in the strict sense. One can still grant them knowledge or another kind of warrant.",
        "read": "Bergmann 2006, Justification without Awareness",
    },
    "ACCESSKIDS": {
        "for": "Suppose justifiers must be available to reflection. Then a being that cannot reflect has no justifiers available.",
        "against": "Access may need only that the grounds are present in conscious experience. Beings that do not reflect can have such experience.",
        "read": "Bergmann 2006, Justification without Awareness",
    },
    "RELNOREASON": {
        "for": "Reliabilism counts only the process. So a reliable belief needs no further state that the person could give as a reason.",
        "against": "Process reliabilism may treat perceptual experiences as inputs that work as reasons. Then reasons and reliability go together.",
        "read": "Armstrong 1973, Belief, Truth and Knowledge; Goldman 1979, What Is Justified Belief?",
    },
    "RELINDUCT": {
        "for": "In our world, inductive inference mostly gives true conclusions. Reliabilism says reliable processes justify.",
        "against": "But the inductive skeptic questions exactly whether induction is reliable. So this reply may beg the question.",
        "read": "Van Cleve 1984, Reliability, Justification, and the Problem of Induction",
    },
    # The regress of reasons
    "KNEEDSJ": {
        "for": "A lucky guess is not knowledge, even when it is true. Justification seems to be what makes the difference.",
        "against": "Reliabilist and knowledge-first views allow knowledge without justification in the internalist sense.",
        "read": "Armstrong 1973, Belief, Truth and Knowledge; Williamson 2000, Knowledge and its Limits",
    },
    "REGRESS": {
        "for": "The regress argument: each reason needs a reason. A chain of reasons can only stop, go in a circle, or never end.",
        "against": "Some deny that justification is a linear chain at all. Holistic coherence views are an example.",
        "read": "Sosa 1980, The Raft and the Pyramid; Klein 1999, Human Knowledge and the Infinite Regress of Reasons",
    },
    "HASREASON": {
        "for": "A belief held for no reason at all seems arbitrary. Arbitrary beliefs are not justified.",
        "against": "Perceptual beliefs seem justified directly by experience. Also, reliabilists accept justification without reasons.",
        "read": "Pryor 2000, The Skeptic and the Dogmatist",
    },
    "ONLYBELIEFS": {
        "for": "Only states with propositional content can stand in logical relations. And only such relations can make a reason good.",
        "against": "Perceptual experiences have content and can be reasons without being beliefs. Dogmatism and many foundationalists hold this.",
        "read": "Sellars 1956, Empiricism and the Philosophy of Mind; Davidson 1986, A Coherence Theory of Truth and Knowledge",
    },
    "NOBASIC": {
        "for": "Suppose each justified belief needs a reason and every reason is a belief. Then each justified belief depends on another belief.",
        "against": "A belief might be a reason for itself in a degenerate way. Or experiences might be reasons after all.",
        "read": "BonJour 1985, The Structure of Empirical Knowledge",
    },
    "ISOLATION": {
        "for": "A well-written novel is coherent, yet it is not true. Coherence alone gives no contact with the world.",
        "against": "Coherentists can add a condition: spontaneous perceptual beliefs must enter the system. This gives input from the world.",
        "read": "BonJour 1985, The Structure of Empirical Knowledge",
    },
    "FINITEMIND": {
        "for": "A finite mind can hold only finitely many beliefs. So it cannot hold the infinitely many reasons that infinitism needs.",
        "against": "Infinitism needs only that reasons are available on reflection, not that each is already held. And infinitely many can be available.",
        "read": "Klein 1999, Human Knowledge and the Infinite Regress of Reasons",
    },
    # Knowledge and context
    "LOWBANK": {
        "for": "Take the low-stakes bank case. A speaker who was at the bank last Saturday says 'I know it will be open'. This seems true.",
        "against": "Skeptical invariantists say the sentence is false but useful to assert. So the intuition tracks what is assertable, not what is true.",
        "read": "DeRose 1992, Contextualism and Knowledge Attributions",
    },
    "HIGHBANK": {
        "for": "Suppose a missed deposit would be a disaster. Then a speaker seems to speak truly when saying 'I do not know'.",
        "against": "Experimental studies find that stakes have little effect on ordinary knowledge attributions.",
        "read": "DeRose 1992, Contextualism and Knowledge Attributions",
    },
    "BANKSHIFT": {
        "for": "The cases differ only in stakes or context. So if both verdicts are right, stakes or context must affect knowledge or 'knows'.",
        "against": "The cases may differ in other ways, such as whether the person still believes. That difference could explain the verdicts.",
        "read": "Stanley 2005, Knowledge and Practical Interests",
    },
    "PURISM": {
        "for": "Knowledge is about the relation between a person and the truth. So practical stakes seem irrelevant to it.",
        "against": "Pragmatic encroachment ties knowledge to practical reasoning. What one knows, one may act on, and that depends on stakes.",
        "read": "Fantl & McGrath 2002, Evidence, Pragmatics, and Justification; Stanley 2005, Knowledge and Practical Interests",
    },
    "DISAGREE": {
        "for": "Speakers in different contexts can each say the other's knowledge statement is wrong. This is a sign of disagreement.",
        "against": "The same pattern appears in some cases with clear indexicals. So it may not show real disagreement.",
        "read": "MacFarlane 2005, The Assessment Sensitivity of Knowledge Attributions",
    },
    "CXNODISAGREE": {
        "for": "Suppose 'knows' picks out different relations in different contexts. Then the two sentences express compatible propositions.",
        "against": "Contextualists can appeal to metalinguistic disagreement about which standard to use. So some disagreement remains.",
        "read": "MacFarlane 2005, The Assessment Sensitivity of Knowledge Attributions",
    },
    "NOASSESSREL": {
        "for": "Standard semantics makes truth relative only to the context of use. Also, assessment sensitivity is hard to fit with norms of assertion.",
        "against": "Relativism about assessment explains data on retraction and disagreement. It does so for knowledge, taste and future contingents.",
        "read": "MacFarlane 2014, Assessment Sensitivity",
    },
    "CXANSWER": {
        "for": "In ordinary contexts the standard for 'knows' is low. So the closure argument from 'I have hands' works at that standard.",
        "against": "But once someone mentions the skeptical hypothesis, contextualism says we cannot truly assert this. That seems an odd kind of victory.",
        "read": "Cohen 1988, How to Be a Fallibilist; DeRose 1995, Solving the Skeptical Problem; Lewis 1996, Elusive Knowledge",
    },
    "INVARIANTANSWER": {
        "for": "Suppose the low-stakes sentence is true, and its truth does not shift with anyone's context. Then what it says holds: the speaker knows an ordinary fact about the world.",
        "against": "Skeptical invariantists say the low-stakes sentence is false, though useful to say. So it never gives knowledge of ordinary facts.",
        "read": "Hawthorne 2004, Knowledge and Lotteries; Unger 1975, Ignorance",
    },
    "DISQUOTATION": {
        "for": "Knowledge words seem to work like other words: if 'we know p' is true, we know p. Denying this makes ordinary reports of knowledge hard to trust.",
        "against": "Contextualists say this step fails for words whose content shifts with context, as 'I am here' does. The ordinary sentence is true, yet the skeptic's denial is true too.",
        "read": "Hawthorne 2004, Knowledge and Lotteries; DeRose 2009, The Case for Contextualism",
    },
    # A priori knowledge
    "MATHAP": {
        "for": "Mathematical proof needs no observation. Also, mathematical truths seem necessary, and experience cannot show necessity.",
        "against": "The indispensability argument says mathematics is confirmed as part of our best empirical theories.",
        "read": "Kant 1781, Critique of Pure Reason; Frege 1884, The Foundations of Arithmetic",
    },
    "EMPIRICISM": {
        "for": "Analyticity explains a priori knowledge without a mysterious faculty. We know such truths by knowing meanings.",
        "against": "Rationalists point to synthetic a priori truths, such as 'nothing is red and green all over'. Kant counted mathematics among them.",
        "read": "Ayer 1936, Language, Truth and Logic; BonJour 1998, In Defense of Pure Reason",
    },
    "MATHSYNTHETIC": {
        "for": "'7 + 5 = 12' is not true only because of the meaning of '7', '5' and 'plus': we must construct the sum. So mathematics adds to what its concepts contain.",
        "against": "Logicists and logical empiricists say mathematics follows from logic and definitions. Then it is analytic, and its a priori status needs no special faculty.",
        "read": "Kant 1781, Critique of Pure Reason; Frege 1884, The Foundations of Arithmetic; Ayer 1936, Language, Truth and Logic",
    },
    "APDISTINCTION": {
        "for": "Empiricists explain a priori knowledge by analytic truth, and Kant classifies it as analytic or synthetic. Both accounts need a principled line between the two.",
        "against": "Some rationalists hold that reason grasps necessary truths directly. Their account of the a priori does not use the analytic-synthetic line, which Quine doubted.",
        "read": "Quine 1951, Two Dogmas of Empiricism; BonJour 1998, In Defense of Pure Reason",
    },
    "REVISABLE": {
        "for": "Confirmation holism says statements face experience as a group. So any statement can be given up when an observation conflicts with the theory.",
        "against": "Some statements, such as the law of non-contradiction, seem needed for any revision at all. So they cannot rationally be revised.",
        "read": "Quine 1951, Two Dogmas of Empiricism",
    },
    "ANALYTICFIXED": {
        "for": "Suppose a statement is true only because of its meaning. Then no experience is relevant to it, so experience gives no reason to drop it.",
        "against": "Meanings can change because of experience, as with 'atom'. So it can be rational to revise a statement that was once analytic.",
        "read": "Quine 1951, Two Dogmas of Empiricism",
    },
    "APUNREV": {
        "for": "If a warrant does not depend on experience, it seems that experience cannot defeat it.",
        "against": "A priori warrant can be defeasible. A proof may seem sound, but empirical evidence of a calculation error can defeat it.",
        "read": "Kitcher 1980, A Priori Knowledge",
    },
    "CONCEPTLEARN": {
        "for": "Learning a concept seems to involve forming and confirming a hypothesis about its extension. But that hypothesis must already use the concept.",
        "against": "Concepts may be acquired by processes that are not inferences, such as bootstrapping or triggering. These are not hypothesis testing.",
        "read": "Fodor 1975, The Language of Thought",
    },
    "LEARNNATIVE": {
        "for": "Suppose no hypothesis can introduce a new primitive concept. Then primitive concepts must be present from the start.",
        "against": "Concepts may come from brute causal processes, such as locking onto a property. These are neither learning nor innate presence.",
        "read": "Fodor 1975, The Language of Thought; Fodor 1981, RePresentations",
    },
    "CONCEPTEMP": {
        "for": "Every concept can be traced to experience of the senses or of reflection. And blind people lack concepts of colour as seen.",
        "against": "Some concepts are logical, mathematical or causal, such as 'not' and 'all'. They do not seem to be copies of anything in experience.",
        "read": "Locke 1690, An Essay Concerning Human Understanding; Prinz 2002, Furnishing the Mind",
    },
    # Belief and credence
    "LOCKEAN": {
        "for": "The Lockean thesis explains belief as a rough summary of credence. So it needs only one kind of state.",
        "against": "The lottery and preface paradoxes show a problem. With a threshold, rational beliefs can be inconsistent.",
        "read": "Foley 1992, The Epistemology of Belief and the Epistemology of Degrees of Belief",
    },
    "CONJCLOSE": {
        "for": "Reasoning often combines beliefs. Someone who believes p and believes q but refuses 'p and q' would seem irrational.",
        "against": "When conjuncts combine, probability can drop below the threshold. The preface paradox shows this.",
        "read": "Makinson 1965, The Paradox of the Preface",
    },
    "CONSISTENT": {
        "for": "Belief aims at truth. If beliefs are inconsistent, at least one of them must be false.",
        "against": "In the preface case, an author rationally believes each statement in the book. The author also believes that some statement is false.",
        "read": "Makinson 1965, The Paradox of the Preface; Christensen 2004, Putting Logic in its Place",
    },
    "LOTTERYPARADOX": {
        "for": "Each ticket's chance of losing is above any threshold below one. So each belief 'ticket n loses' passes the threshold.",
        "against": "Many deny that a high chance of losing makes belief rational. Statistics alone cannot give knowledge that a ticket loses.",
        "read": "Kyburg 1961, Probability and the Logic of Rational Belief",
    },
    "BELIEFFIRST": {
        "for": "Ordinary reasoning and assertion work with all-or-nothing beliefs. So belief seems to be the basic state, and degrees of confidence come from it.",
        "against": "Degrees of confidence explain choice under risk better. On the Lockean view, belief is only credence above a threshold, so credence is more basic.",
        "read": "Harman 1986, Change in View; Ramsey 1926, Truth and Probability",
    },
    "THRESHOLDBASIC": {
        "for": "If to believe is just to have credence above a threshold, belief is built from credence. Then credence, not belief, is the more basic state.",
        "against": "The threshold thesis may only say which beliefs go with which credences. It need not say which state is built from the other.",
        "read": "Foley 1992, The Epistemology of Belief and the Epistemology of Degrees of Belief",
    },
    "BELIEFROUTE": {
        "for": "If belief is the basic state, credence must be some kind of belief. The natural candidate is belief about probabilities. Moon & Jackson 2020 defend this belief-first view.",
        "against": "A belief-first view may build credence from belief in another way, for example from how firmly a belief is held. Then credence need not be belief about probability.",
        "read": "Harman 1986, Change in View; Moon & Jackson 2020, Credence: A Belief-First Approach",
    },
    "NOPROBBELIEF": {
        "for": "Children and animals act with more or less confidence, without concepts of probability.",
        "against": "Credence may be a belief about evidential support or likelihood in a thin sense. That sense does not need complex concepts.",
        "read": "Christensen 2004, Putting Logic in its Place",
    },
    # Rational disagreement
    "REASONABLEDIS": {
        "for": "Juries, scientists and philosophers often disagree after sharing all evidence. It seems harsh to call all but one side irrational.",
        "against": "The uniqueness thesis says a body of evidence supports only one attitude. Otherwise belief could be arbitrary.",
        "read": "Rosen 2001, Nominalism, Naturalism, Epistemic Relativism; Kelly 2005, The Epistemic Significance of Disagreement",
    },
    "PERMLUCK": {
        "for": "Suppose two attitudes both fit the evidence. Then only upbringing or chance fixes which one a person has.",
        "against": "Rational standards, not luck, can choose the attitude. And different standards can each be reasonable.",
        "read": "White 2005, Epistemic Permissiveness; Schoenfield 2014, Permission to Believe",
    },
    "NOLUCK": {
        "for": "Suppose a pill could switch one's attitude to another rational one. Taking it would seem as good as reasoning, which is absurd.",
        "against": "Every believer has luck in their starting standards; no one can avoid it. This luck does not make the attitude irrational.",
        "read": "White 2005, Epistemic Permissiveness",
    },
    "EQUALWEIGHT": {
        "for": "Suppose a peer is as likely as oneself to be right. Then only one's own view favours oneself. So equal weight is fair.",
        "against": "The right-reasons view says the evidence still favours whoever judged it correctly. That person need not change their view.",
        "read": "Elga 2007, Reflection and Disagreement; Christensen 2007, Epistemology of Disagreement: The Good News",
    },
    "METADISAGREE": {
        "for": "Conciliationists and steadfast theorists are each other's peers. They disagree after sharing all the arguments.",
        "against": "One may deny that the two sides are peers on this question. Then the observation may not apply.",
        "read": "Elga 2010, How to Disagree about How to Disagree",
    },
    "SELFUNDERMINE": {
        "for": "There is peer disagreement about conciliationism itself. So conciliationism says to lower confidence in itself. Then it cannot be stable.",
        "against": "Conciliationists can exempt the rule from itself. Any basic epistemic rule must be exempt from undermining itself.",
        "read": "Elga 2010, How to Disagree about How to Disagree",
    },
    "PERMSTEAD": {
        "for": "Suppose the evidence allows both attitudes. Then the peer's disagreement shows only that the peer holds another rational attitude.",
        "against": "Even under permissivism, disagreement can be evidence of a reasoning error. Such evidence calls for a move toward the peer.",
        "read": "Kelly 2005, The Epistemic Significance of Disagreement",
    },
    # Sleeping Beauty
    "NOEVIDENCE": {
        "for": "Before sleep, Beauty knows she will wake at least once. So waking tells her nothing new about the coin.",
        "against": "On waking she learns a self-locating fact: 'I am awake now'. This fact is new and may be relevant to the coin.",
        "read": "Lewis 2001, Sleeping Beauty: Reply to Elga",
    },
    "NOCHANGE": {
        "for": "Conditionalization says credence changes only with new evidence. With no new evidence, her credence stays at one half.",
        "against": "Self-locating uncertainty can change rational credence, even when no uncentred evidence arrives. Elga: she gains no new uncentred evidence, but she does gain new centred evidence ('it is now Monday or Tuesday').",
        "read": "Lewis 2001, Sleeping Beauty: Reply to Elga",
    },
    "CENTERED": {
        "for": "Given tails, the two wakings feel exactly the same to her. So the principle of indifference gives each one half.",
        "against": "Indifference principles are well known to be unstable. And nothing else fixes credence over centred possibilities.",
        "read": "Elga 2000, Self-Locating Belief and the Sleeping Beauty Problem",
    },
    "MONDAYHALF": {
        "for": "Suppose the toss happens after the Monday waking. A fair coin not yet tossed should get one half.",
        "against": "Lewis's halfer view gives heads two thirds, given that it is Monday. Some accept this cost to keep one half on waking.",
        "read": "Elga 2000, Self-Locating Belief and the Sleeping Beauty Problem",
    },
    "THIRDER": {
        "for": "The two premises give equal credence to three cases: heads-Monday, tails-Monday and tails-Tuesday. So heads gets one third.",
        "against": "The thirder answer breaks the principle that credence changes only with new evidence. The halfer argument stresses this.",
        "read": "Elga 2000, Self-Locating Belief and the Sleeping Beauty Problem; Lewis 2001, Sleeping Beauty: Reply to Elga",
    },
    # Things in themselves
    "ANTINOMYTHESIS": {
        "for": "An infinite series cannot be completed by adding one member after another. So an infinite past could not have passed up to now.",
        "against": "Modern accounts of infinity show no contradiction in an infinite past with no first moment.",
        "read": "Kant 1781, Critique of Pure Reason",
    },
    "ANTINOMYANTITHESIS": {
        "for": "In empty time, no moment differs from another. So nothing could explain why the world started at one moment and not another.",
        "against": "If time starts with the world, there was no empty time before it. So the question 'why then?' does not arise.",
        "read": "Kant 1781, Critique of Pure Reason",
    },
    "GEOMETRY": {
        "for": "Geometrical proofs seem to prove necessary truths about all of space, without measurement.",
        "against": "Non-Euclidean geometry and general relativity show that the geometry of physical space is an empirical question.",
        "read": "Kant 1787, Critique of Pure Reason (2nd ed.)",
    },
    "GEOMETRYIDEAL": {
        "for": "A priori knowledge could be true of all objects only in one case. The mind itself must give the form in which objects appear.",
        "against": "The neglected-alternative objection: space may be our form of intuition and also a feature of things in themselves.",
        "read": "Kant 1783, Prolegomena to Any Future Metaphysics; Allison 1983, Kant's Transcendental Idealism",
    },
    "GEOMETRYAPRIORI": {
        "for": "This follows trivially. Knowing a priori which geometry space has is one case of a priori knowledge.",
        "against": "Only a denial that geometry gives knowledge would block it. A formalist view of geometry is one example.",
        "read": "Kant 1781, Critique of Pure Reason",
    },
    "ONLYFORMS": {
        "for": "Suppose space were also a feature of things in themselves. Then its a priori necessity would hold only by a lucky match.",
        "against": "The neglected-alternative objection: nothing shows that a form of intuition cannot also match how things are in themselves.",
        "read": "Kant 1781, Critique of Pure Reason; Trendelenburg 1840, Logische Untersuchungen; Allison 1983, Kant's Transcendental Idealism",
    },
    "KNOWINTUITION": {
        "for": "Concepts without intuitions are empty. Thought gives knowledge of an object only when sensibility gives that object.",
        "against": "Rationalists hold that pure reason can know objects without sensible intuition. Examples are God and the soul.",
        "read": "Kant 1781, Critique of Pure Reason",
    },
    "HUMILITY": {
        "for": "Suppose all our knowledge is of objects in space and time. If things in themselves lack those forms, we cannot know them.",
        "against": "We might know things in themselves by their relational or structural properties. Then we know something about them, though not their intrinsic nature.",
        "read": "Kant 1787, Critique of Pure Reason (2nd ed.); Langton 1998, Kantian Humility; Schopenhauer 1819, The World as Will and Representation",
    },
    "AFFECTION": {
        "for": "Sensations must have some cause outside our minds. The system makes things in themselves the source of what is given.",
        "against": "But causality is a category that is valid only for appearances. So applying it to things in themselves goes beyond the system's own limits.",
        "read": "Kant 1783, Prolegomena to Any Future Metaphysics; Jacobi 1787, David Hume on Faith",
    },
    "AFFECTKNOW": {
        "for": "To know that things in themselves cause sensations is to know a relational fact about them.",
        "against": "The doctrine of affection may be a thought, not a cognition. Then it is not knowledge in the strict sense.",
        "read": "Jacobi 1787, David Hume on Faith; Langton 1998, Kantian Humility",
    },
    # Propositions
    "QUANTIFIEDBELIEF": {
        "for": "The inference is clearly valid. Its validity is easy to explain if 'everything' ranges over what is said and believed.",
        "against": "Prosentential and substitutional readings of the quantifier explain the validity. They do this without any things that are believed.",
        "read": "Schiffer 2003, The Things We Mean; Prior 1971, Objects of Thought",
    },
    "PROPOSITIONSEXIST": {
        "for": "Objectual quantification over the that-clauses of belief reports is the simplest explanation of the inference.",
        "against": "Higher-order quantification can explain the inference. It does not treat that-clauses as names of objects.",
        "read": "Schiffer 2003, The Things We Mean; Prior 1971, Objects of Thought",
    },
    "PROPOSITIONKINDS": {
        "for": "These options cover the main views in the literature on what propositions are.",
        "against": "Other views exist, such as propositions as sets of truth-supporting circumstances, or as properties. So the list may not cover every option.",
        "read": "King 2007, The Nature and Structure of Content",
    },
    "HYPERINTENSIONAL": {
        "for": "A student can believe that two plus two is four without believing a deep theorem of arithmetic.",
        "against": "Coarse-grained theorists say what the student lacks is a belief about which sentence expresses the theorem. The student does not lack belief in the theorem itself.",
        "read": "Soames 1987, Direct Reference, Propositional Attitudes, and Semantic Content",
    },
    "COARSEWORLDS": {
        "for": "Every necessary truth is true at all worlds. So on the possible-worlds view, they are all the same set.",
        "against": "Possible-worlds theorists can add impossible worlds. These worlds separate necessary truths from each other.",
        "read": "Stalnaker 1984, Inquiry",
    },
    "UNITY": {
        "for": "An ordered list of an object and a property does not say anything by itself. Any truth condition must be given to it.",
        "against": "Primitivists hold that propositions represent by their own nature. This is a basic fact that needs no further explanation.",
        "read": "King 2007, The Nature and Structure of Content; Soames 2010, What Is Meaning?",
    },
    "STRUCTUREUNITY": {
        "for": "A proposition is true or false by its nature. If it is a structure, only its structure can explain this.",
        "against": "A structured proposition might represent through a relation to speakers or minds. That relation is not its structure alone.",
        "read": "King 2007, The Nature and Structure of Content",
    },
    "LEARNABILITY": {
        "for": "Finite learners understand infinitely many sentences. So meaning must be compositional, built from finitely many parts.",
        "against": "Compositional semantics may be about sentences only. Propositions could lack parts while sentences have them.",
        "read": "Davidson 1965, Theories of Meaning and Learnable Languages",
    },
    "SIMPLEUNLEARNABLE": {
        "for": "Suppose propositions have no parts. Then nothing in them matches the parts we understand, so the explanation does not apply.",
        "against": "The explanation could work through sentences or concepts, which have parts. The propositions they express could still be simple.",
        "read": "Davidson 1965, Theories of Meaning and Learnable Languages; Merricks 2015, Propositions",
    },
    "ACTSNOTTRUE": {
        "for": "Kinds of doing, such as running, are performed, not believed or asserted. Calling them true seems a category error.",
        "against": "Act-type theories say some act types have truth conditions that come from the act. Predicating redness of a rose is an example.",
        "read": "Soames 2010, What Is Meaning?; Hanks 2015, Propositional Content",
    },
    "ACTTRUTH": {
        "for": "Propositions are true or false. So if they are act types, some act types are true or false.",
        "against": "Act-type theorists can say propositions are true only in a derivative sense. Then act types are not true in the strict sense.",
        "read": "Soames 2010, What Is Meaning?",
    },
    # Semantic content
    "SEMANTICVIEWS": {
        "for": "The three views are minimalism, moderate contextualism and radical contextualism. They divide the options by how much context fixes content.",
        "against": "Indexical relativism and hybrid views put context sensitivity in other places. So the list may not cover every option.",
        "read": "Cappelen & Lepore 2005, Insensitive Semantics",
    },
    "CONTEXTSHIFT": {
        "for": "Painted leaves count as green for decorating, but not for a botanist. So the same sentence is true in one context and false in another.",
        "against": "Minimalists say the sentence has one thin content. Only what speakers assert with it changes with context.",
        "read": "Travis 1997, Pragmatics",
    },
    "SHIFTCONTENT": {
        "for": "Suppose truth value shifts with context while the facts stay fixed. The simplest explanation is that the content shifts.",
        "against": "Speech-act pluralism keeps one semantic content. It lets the asserted contents differ with context.",
        "read": "Recanati 2004, Literal Meaning; Cappelen & Lepore 2005, Insensitive Semantics",
    },
    "INSTABILITY": {
        "for": "Context-shifting arguments can be built for almost any expression. So there is no principled reason to stop at a limited list.",
        "against": "Linguistic tests, such as ellipsis and binding, may separate real context sensitivity from pragmatic effects.",
        "read": "Cappelen & Lepore 2005, Insensitive Semantics",
    },
    "COMMUNICATION": {
        "for": "Reports such as 'she said that the leaves are green' succeed across contexts. This needs a shared content.",
        "against": "Contextualists say communication needs only similar content, not the same content.",
        "read": "Cappelen & Lepore 2005, Insensitive Semantics",
    },
    "MINIMALKNOWS": {
        "for": "Minimalism lets only the obvious indexicals shift content. 'Knows' is not on that list.",
        "against": "Some argue that 'knows' passes the tests for context sensitivity. So a minimalist could add it to the list.",
        "read": "Cappelen & Lepore 2005, Insensitive Semantics",
    },
    # Theories of truth
    "TRUTHTHEORIES": {
        "for": "Three families cover the main theories in the literature: correspondence, deflationism and epistemic theories.",
        "against": "Pluralist, identity and primitivist theories of truth fall outside the three. So the list does not cover every option.",
        "read": "Horwich 1990, Truth",
    },
    "CORRESPONDNEGATIVE": {
        "for": "Suppose each truth corresponds to a fact. Then a negative truth needs a fact to correspond to, and no positive fact will do.",
        "against": "Totality facts, or the absence of truthmakers, can make negative truths true without negative facts.",
        "read": "Russell 1918, The Philosophy of Logical Atomism; Armstrong 2004, Truth and Truthmakers",
    },
    "NONEGATIVEFACTS": {
        "for": "Negative facts have no causal powers and seem to add too much to our ontology. The world contains what there is, not what there is not.",
        "against": "Without negative facts, correspondence theory needs another account of negative truths. Such accounts face problems of their own.",
        "read": "Molnar 2000, Truthmakers for Negative Truths",
    },
    "DEFLATIONTRANSPARENT": {
        "for": "Deflationism says truth is only a device for generalizing. This works only if 'S is true' can replace S.",
        "against": "The liar paradox shows that unrestricted transparency fails in classical logic. So deflationists may need a weaker principle.",
        "read": "Field 1994, Deflationist Views of Meaning and Content; Horwich 1990, Truth",
    },
    "TRUTHCONDITIONS": {
        "for": "Truth-conditional semantics explains how the meaning of a sentence depends on the meanings of its parts.",
        "against": "Use theories and inferentialism explain meaning by rules of use or inference, not by truth conditions.",
        "read": "Davidson 1967, Truth and Meaning",
    },
    "DEFLATIONMEANING": {
        "for": "One understands a T-schema instance only by understanding S. So the instances cannot explain what S means.",
        "against": "Deflationists can say the schema explains the meaning of 'true', and use explains the meaning of S. So there is no circle.",
        "read": "Dummett 1959, Truth; Field 1994, Deflationist Views of Meaning and Content",
    },
    "EPISTEMICKNOWABLE": {
        "for": "Suppose truth is ideal acceptance. Then every truth is accepted at the ideal end of inquiry, so it can be known.",
        "against": "Ideal acceptance need not be knowledge. Ideal inquiry could still go wrong, or never be finished.",
        "read": "Dummett 1959, Truth",
    },
    "KNOWABILITY": {
        "for": "The knowability paradox: to know 'p and no one knows p' one would have to know p. Then the conjunction would be false, so it is not knowable.",
        "against": "Restricting the knowability principle to statements that can be consistently known blocks the proof.",
        "read": "Fitch 1963, A Logical Analysis of Some Value Concepts; Edgington 1985, The Paradox of Knowability",
    },
    "UNKNOWNTRUTHS": {
        "for": "There are facts about the number of hairs on the heads of long-dead people. No human or other finite knower will ever know them.",
        "against": "Anti-realists deny that such statements have a determinate truth value apart from what can be known.",
        "read": "Williamson 2000, Knowledge and its Limits",
    },
    # Rule-following
    "MEANINGFIXED": {
        "for": "These candidate facts cover the options for what could make 'plus' mean addition and not quaddition.",
        "against": "Other candidates exist, such as the naturalness of properties or simplicity. They are not on the list.",
        "read": "Kripke 1982, Wittgenstein on Rules and Private Language; Lewis 1983, New Work for a Theory of Universals",
    },
    "NORMATIVITY": {
        "for": "If a word means addition, then the answer to '68 plus 57' ought to be 125. Meaning seems to give correctness conditions.",
        "against": "Correctness conditions are only semantic facts, not oughts. No obligation follows from meaning alone.",
        "read": "Kripke 1982, Wittgenstein on Rules and Private Language; Hattiangadi 2007, Oughts and Thoughts",
    },
    "NORMDISPOSITION": {
        "for": "Dispositions include errors, and they are finite. So they cannot fix which answers would be correct.",
        "against": "Dispositions under ideal conditions might exclude errors. Then they could fix the correct function.",
        "read": "Kripke 1982, Wittgenstein on Rules and Private Language; Boghossian 1989, The Rule-Following Considerations",
    },
    "INTERPRETREGRESS": {
        "for": "Any image or rule in the mind can be interpreted in many ways. So a further interpretation is needed, without end.",
        "against": "Some mental states, such as intentions, have content in themselves. They need no interpretation.",
        "read": "Wittgenstein 1953, Philosophical Investigations; Kripke 1982, Wittgenstein on Rules and Private Language",
    },
    "ISOLATEDRULES": {
        "for": "A castaway from birth could invent a system of signs and use it consistently. So a community seems unnecessary.",
        "against": "Without others, nothing separates the castaway following a rule from the castaway only seeming to follow one.",
        "read": "Blackburn 1984, The Individual Strikes Back; Baker & Hacker 1984, Scepticism, Rules and Language",
    },
    "COMMUNITYISOLATED": {
        "for": "Suppose correctness consists in agreement with others. Then someone who never had others has nothing to agree with.",
        "against": "The community view might let an isolated person mean things. This could hold if a community could take that person in.",
        "read": "Malcolm 1986, Nothing is Hidden; Kripke 1982, Wittgenstein on Rules and Private Language",
    },
    "FINITESTATE": {
        "for": "Any finite state is compatible with many functions. They agree on past cases but differ on new ones.",
        "against": "A finite state, such as knowing an algorithm, can fix an infinite function. A finite program does this.",
        "read": "Kripke 1982, Wittgenstein on Rules and Private Language",
    },
    "PRIMITIVEFINITE": {
        "for": "Suppose meaning is a basic state that fixes how the word applies. The speaker's mind is finite. So a finite state fixes infinitely many applications.",
        "against": "A primitivist could say the state is not a state of a finite mind in the relevant sense. Instead it is a unique kind of relation.",
        "read": "Kripke 1982, Wittgenstein on Rules and Private Language",
    },
    # Saying and showing
    "PICTURE": {
        "for": "The picture theory explains how a sentence can be understood without knowing if it is true. The sentence shows a possible arrangement.",
        "against": "Many meaningful sentences do not depict states of affairs. Examples are ethical, mathematical and modal sentences.",
        "read": "Wittgenstein 1921, Tractatus Logico-Philosophicus",
    },
    "FORMUNSAYABLE": {
        "for": "To depict a logical form, a sentence would need a form of its own outside logic. That is impossible.",
        "against": "Metalanguages and formal semantics describe logical form explicitly. They seem to do this without leaving logic.",
        "read": "Wittgenstein 1921, Tractatus Logico-Philosophicus",
    },
    "FORMSENSELESS": {
        "for": "Suppose having sense is depicting, and logical form cannot be depicted. Then sentences about logical form have no sense.",
        "against": "This step depends on the picture theory. The success of formal metalogic counts against that theory.",
        "read": "Wittgenstein 1921, Tractatus Logico-Philosophicus",
    },
    "SELFAPPLICATION": {
        "for": "The theory's own sentences are about logical form. So by its own standard, they lack sense.",
        "against": "The theory's sentences might be elucidations. This is a special use of language that the theory does not condemn.",
        "read": "Wittgenstein 1921, Tractatus Logico-Philosophicus",
    },
    "SENSELESSEMPTY": {
        "for": "If nonsense conveys nothing, there is no ineffable content. What cannot be said cannot be shown in some other way either.",
        "against": "Nonsense can still guide a reader to a new way of seeing. It is like a ladder, which one climbs and then throws away.",
        "read": "Ramsey 1931, The Foundations of Mathematics; Diamond 1991, The Realistic Spirit",
    },
    "INSIGHT": {
        "for": "Readers finish the picture theory understanding something new about representation and logic.",
        "against": "Resolute readings hold that the book gives no doctrine at all. It gives only the experience of recognizing nonsense as nonsense.",
        "read": "Diamond 1991, The Realistic Spirit",
    },
    # Idealism
    "VEILOFIDEAS": {
        "for": "The argument from illusion: in illusion and hallucination we perceive something. What we perceive is not the physical object.",
        "against": "Direct realism and disjunctivism say veridical perception relates the perceiver directly to the physical object.",
        "read": "Locke 1690, An Essay Concerning Human Understanding; Berkeley 1710, A Treatise Concerning the Principles of Human Knowledge",
    },
    "MINDINDEPENDENCE": {
        "for": "Common sense and science both treat objects as existing before and after anyone perceives them.",
        "against": "The master argument: we cannot conceive of an object that no one conceives. So mind-independence may be incoherent.",
        "read": "Berkeley 1710, A Treatise Concerning the Principles of Human Knowledge",
    },
    "VEILSKEPTIC": {
        "for": "Suppose only ideas are directly given. Then no inference to external objects can be checked, since we can never compare ideas with objects.",
        "against": "Inference to the best explanation can support belief in external objects as the causes of our ideas.",
        "read": "Berkeley 1710, A Treatise Concerning the Principles of Human Knowledge; Hume 1748, An Enquiry Concerning Human Understanding",
    },
    "UNPERCEIVED": {
        "for": "Objects show continuity. A fire left alone has burnt down when one returns. Its continued existence best explains this.",
        "against": "Perhaps objects exist only while perceived, and a fire left alone ceases and is re-created when seen. This is a gappy-existence idealism.",
        "read": "Berkeley 1713, Three Dialogues between Hylas and Philonous",
    },
    "PERCEIVEDBYGOD": {
        "for": "Suppose to be is to be perceived, and objects exist when no creature perceives them. Then some mind that is not a creature must perceive them.",
        "against": "Phenomenalism explains unperceived existence by counterfactual perception. It needs no actual perceiver.",
        "read": "Berkeley 1713, Three Dialogues between Hylas and Philonous",
    },
    "NOPERCEIVER": {
        "for": "There is no independent evidence of a mind that perceives unperceived objects. Parsimony counts against positing one.",
        "against": "Suppose idealism and continued existence are both true. Then a perceiving mind is the best explanation, so there is evidence for it.",
        "read": "Berkeley 1713, Three Dialogues between Hylas and Philonous",
    },
    "PERCEIVERISGOD": {
        "for": "Only an omniscient mind could perceive every object that no creature perceives. An omniscient mind is God.",
        "against": "Many minds that are not omniscient could share the work. So the omniscience need not be in a single mind.",
        "read": "Berkeley 1713, Three Dialogues between Hylas and Philonous",
    },
    # Answers to the skeptic
    "JUSTIFIEDNOTBIV": {
        "for": "Dogmatism says experience gives immediate justification for ordinary beliefs. These beliefs then justify denying skeptical hypotheses.",
        "against": "The underdetermination argument says our evidence fits the skeptical hypothesis equally well. So it cannot justify denying it.",
        "read": "Moore 1939, Proof of an External World; Pryor 2000, The Skeptic and the Dogmatist",
    },
    "TWOROUTES": {
        "for": "This is an instance of excluded middle. Either it rests on perceptual beliefs or it does not.",
        "against": "Few deny it. The disputes are about the two options.",
        "read": "Pryor 2000, The Skeptic and the Dogmatist; Wright 2004, Warrant for Nothing",
    },
    "NOTRANSMISSION": {
        "for": "To a doubter, the common-sense proof seems to beg the question. Perceptual warrant already assumes that skeptical scenarios do not hold.",
        "against": "Dogmatism says perceptual justification is immediate. It does not need earlier justification against skeptical hypotheses.",
        "read": "Wright 1985, Facts and Certainty; Wright 2002, (Anti-)Sceptics Simple and Subtle; Pryor 2004, What's Wrong with Moore's Argument?",
    },
    "THREESOURCES": {
        "for": "These options cover the main candidate sources: evidence, reliability and practical entitlement.",
        "against": "Another source might be a priori justification, or the content of the concepts involved, as in semantic arguments.",
        "read": "Wright 2004, Warrant for Nothing; White 2006, Problems for Dogmatism",
    },
    "UNDERDETERMINATION": {
        "for": "A brain in a vat would have exactly the same experiences. So the experiences cannot favour one hypothesis over the other.",
        "against": "The explanationist reply says that equal fit does not mean equal support. One hypothesis may explain the data better.",
        "read": "Descartes 1641, Meditations on First Philosophy; Brueckner 1994, The Structure of the Skeptical Argument",
    },
    "BESTEXPLANATION": {
        "for": "The real-world hypothesis explains the order of experience simply. The vat hypothesis must copy that order in a complicated way.",
        "against": "A skeptical hypothesis can copy the same explanatory structure. So the real world has no clear advantage.",
        "read": "Russell 1912, The Problems of Philosophy; Vogel 1990, Cartesian Skepticism and Inference to the Best Explanation",
    },
    "NOPROCESSALONE": {
        "for": "Internalists hold that justification must be available on reflection. So reliability alone cannot provide it.",
        "against": "Externalists deny the access condition. Many hold that reliable processes do justify without reflective evidence.",
        "read": "BonJour 1985, The Structure of Empirical Knowledge; Stroud 1994, Scepticism, 'Externalism', and the Goal of Epistemology",
    },
    "EVIDENCENOTRUST": {
        "for": "Suppose practical reasons never make belief rational. Then practical reasons for trust cannot make trust rational either.",
        "against": "Entitlement theorists say trust is not belief. So practical reasons can make trust rational, even if they cannot do this for belief.",
        "read": "Wright 2004, Warrant for Nothing",
    },
    "KNOWNEEDSNOTBIV": {
        "for": "Closure: suppose we know we have hands and know this entails we are not brains in vats. Then we are justified in believing we are not.",
        "against": "Tracking and relevant-alternatives theories reject this. On these theories, knowing ordinary facts does not need justification against skeptical hypotheses.",
        "read": "Wright 1985, Facts and Certainty; Pryor 2000, The Skeptic and the Dogmatist",
    },
    "ABDUCTIONNEEDSIBE": {
        "for": "The experiences fit both hypotheses. So only an explanatory virtue, such as simplicity, can make them favour one.",
        "against": "Higher starting probabilities might favour the real world. This needs no separate principle of explanatory inference.",
        "read": "Vogel 1990, Cartesian Skepticism and Inference to the Best Explanation",
    },
    "ACCESSNOPROCESS": {
        "for": "Suppose justification depends only on what reflection can tell. Then a process alone cannot justify; it must be accessible to reflection.",
        "against": "A reliable process can still justify on an internalist view. This needs the person to know by reflection that the process is reliable.",
        "read": "BonJour 1985, The Structure of Empirical Knowledge",
    },
    # Classical logic
    "EXPLOSION": {
        "for": "From A and not-A, disjunction introduction gives 'A or B'. Then disjunctive syllogism with not-A gives B, for any B.",
        "against": "Relevance and paraconsistent logics reject disjunctive syllogism or another step. And reasoning from inconsistent theories seems possible.",
        "read": "Anderson & Belnap 1975, Entailment; Priest 2006, In Contradiction",
    },
    "LIARCONTRADICTION": {
        "for": "Excluded middle says the liar is true or false. With the T-schema, each case leads to the other, so both hold.",
        "against": "Paracomplete theories drop excluded middle for the liar. They keep transparent truth without contradiction.",
        "read": "Priest 2006, In Contradiction; Field 2008, Saving Truth from Paradox",
    },
    "NOTRIVIALITY": {
        "for": "Suppose explosion holds and a contradiction is true. Then every statement follows from it, so every statement is true.",
        "against": "Few dispute this conditional. Dialetheists avoid triviality by denying explosion, not this step.",
        "read": "Priest 2006, In Contradiction",
    },
    "SORITESLEM": {
        "for": "Suppose 'every grain is tolerated' is false. Then classical logic gives a first grain whose removal turns a heap into a non-heap.",
        "against": "Few dispute this classical step. Supervaluationism accepts it, but denies that any one number is truly the cutoff.",
        "read": "Williamson 1994, Vagueness",
    },
    "EXCEPTIONALISM": {
        "for": "Laws of logic seem known by reflection alone. They are also used whenever theories are tested against experience.",
        "against": "Anti-exceptionalism says logic is chosen like a scientific theory. The criteria are abductive and include fit with empirical evidence.",
        "read": "Williamson 2017, Semantic Paradoxes and Abductive Methodology; Hjortland 2017, Anti-exceptionalism about Logic",
    },
    "REVISABLELOGIC": {
        "for": "If every statement is revisable, then the laws of logic are revisable too, since they are statements.",
        "against": "Revising logic because of experience uses logic. So some logical principles cannot be revised without circularity.",
        "read": "Quine 1951, Two Dogmas of Empiricism; Hjortland 2017, Anti-exceptionalism about Logic",
    },
}
