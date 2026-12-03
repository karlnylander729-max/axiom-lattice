"""Reasons for and against the ethics, political and social philosophy claims."""

REASONS = {}

# Moral realism (metaethics)
REASONS.update({
    "COGNIT": {
        "for": "Moral sentences act like statements of fact. They can be true or false. They work inside 'if' sentences and in valid arguments.",
        "against": "Moral judgments seem to move people to act in a way beliefs do not. So they may express attitudes, not beliefs (expressivism).",
        "read": "Smith 1994, The Moral Problem; Blackburn 1998, Ruling Passions",
    },
    "INTERNAL": {
        "for": "Suppose a person sincerely judges an act right but feels no pull toward it at all. That person seems not to understand the judgment.",
        "against": "The amoralist seems possible. This is a clear-headed person who judges an act wrong but feels no motivation to avoid it. Defeasible internalists also reject this strict claim: a judgment motivates only an agent who is not practically irrational.",
        "read": "Smith 1994, The Moral Problem; Brink 1989, Moral Realism and the Foundations of Ethics",
    },
    "BELIEFNOMOTIVE": {
        "for": "Beliefs try to match the world. Desires try to make the world match them. Only the second kind can move an agent (direction of fit).",
        "against": "Some beliefs seem able to move a rational agent with no desire behind them. An example is the belief that one has most reason to act.",
        "read": "Hume 1739, A Treatise of Human Nature; Smith 1994, The Moral Problem",
    },
    "MORALKNOW": {
        "for": "Some moral statements seem very certain, such as that torturing children for fun is wrong. They seem more certain than any premise of a sceptical argument against them.",
        "against": "People disagree deeply about morality. Also, moral beliefs came from evolution. Both facts suggest that these beliefs do not track any moral truth.",
        "read": "Mackie 1977, Ethics: Inventing Right and Wrong; Street 2006, A Darwinian Dilemma for Realist Theories of Value",
    },
    "KNOWREQ": {
        "for": "Knowledge is factive: one can only know what is true. So moral knowledge needs moral facts. If those facts depend on minds, the knowledge seems to be only about attitudes.",
        "against": "Constructivist and response-dependent views make moral truths depend on idealized attitudes. These views still allow real moral knowledge.",
        "read": "Korsgaard 1996, The Sources of Normativity; Street 2006, A Darwinian Dilemma for Realist Theories of Value",
    },
    "OPENQ": {
        "for": "Take any natural property N. A competent speaker can still sensibly ask whether N things are good. So good is not N (open question argument).",
        "against": "Water is H2O, but competent speakers do not find this obvious. So an open question does not show that two properties are different. Quasi-realists also say that some acts are wrong whatever anyone thinks, yet deny that this needs non-natural facts.",
        "read": "Moore 1903, Principia Ethica; Frankena 1939, The Naturalistic Fallacy; Blackburn 1993, Essays in Quasi-Realism",
    },
})

# Desert and punishment (punishment)
REASONS.update({
    "PUNISH": {
        "for": "Without punishment, it seems impossible to protect people from serious crime. Also, offenders would escape what they deserve.",
        "against": "Desert needs free will. If no one has free will, punishment is deliberate harm with no justification (penal abolition).",
        "read": "Hart 1968, Punishment and Responsibility; Pereboom 2001, Living without Free Will",
    },
    "GROUNDS": {
        "for": "Punishment is deliberate harm. There are two standard ways to justify harm: it is deserved, or it does good.",
        "against": "Mixed theories combine desert and good effects. Expressive and communicative theories justify punishment by its message of condemnation. Neither is pure desert or pure consequence.",
        "read": "Hart 1968, Punishment and Responsibility; Feinberg 1965, The Expressive Function of Punishment",
    },
    "RETDESERT": {
        "for": "Retribution says the guilty ought to suffer because of what they did. That is just the idea of basic desert.",
        "against": "Fair-play retributivism says punishment removes an unfair advantage the offender took. This needs no deep desert of the free-will kind.",
        "read": "Pereboom 2001, Living without Free Will",
    },
    "DESERTREQ": {
        "for": "People's acts come in the end from things outside them, such as genes and upbringing. It seems unfair to make them suffer for such acts.",
        "against": "Compatibilist views base desert on responsiveness to reasons. Agents can have this even if their characters come from outside sources.",
        "read": "G. Strawson 1994, The Impossibility of Moral Responsibility; Pereboom 2001, Living without Free Will",
    },
    "SCAPEGOAT": {
        "for": "In the sheriff case, framing one innocent person stops a riot that would kill many. If nothing but consequences counts, the frame is justified.",
        "against": "Rule consequentialism disagrees. A practice that allows framing the innocent has bad consequences once the risk of discovery counts, so no separate limit is needed.",
        "read": "Rawls 1955, Two Concepts of Rules; Smart & Williams 1973, Utilitarianism: For and Against",
    },
    "NORETLIMIT": {
        "for": "If consequences justify the practice of punishment, they should also settle who may be punished. A second, non-consequentialist principle would make the theory a patchwork.",
        "against": "The mixed theory separates two questions. Consequences give the general aim of punishment; fairness to each person limits who may be punished (retribution in distribution).",
        "read": "Hart 1968, Punishment and Responsibility; Rawls 1955, Two Concepts of Rules",
    },
    "NOSCAPEGOAT": {
        "for": "Punishment expresses blame. Blaming someone known to be innocent is a lie. It uses that person merely as a tool.",
        "against": "Some cases are extreme, such as framing one person to prevent thousands of deaths. There, an absolute ban seems to lead to disaster.",
        "read": "Rawls 1955, Two Concepts of Rules; Hart 1968, Punishment and Responsibility",
    },
    "NOMEANS": {
        "for": "The formula of humanity forbids using a person merely as a means. Desert makes the harm a response to the person's own will.",
        "against": "Punishment for deterrence uses the guilty as a means. But it need not use them merely as a means, if it stays within fair limits.",
        "read": "Kant 1785, Groundwork of the Metaphysics of Morals; Kant 1797, The Metaphysics of Morals (the right to punish); Hart 1968, Punishment and Responsibility",
    },
    "HARSHER": {
        "for": "Common moral practice and nearly all legal systems punish murder more than attempted murder. The harm done seems to add to the wrong, and greater harm can call for a greater penalty to deter it.",
        "against": "The person who attempts and the murderer chose and did the same things. Only luck separates them. So they seem equally blameworthy.",
        "read": "Nagel 1979, Mortal Questions",
    },
    "CONTROLDESERT": {
        "for": "Retribution punishes as much as the offender deserves, and desert follows blameworthiness. Suppose blameworthiness follows only what agents control. Outcomes are outside their control, so they cannot add to the deserved punishment.",
        "against": "Retribution may respond to the wrong done, not only to blameworthiness. And the wrong done can depend on outcomes.",
        "read": "Nagel 1979, Mortal Questions; Zimmerman 1987, Luck and Moral Responsibility",
    },
    "CONTROLP": {
        "for": "It seems unfair to blame people for what happened by chance. Excuses such as accident and compulsion all point to a lack of control.",
        "against": "Applied strictly, the control principle removes almost all responsibility. Character, circumstance and outcome are all outside control (moral luck).",
        "read": "Nagel 1979, Mortal Questions; Williams 1981, Moral Luck",
    },
})

# Harming one to save many (ethics)
REASONS.update({
    "ACTCONS": {
        "for": "If one outcome is better than another, it seems irrational to choose the worse one. Maximizing the good seems the core of practical reason.",
        "against": "Act consequentialism seems to allow killing one patient to save five others with her organs. It also seems to ignore the separateness of persons.",
        "read": "Smart & Williams 1973, Utilitarianism: For and Against; Scheffler 1982, The Rejection of Consequentialism",
    },
    "DEMAND": {
        "for": "Each extra sum given to effective aid does more good than its loss costs the giver. This stays true until the giver is nearly as poor as the poor.",
        "against": "More careful versions count the bad effects of burnout and lost earnings. So the best policy may leave the agent an ordinary life.",
        "read": "Singer 1972, Famine, Affluence, and Morality; Kagan 1989, The Limits of Morality",
    },
    "NODEMAND": {
        "for": "Agents have personal projects and relationships. These give them reason to live their own lives. Morality must leave room for this (agent-centred prerogative).",
        "against": "The drowning child case shows a strong duty to save when the cost is small. Distance seems morally irrelevant. So the demands add up.",
        "read": "Scheffler 1982, The Rejection of Consequentialism; Singer 1972, Famine, Affluence, and Morality",
    },
    "FOOTBRIDGE": {
        "for": "Pushing the man kills one and saves five. If there are no further effects, act consequentialism ranks that outcome higher.",
        "against": "Side effects may count too, such as fear of being used and loss of trust. Then act consequentialism may not favour pushing.",
        "read": "Thomson 1985, The Trolley Problem",
    },
    "NOPUSH": {
        "for": "Nearly everyone judges pushing wrong, and the judgment stays after careful thought. It holds across cultures and ages, which suggests it is not a passing bias.",
        "against": "Debunking arguments trace the judgment to an emotional response to close, personal force. Such a response has no moral weight.",
        "read": "Thomson 1985, The Trolley Problem; Foot 1967, The Problem of Abortion and the Doctrine of the Double Effect",
    },
    "CONSTRAINTS": {
        "for": "Intuitions about the surgeon and footbridge cases suggest a special duty for each agent. It is a duty not to harm, beyond any duty to minimize harm.",
        "against": "This is the paradox of deontology. If harming is bad, it seems irrational to forbid one harm that prevents more such harms.",
        "read": "Nozick 1974, Anarchy, State, and Utopia; Scheffler 1982, The Rejection of Consequentialism",
    },
    "CONSTRFB": {
        "for": "Pushing kills the man by direct force and uses him as a means. This is the core case that a constraint against harming forbids.",
        "against": "Some constraint theories forbid only intended harm. The pusher needs only the man's body in the way, not his death.",
        "read": "Thomson 1985, The Trolley Problem; Kamm 2007, Intricate Ethics",
    },
    "CONSTRNOTAC": {
        "for": "Act consequentialism says an act is right just when it brings the best outcome. This leaves no room for a ban on producing a better outcome.",
        "against": "An agent may rank outcomes from its own point of view (agent-relative). Such a ranking can give any constraint a consequentialist form (consequentializing).",
        "read": "Dreier 1993, Structures of Normative Theories; Brown 2011, Consequentialize This",
    },
    "PUNCONS": {
        "for": "Act consequentialism justifies every act by its outcomes. Punishment deters, protects and reforms, and these are good outcomes.",
        "against": "Punishment harms the punished. Some empirical findings suggest its costs may be greater than its deterrent good. Then the theory would oppose it.",
        "read": "Bentham 1789, An Introduction to the Principles of Morals and Legislation",
    },
})

# Moral luck (moral_luck)
REASONS.update({
    "CPBLAME": {
        "for": "If blame follows only what agents control, more blame can only come from more control.",
        "against": "Blame may also follow the quality of the will. This can differ between agents with the same control.",
        "read": "Nagel 1979, Mortal Questions",
    },
    "BLAMEDIFF": {
        "for": "We blame the negligent driver who kills a child more than an equally negligent driver who kills no one. Courts punish that driver more too (Nagel 1979). Agent-regret is a separate feeling, not blame (Williams 1981).",
        "against": "The two drivers were equally careless, and only luck separates them. So a difference in blame seems unfair.",
        "read": "Nagel 1979, Mortal Questions; Williams 1981, Moral Luck",
    },
    "SAMECONTROL": {
        "for": "The case sets it up so that the drivers made the same choices with the same care. Only the child's presence was different, and it was outside their control.",
        "against": "Real cases rarely match so closely. Some also argue that the lucky driver simply had no chance to show the same fault.",
        "read": "Nagel 1979, Mortal Questions",
    },
    "CPSOURCE": {
        "for": "Agents do not control the genes and upbringing that formed their characters. Their choices come from those characters (constitutive luck).",
        "against": "The control principle may need only control over choices, not over the sources of character. Compatibilists argue this.",
        "read": "Nagel 1979, Mortal Questions; G. Strawson 1994, The Impossibility of Moral Responsibility",
    },
})

# Distributive justice (justice)
REASONS.update({
    "MERIT": {
        "for": "Market income rewards effort and the value one gives to others. People seem to earn what they get by working for it.",
        "against": "Market income depends on luck, talent, inheritance and demand. The earner deserves none of these.",
        "read": "Miller 1999, Principles of Social Justice; Rawls 1971, A Theory of Justice",
    },
    "BASES": {
        "for": "Suppose the basis of a desert is itself luck. Then it seems unable to make the reward more than luck.",
        "against": "People deserve a prize for a race, though they did not deserve their legs. Desert needs some basis, not a deserved basis.",
        "read": "Nozick 1974, Anarchy, State, and Utopia; Rawls 1971, A Theory of Justice",
    },
    "LOTTERY": {
        "for": "No one does anything to earn their genes or early upbringing. Talents come from a natural lottery.",
        "against": "Talents must be developed by effort. So the developed talent may be partly deserved, even if the raw talent is not.",
        "read": "Rawls 1971, A Theory of Justice; Nozick 1974, Anarchy, State, and Utopia",
    },
    "INCOMEDESERT": {
        "for": "Merit views say people deserve income for their work in itself. It is not because rewarding work has good effects.",
        "against": "Income may be deserved only institutionally: it is a legitimate expectation under fair rules. That is not basic desert.",
        "read": "Rawls 1971, A Theory of Justice; Sher 1987, Desert",
    },
    "PATTERNED": {
        "for": "Justice seems to be about how much people get compared with each other. Principles of equality, need and desert all say this.",
        "against": "Historical entitlement theory disagrees: a holding is just if it came about by just steps, whatever the overall pattern. Rawls also denies it in another way: just rules for the basic structure make whatever results just.",
        "read": "Rawls 1971, A Theory of Justice; Nozick 1974, Anarchy, State, and Utopia",
    },
    "LIBERTY": {
        "for": "Suppose a person justly holds something. The right to hold it seems to include the right to give or trade it.",
        "against": "Just holding may mean holding under a just system of property rules. Such rules can limit transfer, as taxes and bans do.",
        "read": "Nozick 1974, Anarchy, State, and Utopia",
    },
    "LIBERTYUPSETS": {
        "for": "In the basketball case, many people freely pay a star player a small fee. The just starting pattern then changes into a new one.",
        "against": "Background institutions such as taxes can keep a pattern through stable rules. They need no case-by-case interference in transfers.",
        "read": "Nozick 1974, Anarchy, State, and Utopia; Cohen 1995, Self-Ownership, Freedom, and Equality",
    },
    "NOINTERFERE": {
        "for": "Constant interference to stop people giving what they hold to others seems to violate their liberty. It also violates their lives as agents.",
        "against": "Known, stable tax rules do not stop free exchange; they set its terms. So the interference may be neither constant nor unjust.",
        "read": "Nozick 1974, Anarchy, State, and Utopia; Rawls 1993, Political Liberalism",
    },
    "VEILSTRUCTURE": {
        "for": "The parties behind the veil choose principles for the basic structure of society, because its effects on people's lives are deep and present from birth.",
        "against": "Principles of justice may also apply to personal choices inside the rules, such as how hard the talented choose to work. Then they govern more than the basic structure.",
        "read": "Rawls 1971, A Theory of Justice; Rawls 1993, Political Liberalism",
    },
    "STRUCTUREPATTERN": {
        "for": "The difference principle ranks distributions by the position of the worst off. Keeping the basic structure in line with it seems to mean keeping an end-state pattern of holdings.",
        "against": "The principles judge the rules of the basic structure, not each holding. Under just rules, whatever distribution comes about is just (pure background procedural justice).",
        "read": "Nozick 1974, Anarchy, State, and Utopia; Rawls 1993, Political Liberalism",
    },
    "VEIL": {
        "for": "Behind the veil of ignorance, no one can bend principles toward their own position. So the choice models impartiality.",
        "against": "The veil hides facts about entitlement and history. So it can only produce end-state principles, and it begs the question.",
        "read": "Rawls 1971, A Theory of Justice; Nozick 1974, Anarchy, State, and Utopia",
    },
})

# Political authority (politics)
REASONS.update({
    "AUTONOMY": {
        "for": "A moral agent is responsible for what it does. Handing that judgment to another seems to give up moral agency itself.",
        "against": "Good judgment often recommends trusting experts or fair procedures. So a strict duty to rely only on oneself seems irrational.",
        "read": "Wolff 1970, In Defense of Anarchism; Raz 1986, The Morality of Freedom",
    },
    "AUTHORITY": {
        "for": "States solve coordination problems and supply public goods. People do better by following a just state than by their own judgment (service conception).",
        "against": "No standard ground of political obligation applies to most citizens of any real state. Such grounds include consent, fair play and gratitude.",
        "read": "Raz 1986, The Morality of Freedom; Simmons 1979, Moral Principles and Political Obligations",
    },
    "AUTONOMYNOAUTH": {
        "for": "A duty to obey means acting because one is commanded, whatever one judges. That conflicts with a duty always to act on one's own judgment.",
        "against": "An autonomous agent can judge that reason recommends obeying a legitimate authority. Then obedience can express autonomy.",
        "read": "Wolff 1970, In Defense of Anarchism; Raz 1986, The Morality of Freedom",
    },
    "CONSENT": {
        "for": "People are by nature free and equal. So no one has a right to command another unless that other person has agreed.",
        "against": "Authority may rest on the justice and benefits of an institution, without consent. Or it may rest on a natural duty to support just institutions.",
        "read": "Locke 1689, Second Treatise of Government; Rawls 1971, A Theory of Justice",
    },
    "NOCONSENT": {
        "for": "Most people never sign or say anything like a social contract. Staying in one's country is not free consent if leaving is hardly possible.",
        "against": "Tacit consent may be real consent even without explicit words. Examples are voting, accepting benefits or staying.",
        "read": "Hume 1748, Of the Original Contract; Simmons 1979, Moral Principles and Political Obligations",
    },
    "AUTONOMYSOURCE": {
        "for": "Suppose one's judgments come wholly from outside forces. Then acting on them seems no more one's own than obeying a command.",
        "against": "The duty of autonomy only asks agents to think for themselves. Compatibilist reasons-responsiveness can supply this.",
        "read": "Wolff 1970, In Defense of Anarchism; Kant 1785, Groundwork of the Metaphysics of Morals",
    },
})

# Weakness of will (action)
REASONS.update({
    "FORREASONS": {
        "for": "Agents explain their own and others' behaviour by reasons all the time. That practice seems necessary and successful.",
        "against": "Psychology finds that people often invent reasons after the fact (confabulation). So reasons may play no real role.",
        "read": "Anscombe 1957, Intention; Davidson 1963, Actions, Reasons, and Causes",
    },
    "REASONCAUSES": {
        "for": "An agent may have two reasons for an act but act on only one. So the 'because' in explaining acts seems causal.",
        "against": "Explanations by reasons may be teleological: they cite the goal of the act. Then the reason need not cause the act.",
        "read": "Davidson 1963, Actions, Reasons, and Causes; Anscombe 1957, Intention",
    },
    "REASONSMENTAL": {
        "for": "Only the agent's beliefs and desires are in the right place to cause behaviour. So reasons that cause must be those mental states.",
        "against": "Reasons may be facts in the world, such as that the house is on fire. Facts outside the mind are not mental states.",
        "read": "Davidson 1963, Actions, Reasons, and Causes; Dancy 2000, Practical Reality",
    },
    "CAUSALANALYSIS": {
        "for": "Suppose reasons cause acts. The simplest analysis then says that acting for a reason just is being caused by it.",
        "against": "Deviant causal chains show a problem. A reason can cause the very behaviour it favours without the agent acting for it.",
        "read": "Davidson 1973, Freedom to Act",
    },
    "DEVIANT": {
        "for": "A climber's desire to let go makes him so nervous that his grip loosens. The desire causes the letting go. Yet he does not let go intentionally.",
        "against": "Such cases may only show that the causal route must be of the right kind. A better account can say which kind.",
        "read": "Davidson 1973, Freedom to Act; Mele 1992, Springs of Action",
    },
    "DEVIANTNOSUFF": {
        "for": "In the climber case the reason causes the behaviour. Yet it is not an act done for that reason. So causation is not enough.",
        "against": "A causal theory can add that the reason must cause the act through the agent's guidance. This handles the deviant cases.",
        "read": "Davidson 1973, Freedom to Act; Mele 1992, Springs of Action",
    },
    "AKRASIA": {
        "for": "Common experience gives clear cases. One eats the dessert one judges one ought not to eat, while free and knowing better.",
        "against": "On closer view, such cases may involve a change of judgment at the moment of choice. Or they may involve compulsion, not free choice against judgment.",
        "read": "Davidson 1970, How Is Weakness of the Will Possible?; Watson 1977, Skepticism about Weakness of Will",
    },
    "WANTMOST": {
        "for": "Suppose an agent freely did something other than what it most desired. Then nothing in its mind would explain the choice.",
        "against": "The strength of a desire may only measure its motivational pull. An agent can act against its strongest desire by effort of will.",
        "read": "Davidson 1970, How Is Weakness of the Will Possible?",
    },
    "JUDGEWANT": {
        "for": "Sincerely judging one option better seems to involve favouring it. And favouring is a form of desire.",
        "against": "Judging good and being motivated can come apart. In depression and akrasia, people judge one option better without desiring it more.",
        "read": "Davidson 1970, How Is Weakness of the Will Possible?; Watson 1977, Skepticism about Weakness of Will",
    },
    "NOAKRASIAPRINC": {
        "for": "Weakness of will is freely doing what one judges worse. Given both premises, that is freely doing what one desires less. That never happens.",
        "against": "The conditional may hold. But the paradox can be blocked: read the better judgment as all-things-considered, not unconditional.",
        "read": "Davidson 1970, How Is Weakness of the Will Possible?",
    },
    "JUDGEMOTIV": {
        "for": "Moral judgments are judgments that some act is better. So if such judgments bring greater desire, moral judgments motivate.",
        "against": "Moral judgments may not be judgments of overall betterness. Then the step from 'better' to 'moral' may fail.",
        "read": "Smith 1994, The Moral Problem",
    },
})

# Population ethics (population)
REASONS.update({
    "PERSONAFFECT": {
        "for": "Morality seems to be about people. An outcome that is worse for no one seems to wrong no one. The slogan: making people happy, not making happy people.",
        "against": "The non-identity problem: choosing a worse-off child seems wrong. Yet that child would not exist otherwise, so it is worse for no one.",
        "read": "Narveson 1967, Utilitarianism and New Generations; Parfit 1984, Reasons and Persons",
    },
    "NONIDENTITY": {
        "for": "A child with a life worth living is not harmed by being conceived. The alternative for that child is never existing.",
        "against": "Wide person-affecting views compare the well-being of whoever would exist. So the worse choice is worse for the possible people as a group. Contractualists give another reply: the choice can be wrong though it is worse for no one.",
        "read": "Parfit 1984, Reasons and Persons; Boonin 2014, The Non-Identity Problem and the Ethics of Future People; Kumar 2003, Who Can Be Wronged?",
    },
    "WRONGCHOICE": {
        "for": "A woman conceives now, knowing her child will have a serious disability. Waiting a month would give a healthy child. She seems to choose wrongly.",
        "against": "Suppose the child's life is good and no one is harmed. Then the sense of wrong may confuse a bad outcome with a wrong.",
        "read": "Parfit 1984, Reasons and Persons; Boonin 2014, The Non-Identity Problem and the Ethics of Future People",
    },
    "AXIOLOGYTRADEOFF": {
        "for": "Impossibility theorems prove that no ranking of populations meets all of a short list of adequacy conditions. Each condition seems very plausible.",
        "against": "The theorems depend on their exact conditions. Weakening one, such as transitivity or completeness, may escape them.",
        "read": "Arrhenius 2000, An Impossibility Theorem for Welfarist Axiologies; Parfit 1984, Reasons and Persons",
    },
    "NOOTHER": {
        "for": "Each adequacy condition seems close to self-evident. One example: adding lives worth living does not make things much worse.",
        "against": "The impossibility theorems show that some intuitive condition must go. So insisting on all of them is inconsistent.",
        "read": "Arrhenius 2000, An Impossibility Theorem for Welfarist Axiologies",
    },
    "NOREPUGNANT": {
        "for": "Picture a huge population whose lives are barely worth living. It seems clearly worse than a large population of very good lives.",
        "against": "Intuitions about huge numbers are unreliable. Every other axiology has worse implications. So the conclusion may be acceptable.",
        "read": "Parfit 1984, Reasons and Persons; Huemer 2008, In Defence of Repugnance",
    },
    "IMPERSONAL": {
        "for": "Standard act consequentialism ranks outcomes by total or average good. It counts each person's good equally, from no one's point of view.",
        "against": "Person-affecting forms of consequentialism rank outcomes only by how they affect particular people.",
        "read": "Parfit 1984, Reasons and Persons",
    },
})

# Morality and divine command (euthyphro)
REASONS.update({
    "DCT": {
        "for": "Obligations seem to need someone who commands and to whom they are owed. A perfectly good God fits that role and explains morality's authority.",
        "against": "This is the Euthyphro dilemma. Does God command acts because they are right? Or are they right only because God commands them? The second seems to make morality arbitrary.",
        "read": "R. M. Adams 1999, Finite and Infinite Goods; Plato, Euthyphro 10a",
    },
    "COMMANDARBITRARY": {
        "for": "If God's command alone makes acts right, God could have commanded cruelty. Cruelty would then be right.",
        "against": "God's commands come from a nature that is necessarily good. So they are not arbitrary, even though they constitute obligation.",
        "read": "Plato, Euthyphro 10a; R. M. Adams 1973, A Modified Divine Command Theory of Ethical Wrongness; R. M. Adams 1999, Finite and Infinite Goods",
    },
    "NOTARBITRARY": {
        "for": "The wrongness of torturing innocents for fun seems not to depend on anyone's say-so. There is a reason behind it.",
        "against": "Error theory says moral statements have no grounding at all. Then morality in its strong sense fails, and arbitrariness is no special worry.",
        "read": "Mackie 1977, Ethics: Inventing Right and Wrong",
    },
    "DCTGOD": {
        "for": "If God's commands constitute obligations, then with no God there are no commands. So there are no obligations.",
        "against": "Some versions analyse obligation as what an ideal commander would command. This needs no actual God.",
        "read": "R. M. Adams 1999, Finite and Infinite Goods; Wielenberg 2014, Robust Ethics",
    },
    "DCTKNOW": {
        "for": "Suppose wrongness just is being forbidden by God. Then knowing an act is wrong seems to mean knowing God forbids it.",
        "against": "On the theory, one can know a property under one description without knowing its nature. People knew water before they knew it was H2O.",
        "read": "R. M. Adams 1999, Finite and Infinite Goods; Evans 2013, God and Moral Obligation",
    },
    "ATHEISTKNOW": {
        "for": "Atheists reliably judge that murder and cruelty are wrong. They give good reasons for this, much as believers do.",
        "against": "If moral facts depend on God, atheists may have only true moral beliefs. They may lack the justification that knowledge needs.",
        "read": "Wielenberg 2014, Robust Ethics",
    },
    "KCNOATHEIST": {
        "for": "Atheists deny that God exists. So they do not know anything about God's commands as God's commands.",
        "against": "Atheists may know God's commands under another description, as wrongness. They need not know that it is God's command.",
        "read": "R. M. Adams 1999, Finite and Infinite Goods",
    },
})

# The veil of ignorance (veil)
REASONS.update({
    "MAXIMIN": {
        "for": "The stakes are a whole life, and the parties cannot know probabilities. They cannot accept outcomes they could not endorse. So securing the worst case is wise.",
        "against": "Maximin rejects huge gains for all others if they cost the worst off a tiny loss. That seems irrational in nearly every other choice.",
        "read": "Rawls 1971, A Theory of Justice; Harsanyi 1975, Can the Maximin Principle Serve as a Basis for Morality?",
    },
    "VEILMAX": {
        "for": "Maximin picks the system with the best worst position. That is the difference principle, not the system with the highest total.",
        "against": "With equal probabilities instead of maximin, the same veil gives the average principle. So the veil alone does not pick the difference principle.",
        "read": "Rawls 1971, A Theory of Justice; Harsanyi 1975, Can the Maximin Principle Serve as a Basis for Morality?",
    },
    "CONSJUST": {
        "for": "Suppose the right act brings the best outcome, and the best outcome has the most total well-being. Then just institutions maximize well-being.",
        "against": "Justice may be a separate virtue of institutions, not just the right act of one person. So the step may fail.",
        "read": "Rawls 1971, A Theory of Justice; Mill 1861, Utilitarianism",
    },
    "WELFARIST": {
        "for": "In the end, only well-being matters, and each person's counts equally. So the best outcome has the most well-being, in total or on average.",
        "against": "Aggregation ignores the separateness of persons. A gain to some does not make up for a loss to others. So distribution matters.",
        "read": "Sidgwick 1874, The Methods of Ethics; Rawls 1971, A Theory of Justice",
    },
    "MAXIMINCOND": {
        "for": "When probabilities are known, expected value reasoning applies, and maximin wastes gains. Maximin fits only deep uncertainty.",
        "against": "Maximin may also be rational when the worst outcome is unacceptable and the gains above it matter little. This holds whatever the probabilities.",
        "read": "Rawls 2001, Justice as Fairness: A Restatement",
    },
    "EQUIPROB": {
        "for": "No information favours any position. So the principle of insufficient reason gives each position an equal chance.",
        "against": "Equal probabilities in total ignorance are arbitrary. The set of positions can be divided up in many ways.",
        "read": "Harsanyi 1975, Can the Maximin Principle Serve as a Basis for Morality?; Rawls 1971, A Theory of Justice",
    },
})

# The experience machine (hedonism)
REASONS.update({
    "HEDONISM": {
        "for": "Pleasure and pain seem good and bad in themselves. Something that never affects anyone's experience seems unable to affect their life.",
        "against": "The experience machine: most people would refuse a life of perfect simulated experience. This suggests that contact with reality matters too.",
        "read": "Feldman 2004, Pleasure and the Good Life; Nozick 1974, Anarchy, State, and Utopia",
    },
    "MACHINE": {
        "for": "The machine gives illusions in place of real achievement and real relationships. A person who plugs in does nothing and is no one in particular.",
        "against": "The refusal may come from status quo bias. People offered the chance to leave a machine life also often refuse.",
        "read": "Nozick 1974, Anarchy, State, and Utopia; Crisp 2006, Reasons and the Good; De Brigard 2010, If You Like It, Does It Matter If It's Real?",
    },
    "MACHINEHD": {
        "for": "The experiences inside and outside the machine are the same. So a reason to prefer reality must come from something other than experience.",
        "against": "The reason may concern others, such as one's family, or one's other values. It need not concern one's own well-being.",
        "read": "Nozick 1974, Anarchy, State, and Utopia",
    },
    "EXPNODEATHHARM": {
        "for": "When death comes, the person no longer exists to experience anything. So death brings no bad experience.",
        "against": "The deprivation account says death is bad because of what it takes away. It removes good experiences the person would have had.",
        "read": "Epicurus, Letter to Menoeceus; Nagel 1970, Death",
    },
})

# Double effect (double_effect)
REASONS.update({
    "SWITCH": {
        "for": "Turning the trolley saves five at the cost of one, without using anyone as a tool. Most people judge it permissible.",
        "against": "The one has a right not to be killed by the bystander's act. And killing one is worse than letting five die.",
        "read": "Foot 1967, The Problem of Abortion and the Doctrine of the Double Effect; Thomson 1985, The Trolley Problem",
    },
    "TROLLEYPROBLEM": {
        "for": "Both cases have the same numbers, so outcomes alone cannot separate them. Of the differences in how the harm comes about, the most cited is that the pushed man's body is used to stop the trolley, while the switch victim is not needed for the rescue.",
        "against": "Other differences may explain the cases. Examples are redirecting an existing threat versus creating a new one, or using personal force. Doing versus allowing does not separate them: in both cases the agent kills one.",
        "read": "Thomson 1985, The Trolley Problem; Kamm 2007, Intricate Ethics",
    },
    "DOUBLEEFFECT": {
        "for": "It explains many firm judgments. An example is the difference between terror bombing and tactical bombing with the same deaths.",
        "against": "The line between intended and merely foreseen harm is unstable. One can always describe the intention narrowly. For example, the pusher intends only that the man's body stop the trolley.",
        "read": "Quinn 1989, Actions, Intentions, and Consequences: The Doctrine of Double Effect; Foot 1967, The Problem of Abortion and the Doctrine of the Double Effect",
    },
    "LOOPCASE": {
        "for": "A short extra loop of track seems morally irrelevant. If turning is permissible in the switch case, it seems permissible here too.",
        "against": "In the loop, the one's body stopping the trolley is what saves the five. So the agent uses the one, as in the footbridge case.",
        "read": "Thomson 1985, The Trolley Problem; Kamm 2007, Intricate Ethics",
    },
    "LOOPMEANS": {
        "for": "Without the one on the loop, the trolley would come round and kill the five. So his being hit is how the five are saved.",
        "against": "The agent may intend only to turn the trolley away. The one being hit is foreseen. The agent would turn even if he were absent.",
        "read": "Thomson 1985, The Trolley Problem",
    },
    "DDEINTENT": {
        "for": "The doctrine separates harms by whether the agent intends them as ends or means. That is a feature of the agent's intention.",
        "against": "Some readings tie the doctrine to the causal structure of the act, not to the agent's mental state. Then permissibility need not depend on intention.",
        "read": "Quinn 1989, Actions, Intentions, and Consequences: The Doctrine of Double Effect; Scanlon 2008, Moral Dimensions",
    },
    "NOINTENT": {
        "for": "A doctor who gives a needed drug from bad motives does nothing impermissible. Intention affects the agent's character, not whether the act is permissible.",
        "against": "Some cases, such as terror and tactical bombing, differ morally. Yet they differ only in what the agent intends.",
        "read": "Thomson 1991, Self-Defense; Scanlon 2008, Moral Dimensions",
    },
    "SELFCOST": {
        "for": "Suppose one would refuse to bear a cost oneself for some end. It seems unfair to impose that cost on another for the same end.",
        "against": "Agents may have a special right to protect their own lives. This does not carry over to others. So the comparison does not fit.",
        "read": "Thomson 2008, Turning the Trolley",
    },
    "NOSACRIFICE": {
        "for": "Self-sacrifice for strangers is supererogatory, so the bystander may refuse it. Add the fairness premise: then he may not turn the trolley onto the one.",
        "against": "Most people firmly judge turning permissible. So they may reject the fairness premise sooner than the switch verdict.",
        "read": "Thomson 2008, Turning the Trolley",
    },
    "DDENOTAC": {
        "for": "If only outcomes count, two acts with the same deaths and survivors are equally good. It does not matter how the harm comes about.",
        "against": "Consequentializing can count harm done as a means as a worse feature of the outcome. So the denial is not forced.",
        "read": "Smart & Williams 1973, Utilitarianism: For and Against",
    },
    "DOINGALLOWING": {
        "for": "A surgeon may not kill one patient to give five others his organs, though five deaths are worse than one. The best explanation is that the duty not to kill is stronger than the duty to save.",
        "against": "A person who lets a child drown to inherit money seems as bad as one who drowns the child. So killing may not be worse than letting die in itself.",
        "read": "Foot 1967, The Problem of Abortion and the Doctrine of the Double Effect; Woollard 2015, Doing and Allowing Harm; Rachels 1975, Active and Passive Euthanasia",
    },
    "DDASWITCH": {
        "for": "A bystander who turns the trolley starts the motion that kills the one. One who does nothing only fails to save the five. So turning is killing to save, which the stronger duty forbids.",
        "against": "Turning redirects a threat that already exists, instead of starting a new one. Some argue that redirecting a threat is not killing in the sense the duty forbids.",
        "read": "Thomson 1985, The Trolley Problem; Thomson 2008, Turning the Trolley",
    },
})

# Virtue (virtue)
REASONS.update({
    "VIRTUERIGHT": {
        "for": "It ties rightness to a rich picture of good character and practical wisdom. It also explains why the same act can be right in one setting and wrong in another.",
        "against": "Some acts are right for non-virtuous people, yet a virtuous agent would never need to do them. Examples are apologizing for a vice or avoiding temptation.",
        "read": "Hursthouse 1999, On Virtue Ethics; Johnson 2003, Virtue and Right",
    },
    "VIRTUERIVAL": {
        "for": "If the virtuous agent defines rightness, rightness rests neither on outcomes nor on rules. So virtue ethics offers a third structure.",
        "against": "Virtues may themselves be defined by good outcomes or by respect for rules. Then virtue ethics is a derived account.",
        "read": "Anscombe 1958, Modern Moral Philosophy; Hursthouse 1999, On Virtue Ethics",
    },
    "DEONTOLOGY": {
        "for": "Common moral thought recognizes duties of promise-keeping, honesty and not harming. These hold even when breaking them would bring slightly better outcomes.",
        "against": "The paradox of deontology: suppose violations are bad. Then forbidding one violation that would prevent several of the same kind seems irrational.",
        "read": "Ross 1930, The Right and the Good; Kant 1785, Groundwork of the Metaphysics of Morals",
    },
    "DEONCONSTR": {
        "for": "Duties not to kill, lie or harm the innocent are central to deontology. Each binds the particular agent; it does not tell all agents to minimize such acts.",
        "against": "Some deontological views centre on duties to promote fairness or respect. They have no strong constraints against harming.",
        "read": "Nozick 1974, Anarchy, State, and Utopia; Scheffler 1982, The Rejection of Consequentialism",
    },
    "GUIDANCE": {
        "for": "Ethics is practical. A theory that only good people can apply gives no help to those who most need it.",
        "against": "A theory of what makes acts right may differ from a method for choosing. A true theory need not be usable by everyone.",
        "read": "Louden 1984, On Some Vices of Virtue Ethics; Railton 1984, Alienation, Consequentialism, and the Demands of Morality",
    },
    "NOGUIDE": {
        "for": "To ask what a virtuous agent would do, one must already know what courage or kindness demand. That is the very knowledge one lacks.",
        "against": "The virtue terms give many rules: do what is honest, do not do what is cruel. Also, one can ask virtuous people.",
        "read": "Louden 1984, On Some Vices of Virtue Ethics; Hursthouse 1999, On Virtue Ethics",
    },
    "SELFIMPROVE": {
        "for": "A person with a bad temper rightly avoids situations that provoke it. A liar rightly works to break the habit. A virtuous agent needs neither.",
        "against": "One can imagine the virtuous agent in the agent's situation, including the agent's vices. Then it would do those things.",
        "read": "Johnson 2003, Virtue and Right",
    },
    "VIRTUENOTSELF": {
        "for": "On the biconditional, an act is right only if a virtuous agent would characteristically do it. A virtuous agent never needs to do acts that correct its own vices.",
        "against": "Qualified versions count an act as right if a virtuous agent would advise it. This covers self-improvement.",
        "read": "Johnson 2003, Virtue and Right; Hursthouse 1999, On Virtue Ethics",
    },
    "CONSTRMIN": {
        "for": "Agent-relative constraints bind each agent with regard to its own acts. So they forbid a violation even when it would minimize violations by others.",
        "against": "A constraint might allow exceptions where one violation prevents many like it. Threshold deontology does this.",
        "read": "Nozick 1974, Anarchy, State, and Utopia; Kamm 2007, Intricate Ethics",
    },
    "PARADOX": {
        "for": "If what makes a violation wrong is its badness, two violations are worse than one. So doing one to prevent two should be right.",
        "against": "Constraints may concern what the victim may demand of the agent, not how bad violations are. Then the inference fails.",
        "read": "Scheffler 1982, The Rejection of Consequentialism; Kamm 2007, Intricate Ethics",
    },
})

# Moral principles (particularism)
REASONS.update({
    "HOLISM": {
        "for": "That an act gives pleasure is often a reason for it. But pleasure in another's pain is a reason against. The same holds for most features.",
        "against": "The cases can be described differently. The reason is pleasure in innocent things, and it always counts in favour (atomism).",
        "read": "Dancy 2004, Ethics Without Principles; McKeever & Ridge 2006, Principled Ethics",
    },
    "HOLISMPART": {
        "for": "If any feature's moral role can change with context, the defeaters and enablers seem open-ended. They seem too many for a finite list of principles.",
        "against": "Holism fits with finitely many principles if the defeaters and enablers can be listed, as in the default principles of McKeever & Ridge 2006.",
        "read": "Dancy 2004, Ethics Without Principles; McKeever & Ridge 2006, Principled Ethics",
    },
    "GENERALISM": {
        "for": "Moral thought aims at consistency and explanation. Moral learning seems to pick up general patterns that apply to new cases.",
        "against": "For centuries, attempts to state exceptionless moral principles have met counterexamples. This suggests such principles do not exist.",
        "read": "McKeever & Ridge 2006, Principled Ethics; Dancy 2004, Ethics Without Principles",
    },
    "SUPERVENIENCE": {
        "for": "Two acts alike in every natural respect cannot differ morally. Anyone who denied that would seem not to understand moral terms.",
        "against": "Strong non-naturalists accept supervenience but find it unexplained. Some argue the necessity is not conceptual.",
        "read": "Blackburn 1993, Essays in Quasi-Realism; Jackson 1998, From Metaphysics to Ethics",
    },
    "LEARNABLE": {
        "for": "Children learn moral words from a few examples. Then they apply them to endless new cases, and they widely agree.",
        "against": "Agreement may be shallow. In hard new cases, competent users disagree. So learning may not fix how the words apply.",
        "read": "Jackson, Pettit & Smith 2000, Ethical Particularism and Patterns",
    },
    "PATTERNS": {
        "for": "If learners go on in the same way from examples, they must follow a natural pattern. Stating that pattern gives a principle.",
        "against": "The pattern may be visible only through moral sensibility, and not statable in natural terms. Then it is no principle in the needed sense.",
        "read": "Jackson, Pettit & Smith 2000, Ethical Particularism and Patterns; McDowell 1979, Virtue and Reason",
    },
    "VIRTUEUNCODIFIABLE": {
        "for": "The virtuous agent responds to the whole situation through trained perception. Any rule drawn from its verdicts meets cases where it fails.",
        "against": "Uncodifiability may only show the limits of present knowledge, not the nature of virtue. Perception may still track general patterns.",
        "read": "McDowell 1979, Virtue and Reason; Hursthouse 1999, On Virtue Ethics",
    },
})

# Ought implies can (ought_can)
REASONS.update({
    "OIC": {
        "for": "It seems unfair and pointless to demand the impossible. Blame for failing to do the impossible seems misplaced.",
        "against": "Some agents disable themselves, such as by drinking before driving others. They still seem to owe what they can no longer do.",
        "read": "Kant 1785, Groundwork of the Metaphysics of Morals; Sinnott-Armstrong 1984, 'Ought' Conversationally Implies 'Can'",
    },
    "GUIDEOUGHT": {
        "for": "Moral oughts speak to agents as reasons for choice. An ought that could never enter deliberation would lose its point.",
        "against": "Evaluative oughts apply without guiding anyone, such as 'there ought to be no suffering'. So not all moral oughts guide.",
        "read": "Hare 1952, The Language of Morals",
    },
    "GUIDEOIC": {
        "for": "Deliberation chooses among options one can take. An impossible act is no option. So an ought to do it cannot guide.",
        "against": "An ought can guide indirectly. It can tell the agent to regret, compensate, or avoid such situations in the future.",
        "read": "Hare 1952, The Language of Morals; Sinnott-Armstrong 1984, 'Ought' Conversationally Implies 'Can'",
    },
    "SELFDISABLED": {
        "for": "A person promises to meet a friend, then travels too far away to return in time. That person still seems to owe the meeting and to wrong the friend.",
        "against": "The person ought now to apologize and compensate. The earlier wrong was making the promise impossible to keep, not the present failure.",
        "read": "Sinnott-Armstrong 1984, 'Ought' Conversationally Implies 'Can'",
    },
    "SELFDISABLEDOIC": {
        "for": "The self-disabled promisor cannot keep the promise, yet still ought to keep it. So ought does not imply can.",
        "against": "Ought-implies-can may be read with a time index. Then the agent ought to keep the promise at an earlier time, while it still could.",
        "read": "Sinnott-Armstrong 1984, 'Ought' Conversationally Implies 'Can'",
    },
    "WRONGDOING": {
        "for": "Murder, theft and cruelty are common. Nearly every moral view counts at least some of them as wrong.",
        "against": "Moral error theory says no act has the property of wrongness. So no one acts wrongly in the strict sense.",
        "read": "Mackie 1977, Ethics: Inventing Right and Wrong",
    },
    "OICLEEWAY": {
        "for": "Acting wrongly is failing to do what one ought. If one ought to have done otherwise, ought-implies-can says one could have.",
        "against": "Cases of a counterfactual intervener suggest an agent can be blameworthy without alternatives. This may carry over to wrongness.",
        "read": "Widerker 1991, Frankfurt on 'Ought Implies Can' and Alternative Possibilities; Haji 2002, Deontic Morality and Control",
    },
    "DILEMMAS": {
        "for": "Some cases force a choice between two of one's children. The agent seems to do wrong whatever it does, and rightly feels remorse.",
        "against": "Remorse can fit even when there is no wrongdoing, as agent-regret shows. The dilemma may only be a conflict of weighty reasons.",
        "read": "Williams 1965, Ethical Consistency; Marcus 1980, Moral Dilemmas and Consistency",
    },
    "AGGLOMERATION": {
        "for": "If one ought to keep each of two promises, it seems one ought to keep both. Obligations seem to combine like conjunctions.",
        "against": "Where doing both is impossible, agglomeration gives an ought to do the impossible. That is a reason to reject it in exactly those cases.",
        "read": "Williams 1965, Ethical Consistency; McConnell 1978, Moral Dilemmas and Consistency in Ethics",
    },
    "OICDILEMMA": {
        "for": "In a dilemma, one ought to do A and ought to do B. Agglomeration gives an ought to do both. Ought-implies-can then says one can do both, which is false.",
        "against": "The logic is valid. So those who defend dilemmas reject one premise, most often agglomeration, not the conditional itself.",
        "read": "Williams 1965, Ethical Consistency; McConnell 1978, Moral Dilemmas and Consistency in Ethics",
    },
})

# Normative concepts (normative)
REASONS.update({
    "SOMEBASIC": {
        "for": "Definitions cannot go on forever without circles. So some normative concept must be the base for defining the others.",
        "against": "Several normative concepts may be equally basic and defined only together. Such a circle can still be informative.",
        "read": "Scanlon 1998, What We Owe to Each Other; Chappell 2012, Fittingness: The Sole Normative Primitive",
    },
    "BUCKPASSING": {
        "for": "Once the features of a good thing are given, its goodness seems to add no further reason. The reasons come from the features (buck-passing).",
        "against": "The wrong kind of reasons problem: a demon can give reasons to admire what is not admirable. So value is not just having features that give reasons.",
        "read": "Scanlon 1998, What We Owe to Each Other; Rabinowicz & Rønnow-Rasmussen 2004, The Strike of the Demon",
    },
    "OUGHTREASON": {
        "for": "Deliberating about what one ought to do just is weighing the reasons for and against the options. So ought seems to be a verdict on the reasons.",
        "against": "Ought may come first. A reason could be whatever explains why one ought. That defines reasons in terms of ought.",
        "read": "Parfit 2011, On What Matters; Broome 2013, Rationality Through Reasoning",
    },
    "REASONEXPLAIN": {
        "for": "A reason seems to be a fact that counts in favour of an act. Counting in favour can be analysed as a role in explaining an ought.",
        "against": "Reasons that are outweighed explain no ought at all. So the analysis must use a pro tanto ought, which may just be a reason again.",
        "read": "Broome 2004, Reasons; Broome 2013, Rationality Through Reasoning",
    },
    "WRONGKIND": {
        "for": "The threat makes admiring the demon better for the agent. That is a reason to admire, though the demon has no merit.",
        "against": "The threat may only give a reason to desire to admire, or to bring about admiration. It need not give a reason to admire itself.",
        "read": "Rabinowicz & Rønnow-Rasmussen 2004, The Strike of the Demon",
    },
    "WKRFIT": {
        "for": "Right-kind reasons differ from incentives in one way: they show that the attitude fits its object. So fit comes before reasons.",
        "against": "Right-kind reasons may be marked out in other ways, with no appeal to fit. For example, they may be reasons a person can reason from.",
        "read": "Chappell 2012, Fittingness: The Sole Normative Primitive; McHugh & Way 2016, Fittingness First",
    },
    "FITACTS": {
        "for": "Attitudes such as admiration and fear can fit their objects. But acts are not responses to objects, so they cannot fit or fail to fit.",
        "against": "Acts may fit situations, as acts that express gratitude fit a kindness. Or ought may be defined from fitting intentions.",
        "read": "McHugh & Way 2016, Fittingness First",
    },
    "CONSPRIORITY": {
        "for": "Act consequentialism first ranks outcomes as better or worse. It then defines the right act as the one that brings the best. So ought comes later.",
        "against": "Defining right from good still leaves a question open. Good may itself be defined from reasons or fit. So ought may not be basic either way.",
        "read": "Rawls 1971, A Theory of Justice; Sidgwick 1874, The Methods of Ethics",
    },
})

# Meaning of life (meaning_of_life)
REASONS.update({
    "MEANINGFUL": {
        "for": "Lives given to love, art or reducing suffering seem clear cases of meaning. Nearly every theory counts some lives as meaningful.",
        "against": "Meaning may need objective value or cosmic significance. If neither exists, then no life is meaningful (nihilism).",
        "read": "Wolf 2010, Meaning in Life and Why It Matters; Metz 2013, Meaning in Life",
    },
    "SISYPHUS": {
        "for": "Suppose meaning comes only from engagement with what one does. Then Sisyphus, engaged with his stone, has all the meaning there is.",
        "against": "A subjective view may need more than loving the activity. For example, the person may need to have chosen the activity.",
        "read": "Taylor 1970, Good and Evil; Wolf 2010, Meaning in Life and Why It Matters",
    },
    "NOTSISYPHUS": {
        "for": "Rolling a stone forever toward no end seems pointless, whatever the roller feels. Loving a worthless task does not make it worthwhile.",
        "against": "It seems arrogant to judge a life meaningless when the person living it finds it fulfilling.",
        "read": "Wolf 2010, Meaning in Life and Why It Matters; Taylor 1970, Good and Evil",
    },
    "NOOBJVALUE": {
        "for": "Objective values would be queer things, unlike anything else. Knowing them would need a strange faculty (argument from queerness). So nothing has objective value, and no life can engage with it.",
        "against": "Objective values seem no more mysterious than other normative facts, such as epistemic reasons. The sceptic also uses those.",
        "read": "Mackie 1977, Ethics: Inventing Right and Wrong; Shafer-Landau 2003, Moral Realism: A Defence",
    },
    "COSMICNEED": {
        "for": "From the point of view of the universe, some lives make no lasting difference. Such a life seems to lack the point that meaning needs.",
        "against": "Meaning may be relative to human standards, such as importance within a family or a craft. This needs no cosmic point of view.",
        "read": "Nagel 1971, The Absurd; Wolf 2010, Meaning in Life and Why It Matters",
    },
    "COSMIC": {
        "for": "The universe is huge and old. In a few billion years, nothing humans do will leave a trace.",
        "against": "If nothing matters from the cosmic view, nothing fails to matter either. Size and duration do not fix value.",
        "read": "Nagel 1971, The Absurd",
    },
    "GODNEED": {
        "for": "Only a source of value beyond the natural world seems able to give life a purpose. Such a purpose is one that death and time cannot undo.",
        "against": "Many lives without belief in God seem meaningful through love and work. Also, a purpose given by another may not give meaning.",
        "read": "Tolstoy 1882, A Confession; Cottingham 2003, On the Meaning of Life",
    },
    "MEANINGGOD": {
        "for": "If meaning needs God and some lives are meaningful, God must be there to give it. A need that nothing meets is not met.",
        "against": "Some say meaning needs only the idea of God, or a life lived as if God exists. Then meaning does not show that God exists.",
        "read": "Tolstoy 1882, A Confession; Metz 2013, Meaning in Life",
    },
    "GODVALUE": {
        "for": "The main theistic argument is that God is the source of objective value. Without that value, meaning would rest only on what people care about.",
        "against": "Some theists say God gives meaning in other ways: through immortality, so that death does not undo what we do, or through a purpose God gives.",
        "read": "Cottingham 2003, On the Meaning of Life; Metz 2013, Meaning in Life",
    },
    "NOGODVALUE": {
        "for": "Pain would be bad and kindness good even if no God existed. Their value seems to come from what they are, not from anyone's will.",
        "against": "Objective value seems strange in a world of only natural facts. God's nature may be the best ground for it (the moral argument).",
        "read": "Wielenberg 2005, Value and Virtue in a Godless Universe; R. M. Adams 1999, Finite and Infinite Goods",
    },
})

# Well-being (wellbeing)
REASONS.update({
    "THREEVIEWS": {
        "for": "The three views cover the options. Well-being depends on how life feels, on getting what one desires, or on goods independent of both.",
        "against": "Some views fit none of the three exactly. Examples are hybrid views, such as enjoying objective goods, and perfectionism or eudaimonism.",
        "read": "Parfit 1984, Reasons and Persons; Fletcher 2013, A Fresh Start for the Objective-List Theory of Well-Being",
    },
    "STRANGER": {
        "for": "The stranger's recovery never touches my life in any way. So it seems strange to count it as a gain to me.",
        "against": "One's life may go better when one's aims succeed, even if one never knows. So an author's life may go better if the book helps people after death.",
        "read": "Parfit 1984, Reasons and Persons",
    },
    "DESIRESTRANGER": {
        "for": "The unrestricted desire theory counts any satisfied desire as a gain. The desire for the stranger's recovery is satisfied.",
        "against": "Restricted versions count only desires about one's own life. This leaves out the stranger case.",
        "read": "Parfit 1984, Reasons and Persons",
    },
    "RESONANCE": {
        "for": "Suppose something leaves a person cold, now and always. It would be alienating to call it good for that person (resonance constraint).",
        "against": "Some goods seem good for a person even if depression stops that person ever caring. Examples are knowledge and friendship.",
        "read": "Railton 1986, Facts and Values; Fletcher 2013, A Fresh Start for the Objective-List Theory of Well-Being",
    },
    "LISTALIEN": {
        "for": "On the objective list view, some things are good for a person by definition. This holds whether or not the person desires or enjoys them.",
        "against": "Hybrid list views include enjoyment or endorsement in each good. So they avoid goods the person would never care about.",
        "read": "Railton 1986, Facts and Values; Fletcher 2013, A Fresh Start for the Objective-List Theory of Well-Being",
    },
})

# Capital punishment (capital)
REASONS.update({
    "CAPITAL": {
        "for": "Some crimes, such as the deliberate murder of many people, seem very grave. For them, only death seems a proportionate response.",
        "against": "Every execution system kills some innocent people. It falls unequally on the poor and on minorities. Life imprisonment protects society just as well.",
        "read": "van den Haag 1986, The Ultimate Punishment: A Defense; Nathanson 1985, Does It Matter If the Death Penalty Is Arbitrarily Administered?",
    },
    "DESERVEDEATH": {
        "for": "Proportional retribution says the punishment should match the crime. Only death matches the taking of a life (lex talionis).",
        "against": "Proportionality needs only a scale where the worst crimes get the worst punishments. The punishment need not copy the crime.",
        "read": "Kant 1797, The Metaphysics of Morals; Nathanson 1985, Does It Matter If the Death Penalty Is Arbitrarily Administered?",
    },
    "DEATHDESERT": {
        "for": "If a person deserves a punishment, giving it wrongs no one. So the state may give the murderer what the murderer deserves.",
        "against": "Desert gives a reason, but not a permission. The state may lack authority to kill, and the risk of error can forbid it.",
        "read": "Kant 1797, The Metaphysics of Morals",
    },
    "DESERTBASIC": {
        "for": "Retributivists say murderers deserve death because of what they did, whatever the effects of executing them.",
        "against": "Desert of death may only be institutional: a matter of what a just system says. It need not be a fact that exists before law.",
        "read": "Kant 1797, The Metaphysics of Morals",
    },
    "WRONGFULEXEC": {
        "for": "Studies estimate that a few percent of people sentenced to death are innocent. Every human system of trials makes errors.",
        "against": "Stricter standards of proof could make wrongful execution very rare. The rate depends on how the system is designed.",
        "read": "Gross et al. 2014, Rate of False Conviction of Criminal Defendants Who Are Sentenced to Death",
    },
    "IRREVERSIBLE": {
        "for": "Prison sentences can be cut short, and errors compensated, when they come to light. An execution cannot, so its errors are total and final.",
        "against": "Many permissible policies, such as driving or war, will predictably kill some innocents. So irreversible risk alone cannot forbid a policy.",
        "read": "van den Haag 1986, The Ultimate Punishment: A Defense",
    },
    "DETERRENT": {
        "for": "Death is the most feared punishment. Some econometric studies found that each execution prevented several murders.",
        "against": "Later reviews find those estimates fragile. Murder rates do not differ consistently between places with and without capital punishment.",
        "read": "Ehrlich 1975, The Deterrent Effect of Capital Punishment; Donohue & Wolfers 2005, Uses and Abuses of Empirical Evidence in the Death Penalty Debate",
    },
    "CONSEQPUNISH": {
        "for": "All punishment is harm. Harm is justified only if it prevents greater harm through deterrence, protection or reform.",
        "against": "Pure consequentialism seems to justify punishing the innocent, or over-punishing the guilty, when that would deter.",
        "read": "Bentham 1789, An Introduction to the Principles of Morals and Legislation; Hart 1968, Punishment and Responsibility",
    },
    "DETERCAP": {
        "for": "Suppose saving innocent lives justifies punishment. If execution saves more lives than life imprisonment, it gives the better outcome.",
        "against": "The deterrent gain must also outweigh wrongful executions and other costs. So better deterrence alone may not be enough.",
        "read": "van den Haag 1986, The Ultimate Punishment: A Defense",
    },
})

# Eating animals (animals)
REASONS.update({
    "SUFFERCOUNTS": {
        "for": "Pain is bad for whoever feels it. Species membership seems as morally irrelevant to that as race or sex (speciesism).",
        "against": "Indirect duty views say duties concern only rational beings. On these views, cruelty to animals is wrong only by its effects on people.",
        "read": "Singer 1975, Animal Liberation; Carruthers 1992, The Animals Issue",
    },
    "HUMANSTATUS": {
        "for": "Infants and people with severe cognitive disability can suffer. It seems clearly wrong to cause them pain for trivial ends.",
        "against": "Their status may be indirect. It may come from relationships with rational humans, or from belonging to a rational kind.",
        "read": "Singer 1975, Animal Liberation; McMahan 2002, The Ethics of Killing: Problems at the Margins of Life",
    },
    "MARGINALCASES": {
        "for": "Any feature, such as reason or language, that leaves out animals also leaves out some humans. So consistency forces a choice.",
        "against": "Some differences may be morally relevant. Examples are belonging to a kind whose typical members are rational, or special relations among humans.",
        "read": "Singer 1975, Animal Liberation; Regan 1983, The Case for Animal Rights",
    },
    "FACTORYFARMS": {
        "for": "Most chickens and pigs, and many cattle, are raised in intensive systems. These involve close confinement, mutilations and frequent health problems.",
        "against": "Animal care standards differ greatly by country and producer. Some meat comes from pasture, with much less suffering.",
        "read": "Singer 1975, Animal Liberation",
    },
    "NONECESSITY": {
        "for": "Major dietetic associations state that well-planned vegetarian and vegan diets are healthy at all stages of life.",
        "against": "Some people live in poverty or food deserts, or have some medical conditions. For them, a healthy diet without meat may be hard to achieve.",
        "read": "Engel 2000, The Immorality of Eating Meat",
    },
    "NEEDLESSHARM": {
        "for": "Most people accept that causing animals to suffer for trivial ends is wrong. Taste pleasure is such an end when health needs no meat.",
        "against": "The step from causing suffering to supporting it by buying may fail. One's buying may make no difference.",
        "read": "Engel 2000, The Immorality of Eating Meat; Norcross 2004, Puppies, Pigs, and People",
    },
    "OMNIVORE": {
        "for": "Eating meat is a natural part of human life and culture. Humanely raised meat may give animals good lives that would not otherwise exist.",
        "against": "Most meat actually sold comes from factory farms. Causing great suffering for taste seems wrong if animal suffering counts.",
        "read": "Norcross 2004, Puppies, Pigs, and People; Carruthers 1992, The Animals Issue",
    },
    "MAKESDIFF": {
        "for": "An act seems wrong because of its effects. An act that changes nothing seems to wrong no animal.",
        "against": "One may act wrongly by complicity, or by joining a harmful practice, even without making a difference.",
        "read": "Kagan 2011, Do I Make a Difference?",
    },
    "NODIFF": {
        "for": "Supply chains have slack and waste. So one fewer purchase rarely changes any order placed with a farm.",
        "against": "The expected difference argument: each purchase has a small chance of crossing an order threshold. Crossing it affects many animals.",
        "read": "Budolfson 2019, The Inefficacy Objection to Consequentialism and the Problem with the Expected Consequences Response; Kagan 2011, Do I Make a Difference?",
    },
    "FLOANIMALS": {
        "for": "Suppose killing is wrong because it takes away valuable future experiences. Then an animal with a valuable future loses something of the same kind.",
        "against": "The wrong of killing may need a future like ours in the strict sense, with plans and projects. Most animals lack this.",
        "read": "Marquis 1989, Why Abortion Is Immoral; McMahan 2002, The Ethics of Killing: Problems at the Margins of Life",
    },
    "VEGANBRIDGE": {
        "for": "Laying hens and dairy cows often suffer in confinement. Male chicks and calves are killed. Animals that stop producing end up as meat.",
        "against": "In principle, egg and dairy production need not kill or confine animals. Small farms may avoid most of the suffering.",
        "read": "Singer 1975, Animal Liberation",
    },
    "LACTOOVO": {
        "for": "Eggs and milk can be taken without killing. So they seem morally different from meat.",
        "against": "Commercial egg and dairy production kills male young and worn-out animals. It often causes as much suffering as meat.",
        "read": "Singer 1975, Animal Liberation; Regan 1983, The Case for Animal Rights",
    },
})

# Abortion (abortion)
REASONS.update({
    "PERMISSIBLE": {
        "for": "An early fetus lacks consciousness and interests of its own. Forcing a woman to continue a pregnancy places great burdens on her body and life.",
        "against": "The fetus may be a human being with a valuable future. If so, killing it seems seriously wrong, however the pregnancy came about.",
        "read": "Thomson 1971, A Defense of Abortion; Marquis 1989, Why Abortion Is Immoral",
    },
    "FUTURELIKEOURS": {
        "for": "It explains why killing adults is wrong and why killing the young is worse. It also explains why killing the temporarily unconscious is still wrong.",
        "against": "The time-relative interest account disagrees. The loss matters less when the being has weak psychological ties to its own future.",
        "read": "Marquis 1989, Why Abortion Is Immoral; McMahan 2002, The Ethics of Killing: Problems at the Margins of Life",
    },
    "FLOFETUS": {
        "for": "Suppose each of us is a human organism. The organism that was once a fetus later has our future. So the fetus has that future too.",
        "against": "Being the same organism may not be enough. A future may be like ours only for a being that is linked to it by memory and mind, and an early fetus has no mind yet.",
        "read": "Marquis 1989, Why Abortion Is Immoral; McMahan 2002, The Ethics of Killing: Problems at the Margins of Life",
    },
    "KILLWRONG": {
        "for": "A seriously wrong killing is impermissible unless a weighty justification applies, such as self-defense. Most abortions lack one.",
        "against": "The bodily rights argument disagrees. Killing can be permissible when it is the only way to stop another using one's body.",
        "read": "Marquis 1989, Why Abortion Is Immoral; Thomson 1971, A Defense of Abortion",
    },
    "KILLWRONGCASES": {
        "for": "A fetus conceived through rape or failed contraception is the same kind of being, with the same future. So killing it is equally wrong.",
        "against": "The woman did not consent to the pregnancy. Carrying it is a burden that can justify ending it, even if killing is generally seriously wrong.",
        "read": "Thomson 1971, A Defense of Abortion; Beckwith 2007, Defending Life",
    },
    "PERSONVIEW": {
        "for": "A right to life protects a being's interest in continuing to exist. Only a being conscious of itself over time can have that interest.",
        "against": "The view implies that newborn infants lack a right to life. Most people find that unacceptable.",
        "read": "Tooley 1972, Abortion and Infanticide; Warren 1973, On the Moral and Legal Status of Abortion",
    },
    "PERSONFETUS": {
        "for": "In the first trimester, the fetal brain cannot support consciousness. So the fetus has none of the traits of personhood.",
        "against": "The fetus has the natural, root potential for reason and self-consciousness. Some argue this is enough for personhood.",
        "read": "Warren 1973, On the Moral and Legal Status of Abortion; Kaczor 2011, The Ethics of Abortion",
    },
    "PERSONINFANT": {
        "for": "Newborns also lack self-consciousness and the ability to reason. So the personhood criteria give them no right to life.",
        "against": "Newborns may differ from fetuses in morally relevant ways. They are separate from the mother and in relationships with others.",
        "read": "Tooley 1972, Abortion and Infanticide; Giubilini & Minerva 2013, After-birth Abortion: Why Should the Baby Live?",
    },
    "NOINFANTICIDE": {
        "for": "Nearly every moral and legal tradition treats killing a healthy newborn as murder. This is among the most confident moral judgments there are.",
        "against": "Some argue the judgment rests on species bias or on the interests of others. The newborn lacks the traits that ground the wrong of killing.",
        "read": "Tooley 1972, Abortion and Infanticide; Giubilini & Minerva 2013, After-birth Abortion: Why Should the Baby Live?",
    },
    "VIOLINIST": {
        "for": "No one seems obliged to stay attached to a stranger for nine months to save his life. So a right to life is no right to another's body.",
        "against": "Unplugging lets the violinist die, while abortion kills the fetus. Also, parents have special duties to their own children that strangers lack.",
        "read": "Thomson 1971, A Defense of Abortion; Boonin 2003, A Defense of Abortion",
    },
    "BODYRIGHTS": {
        "for": "Even an adult with a right to life has no right to use another's body without consent. So a fetus has no stronger right.",
        "against": "In voluntary sex, the woman may be responsible for the fetus's need. One who creates a dependent being owes it aid.",
        "read": "Thomson 1971, A Defense of Abortion; Boonin 2003, A Defense of Abortion",
    },
    "KILLWRONGMOST": {
        "for": "Most abortions have no weighty justification such as a threat to the woman's life. If killing the fetus is seriously wrong, they are not permissible.",
        "against": "Thomson grants that the fetus may have a right to life. Even so, carrying a pregnancy to term is more than one person must give to save another. So abortion can be permissible in most cases.",
        "read": "Marquis 1989, Why Abortion Is Immoral; Thomson 1971, A Defense of Abortion",
    },
    "GOODSAMARITAN": {
        "for": "No one must be a Splendid Samaritan who gives nine months of bodily support to save a stranger. If the woman gave the fetus no right to her body, abortion is permissible in most cases.",
        "against": "Parents have special duties to their own children that strangers lack. Also, a right not to support another may not include a right to kill it.",
        "read": "Thomson 1971, A Defense of Abortion; Boonin 2003, A Defense of Abortion",
    },
    "PEOPLESEEDS": {
        "for": "A person who covers the windows with fine mesh does not invite a seed that drifts in. In the same way, contraception shows refusal of pregnancy.",
        "against": "Knowingly taking a risk of creating a needy being may make one responsible for it. One is likewise responsible for a predictable injury one risks.",
        "read": "Thomson 1971, A Defense of Abortion",
    },
})

# Genetic enhancement (enhancement)
REASONS.update({
    "THERAPY": {
        "for": "Curing or preventing serious disease is a clear benefit. Genetic means seem no different in kind from drugs or surgery.",
        "against": "Germline therapy changes future generations, who cannot consent. It also carries unknown risks of off-target effects.",
        "read": "Buchanan et al. 2000, From Chance to Choice",
    },
    "NOLINE": {
        "for": "If two practices differ in no morally relevant way, they must have the same moral status. Consistency demands this.",
        "against": "Even without a principled line, practical lines may separate the two cases. Examples are risk and social effects.",
        "read": "Harris 2007, Enhancing Evolution",
    },
    "NOPRINCIPLEDLINE": {
        "for": "Health itself has no clear boundary. Raising immunity is both therapy and enhancement. So the line seems arbitrary.",
        "against": "Restoring species-typical functioning differs from going beyond it. That baseline gives a principled line.",
        "read": "Harris 2007, Enhancing Evolution; Buchanan et al. 2000, From Chance to Choice",
    },
    "BENEFICENCE": {
        "for": "Parents ought to do what they can for their children's lives. Choosing among embryos is one more way to do so.",
        "against": "It treats children as products to be optimized. The expected best life depends on contested values and social prejudice.",
        "read": "Savulescu 2001, Procreative Beneficence",
    },
    "BENEFICENCEENH": {
        "for": "Suppose parents ought to pick the embryo with the best prospects. Then improving an embryo's prospects directly serves the same end.",
        "against": "Choosing which child to have makes no one worse off. Modifying an existing embryo acts on a particular child, with risks to it.",
        "read": "Savulescu 2005, New Breeds of Humans: The Moral Obligation to Enhance",
    },
    "BENEFICENCEWC": {
        "for": "Procreative beneficence says parents ought to choose the better-off child. So choosing the worse-off one breaks that duty.",
        "against": "The principle may give only a reason of beneficence, which other reasons can outweigh. So the choice need not be wrong.",
        "read": "Savulescu 2001, Procreative Beneficence; Parfit 1984, Reasons and Persons",
    },
    "GIFTEDNESS": {
        "for": "Openness to the unbidden teaches humility, solidarity and unconditional love. A drive to master children's traits would wear these away.",
        "against": "Parents already shape children heavily through education and medicine. And accepting all natural traits would forbid treating disease.",
        "read": "Sandel 2007, The Case Against Perfection",
    },
    "GIFTNOENHANCE": {
        "for": "Enhancement chooses traits in advance by design. That is exactly the stance of mastery that the ideal of giftedness rejects.",
        "against": "Enhancement may express care for the child, not mastery, just as healthy food and schooling do.",
        "read": "Sandel 2007, The Case Against Perfection",
    },
    "AUTHORSHIP": {
        "for": "A child can later question, resist or reinterpret how it was raised. It can never answer back to traits that others chose and fixed in its genes. Genes from chance carry no one's plan.",
        "against": "Upbringing also shapes a person in ways they cannot undo. And a person can reinterpret genetic traits, as they reinterpret any other trait.",
        "read": "Habermas 2003, The Future of Human Nature; Agar 2004, Liberal Eugenics",
    },
    "AUTHORNOENH": {
        "for": "A child cannot answer back to plans fixed in its genes, so it is not the equal of those who made them. This damages its standing as free and equal.",
        "against": "The harm is speculative and may depend on attitudes that change. It may not outweigh real benefits to the child.",
        "read": "Habermas 2003, The Future of Human Nature",
    },
    "EDUCATIONPARITY": {
        "for": "Both aim to improve the child's abilities without its consent. The method seems morally irrelevant if the effect is the same.",
        "against": "Unlike education, genetic changes cannot be undone. The child also cannot resist or reinterpret them.",
        "read": "Agar 2004, Liberal Eugenics; Harris 2007, Enhancing Evolution",
    },
    "PARITYENH": {
        "for": "Parents are praised for providing music lessons and good schools. Morally equal acts must have the same status.",
        "against": "Education is permissible partly because it engages the child's own agency. Genetic change does not.",
        "read": "Agar 2004, Liberal Eugenics",
    },
})

# Environmental value (environment)
REASONS.update({
    "LASTMAN": {
        "for": "Imagine the last human destroys all life for no reason. Most people judge this wrong, even with no one left to harm.",
        "against": "The judgment may reflect only the destroyer's bad character, not a wrong done. Or it may reflect habits formed when humans existed.",
        "read": "Routley 1973, Is There a Need for a New, an Environmental, Ethic?",
    },
    "LASTMANVALUE": {
        "for": "No human is harmed, so the wrong cannot be a harm to humans. So it must lie in the loss of non-human value.",
        "against": "The wrong may be a vice in the agent. Or it may be a loss of value only to animals, not of value in nature as such.",
        "read": "Routley 1973, Is There a Need for a New, an Environmental, Ethic?; Rolston 1988, Environmental Ethics",
    },
    "ANTHROPOCENTRISM": {
        "for": "Value seems to need a valuer. Only humans can value things in the reflective way that intrinsic value seems to need.",
        "against": "The suffering of animals seems bad in itself, not only for its effects on humans. So some non-humans have intrinsic value.",
        "read": "Passmore 1974, Man's Responsibility for Nature; Taylor 1986, Respect for Nature",
    },
    "SENTIENCE": {
        "for": "Suppose animal suffering matters in itself. Then the animals whose suffering matters have value in themselves, and they are non-human natural beings.",
        "against": "Direct moral weight for suffering may not mean intrinsic value for the being. It may mean value only for its experiences.",
        "read": "Singer 1975, Animal Liberation; Taylor 1986, Respect for Nature",
    },
    "LANDETHIC": {
        "for": "Ecosystems have integrity, stability and beauty. People rightly cull invasive animals to protect native species and habitats.",
        "against": "Species and ecosystems have no interests or experiences. So it is unclear how they could have value apart from individuals.",
        "read": "Leopold 1949, A Sand County Almanac; Callicott 1980, Animal Liberation: A Triangular Affair",
    },
    "HOLISMSACRIFICE": {
        "for": "Suppose ecosystem value can outweigh individual animals. Humans are members of the ecosystem. So nothing in the logic exempts humans.",
        "against": "Holists can add that humans have rights that ecosystem value does not override. Mixed or tiered views do this.",
        "read": "Regan 1983, The Case for Animal Rights; Callicott 1980, Animal Liberation: A Triangular Affair",
    },
    "NOECOFASCISM": {
        "for": "Individual people have rights against being killed for collective goals. Sacrificing them for an ecosystem seems monstrous (environmental fascism).",
        "against": "Some policies limit human freedom or impose costs on some people to protect ecosystems. In extreme cases, they seem justified.",
        "read": "Regan 1983, The Case for Animal Rights",
    },
})

# Community and the self (communitarianism)
REASONS.update({
    "PRIORITYRIGHT": {
        "for": "Citizens reasonably disagree about the good life. So fair principles of justice must be justifiable without favouring one view of it.",
        "against": "Principles of justice already rely on views of the good, such as the value of autonomy. So full neutrality may not be possible.",
        "read": "Rawls 1993, Political Liberalism; Sandel 1982, Liberalism and the Limits of Justice; Mulhall & Swift 1992, Liberals and Communitarians",
    },
    "UNENCUMBERED": {
        "for": "Suppose people's ends partly constitute them. Then they cannot step back to choose principles that set those ends aside.",
        "against": "The priority of the right may be political, not metaphysical. Then it needs no account of the self at all.",
        "read": "Sandel 1982, Liberalism and the Limits of Justice; Rawls 1985, Justice as Fairness: Political not Metaphysical",
    },
    "CONSTITUTIVE": {
        "for": "Losing one's family, language or faith seems to change who a person is. It is not just a change in what the person has.",
        "against": "People can and do revise even their deepest attachments. This suggests the self comes before them.",
        "read": "Sandel 1982, Liberalism and the Limits of Justice; Kymlicka 1989, Liberalism, Community and Culture",
    },
    "COMMONASSET": {
        "for": "No one deserves their talents. So the benefits of talents should be shared on terms that help everyone, especially the worst off.",
        "against": "Treating talents as common goods seems to deny that people own themselves and their abilities.",
        "read": "Rawls 1971, A Theory of Justice; Nozick 1974, Anarchy, State, and Utopia",
    },
    "ASSETCOMMUNITY": {
        "for": "To share the benefits of one person's talents, others must have some title to them. That needs a community they belong to.",
        "against": "The benefits may be shared because no one has a better title to them. That needs no thick community.",
        "read": "Sandel 1982, Liberalism and the Limits of Justice",
    },
})

# Self-ownership (selfownership)
REASONS.update({
    "SELFOWNERSHIP": {
        "for": "Forcing someone to give an eye or a kidney to others seems wrong. This holds even if it would help the blind or sick. That suggests complete rights over one's body.",
        "against": "Strong self-ownership would forbid all taxation, which seems too strong. Also, owning talents differs from owning their market value.",
        "read": "Nozick 1974, Anarchy, State, and Utopia; Cohen 1995, Self-Ownership, Freedom, and Equality",
    },
    "TAXLABOUR": {
        "for": "Taxing the earnings of some hours of work is like forced work for others during those hours. That violates self-ownership.",
        "against": "Taxation leaves people free to choose how much to work. Forced labour does not. So the two differ. Also, left-libertarians accept that taxing earnings is like forced labour, yet they hold that justice needs taxes on the use of natural resources to benefit the worse off.",
        "read": "Nozick 1974, Anarchy, State, and Utopia; Murphy & Nagel 2002, The Myth of Ownership: Taxes and Justice; Steiner 1994, An Essay on Rights",
    },
    "REDISTRIBUTE": {
        "for": "Market outcomes depend on luck. Justice seems to need protection of the worst off from bad luck they did not choose.",
        "against": "Redistribution takes from people what they justly earned or received. That violates their rights.",
        "read": "Rawls 1971, A Theory of Justice; Dworkin 2000, Sovereign Virtue",
    },
    "OWNNOTCOMMON": {
        "for": "If people own their talents, others have no right to their benefits. Yet that right is what being a common asset would mean.",
        "against": "Owning one's talents may not include owning all the market returns to them. Those returns depend on social conditions.",
        "read": "Nozick 1974, Anarchy, State, and Utopia; Cohen 1995, Self-Ownership, Freedom, and Equality",
    },
    "LOTTERYASSET": {
        "for": "No one has a better title to talents than anyone else. If so, their benefits seem to belong to all in common.",
        "against": "Not deserving a thing differs from not being entitled to it. People may be entitled to talents they do not deserve.",
        "read": "Rawls 1971, A Theory of Justice; Nozick 1974, Anarchy, State, and Utopia",
    },
})

# Capitalism and socialism (capitalism)
REASONS.update({
    "CALCULATION": {
        "for": "Prices sum up local knowledge spread across many people. Without markets for capital goods, no planner can know how scarce they are.",
        "against": "Market socialism keeps markets but has public ownership. Also, modern computing may let planners simulate prices.",
        "read": "Mises 1920, Economic Calculation in the Socialist Commonwealth; Hayek 1945, The Use of Knowledge in Society",
    },
    "PREFERACHIEVABLE": {
        "for": "Ought implies can. So preferring a system that cannot work seems pointless as a guide to choice.",
        "against": "An ideal that cannot be reached can still be worth preferring. It can serve as a standard that guides reforms toward it.",
        "read": "Cohen 2009, Why Not Socialism?",
    },
    "EXPLOITATION": {
        "for": "Workers produce more value than they receive in wages. The surplus goes to owners who do not work for it, and workers without property have no fair choice but to accept this.",
        "against": "Capital, risk-taking and organisation also add to production. Profit may be a fair return to them.",
        "read": "Marx 1867, Capital; Roemer 1982, A General Theory of Exploitation and Class",
    },
    "EXPLOITSOCIALISM": {
        "for": "Capitalism may systematically take from workers what they produce. If so, a system that ends this practice seems preferable.",
        "against": "The costs of socialism, such as worse incentives and calculation problems, may outweigh the wrong of exploitation.",
        "read": "Cohen 2009, Why Not Socialism?",
    },
    "EXPLOITOWN": {
        "for": "Taking what workers produce is wrong only if it was theirs. It is theirs only because they own the labour that made it.",
        "against": "Exploitation may be wrong because it takes unfair advantage of vulnerability. This needs no premise about who owns labour.",
        "read": "Cohen 1995, Self-Ownership, Freedom, and Equality",
    },
    "CONSENTINGADULTS": {
        "for": "If people own themselves, they may trade their labour and goods as they choose. A socialist state must forbid such trades.",
        "against": "Left-libertarians combine self-ownership with equal shares of natural resources. This supports egalitarian outcomes.",
        "read": "Nozick 1974, Anarchy, State, and Utopia; Otsuka 2003, Libertarianism without Inequality",
    },
    "CAMPINGTRIP": {
        "for": "On a camping trip, people share equipment and labour without bargaining. A market-style trip seems mean and absurd.",
        "against": "Principles that work in a small group of friends may not work in a large society of strangers.",
        "read": "Cohen 2009, Why Not Socialism?",
    },
    "DESIRABLEPREFER": {
        "for": "If socialist principles are the most desirable, one ought to prefer the system that embodies them.",
        "against": "Desirability is not enough. If socialism cannot be achieved, preferring it may not guide any practical choice.",
        "read": "Cohen 2009, Why Not Socialism?",
    },
})

# Law and morality (law)
REASONS.update({
    "POSITIVISM": {
        "for": "Unjust laws, such as slave codes, were still law. Social facts, such as what officials accept, identify legal systems.",
        "against": "Judges apply moral principles in hard cases. The binding force of these principles seems to come from their moral weight.",
        "read": "Hart 1961, The Concept of Law; Raz 1979, The Authority of Law",
    },
    "PRINCIPLES": {
        "for": "An heir murdered to inherit, and the court denied him the inheritance. It relied on the principle that no one may profit from his own wrong.",
        "against": "Such principles may be law only because a rule of recognition makes moral reasoning relevant. This view is inclusive positivism.",
        "read": "Dworkin 1967, The Model of Rules; Dworkin 1977, Taking Rights Seriously",
    },
    "PRINCIPLESNOTSOCIAL": {
        "for": "If principles bind by their moral weight, no social rule of pedigree can list them. So no social rule fixes the law.",
        "against": "A social rule can direct judges to apply morality. That brings principles into law through a social fact.",
        "read": "Dworkin 1967, The Model of Rules; Hart 1961, The Concept of Law",
    },
    "RADBRUCH": {
        "for": "After the war, courts refused to apply extreme Nazi statutes. Their injustice went beyond what any law could be.",
        "against": "It is clearer to say such statutes were law but too evil to obey. That keeps the moral question in plain view.",
        "read": "Radbruch 1946, Statutory Lawlessness and Supra-Statutory Law; Hart 1958, Positivism and the Separation of Law and Morals",
    },
    "LEXINIUSTA": {
        "for": "Law aims at the common good. So a rule that perverts that aim fails to be law in the complete sense.",
        "against": "Many rules widely recognized as laws are unjust. So the strong reading seems to conflict with ordinary use.",
        "read": "Finnis 1980, Natural Law and Natural Rights; Hart 1961, The Concept of Law",
    },
    "UNJUSTLAWS": {
        "for": "People speak of unjust laws and campaign to change them. That speech assumes the rules are laws, though unjust.",
        "against": "On natural law views, such rules are laws only in a weak or defective sense. They are not valid laws in the complete sense.",
        "read": "Hart 1958, Positivism and the Separation of Law and Morals; Hart 1961, The Concept of Law",
    },
    "THEORYDISAGREE": {
        "for": "In landmark cases, judges agreed on what statutes and precedents said. Yet they disagreed on what the law demanded.",
        "against": "Such disputes may really be about what the law ought to be. They are only presented as disputes about what it is.",
        "read": "Dworkin 1986, Law's Empire; Leiter 2009, Explaining Theoretical Disagreement",
    },
    "DISAGREENOTSOCIAL": {
        "for": "Suppose an accepted social rule fixed what the law is. Then judges who agree on all social facts could not disagree about the law.",
        "against": "A social rule may be vague or incomplete. So disagreement over how it applies is still possible.",
        "read": "Dworkin 1986, Law's Empire; Shapiro 2011, Legality",
    },
    "LAWAUTHORITY": {
        "for": "Legal systems impose duties and use the language of obligation and right. This presents them as legitimate authority.",
        "against": "Some legal systems may present themselves only as having power. Or they may make no statement about authority at all.",
        "read": "Raz 1985, Authority, Law and Morality",
    },
    "AUTHORITYSOURCES": {
        "for": "Subjects must be able to identify an authority's directives without the reasoning they replace. Otherwise the directives cannot guide.",
        "against": "The argument shows at most that law aims at authority. It does not show that every part of law must be able to have it.",
        "read": "Raz 1985, Authority, Law and Morality; Coleman 2001, The Practice of Principle",
    },
})

# Gender (gender)
REASONS.update({
    "GENDERREAL": {
        "for": "Gender categories sort people reliably and shape their lives. They also appear in true explanations. That is the mark of real kinds.",
        "against": "Gender eliminativists say the categories rest on false beliefs about natural roles. So nothing answers to them.",
        "read": "Haslanger 2000, Gender and Race: (What) Are They? (What) Do We Want Them to Be?; Witt 2011, The Metaphysics of Gender",
    },
    "SEXGENDER": {
        "for": "Norms of dress, work and behaviour for women differ greatly across cultures. This suggests 'woman' tracks a social role, not only biology.",
        "against": "Ordinary use and dictionaries define 'woman' as 'adult human female'. The sex/gender distinction can stay, with 'woman' naming the sex.",
        "read": "Beauvoir 1949, The Second Sex; Byrne 2020, Are Women Adult Human Females?",
    },
    "TRANSWOMEN": {
        "for": "Trans women live as women, are treated as women and identify as women. Their self-identification has first-person authority.",
        "against": "If 'woman' means adult human female, trans women who are not female are not women. They may still live in the gender role of women.",
        "read": "Bettcher 2009, Trans Identities and First-Person Authority; Stock 2021, Material Girls",
    },
    "CIRCULARITY": {
        "for": "Having the gender identity of a woman means identifying as a woman. That uses the very concept being defined.",
        "against": "Gender identity can be defined by a relation to social norms for women. Those norms are defined by social position. This avoids the circle.",
        "read": "Jenkins 2016, Amelioration and Inclusion",
    },
    "SOCIALSHARED": {
        "for": "A social account must say what makes someone a woman. That seems to need one social feature that all women have.",
        "against": "Women may form a series or a resemblance class. They are united by relations to a common structure, not by one shared position.",
        "read": "Young 1994, Gender as Seriality; Mikkola 2016, The Wrong of Injustice",
    },
    "COMMONALITY": {
        "for": "The lives of a wealthy white woman and a poor woman of colour differ deeply. No single social position covers both.",
        "against": "All women may share a position at a general level, such as being marked for subordination by sex. They may still differ in details.",
        "read": "Spelman 1988, Inessential Woman; Haslanger 2000, Gender and Race: (What) Are They? (What) Do We Want Them to Be?",
    },
})

# Gender categories (gender_categories)
REASONS.update({
    "AMELIORATE": {
        "for": "Concepts are tools. If a concept serves injustice, theorists ought to revise it to serve legitimate goals instead.",
        "against": "Revising a concept changes the subject. A new definition of 'woman' may not answer the original question about what women are.",
        "read": "Haslanger 2000, Gender and Race: (What) Are They? (What) Do We Want Them to Be?; Haslanger 2012, Resisting Reality",
    },
    "KEEPMEANING": {
        "for": "Present gender concepts serve communication and identity well. Changing them by decree causes confusion.",
        "against": "Present concepts may hide or support injustice. And language changes all the time to meet social needs.",
        "read": "Byrne 2020, Are Women Adult Human Females?",
    },
    "HIERARCHY": {
        "for": "Suppose the aim is to end gender injustice. Then the most useful concept of woman picks out that subordination.",
        "against": "Other ameliorative concepts, such as gender identity concepts, may serve the same goals better. This may hold especially for trans people.",
        "read": "Haslanger 2000, Gender and Race: (What) Are They? (What) Do We Want Them to Be?; Jenkins 2016, Amelioration and Inclusion",
    },
    "HIERARCHYSHARED": {
        "for": "On the analysis, every woman is subordinated because she is seen as having female bodily features.",
        "against": "Some women seem not to be subordinated, such as queens or women in egalitarian groups. Yet they are still women.",
        "read": "Haslanger 2000, Gender and Race: (What) Are They? (What) Do We Want Them to Be?; Mikkola 2016, The Wrong of Injustice",
    },
    "HIERARCHYEND": {
        "for": "If being a woman just is being subordinated, ending subordination ends womanhood in that sense. Then gender categories would disappear.",
        "against": "A society without subordination might still have non-hierarchical gender categories, based on identity or culture.",
        "read": "Haslanger 2000, Gender and Race: (What) Are They? (What) Do We Want Them to Be?",
    },
    "LIVEDCATEGORIES": {
        "for": "Many people find meaning and identity in gender. A political goal that erases it seems to disrespect them.",
        "against": "Valuing a category does not show it is just. People have also valued roles that depended on injustice.",
        "read": "Jenkins 2016, Amelioration and Inclusion",
    },
    "INCLUSION": {
        "for": "An ameliorative concept should serve justice for all women. Excluding trans women would increase their marginalization.",
        "against": "Concepts that track sex-based oppression may need to exclude some trans women to serve that purpose.",
        "read": "Jenkins 2016, Amelioration and Inclusion; Stock 2021, Material Girls",
    },
    "HIERARCHYEXCLUDES": {
        "for": "Some trans women are not perceived as female, so they are not subordinated on that basis. They fall outside the hierarchy analysis.",
        "against": "Being imagined or presumed to have female features may cover more trans women than this objection allows.",
        "read": "Jenkins 2016, Amelioration and Inclusion",
    },
})

# Race (race)
REASONS.update({
    "BIOESSENCE": {
        "for": "The ordinary concept of race seems to involve inherited traits that all members share. These traits explain their other features.",
        "against": "A thinner biological concept, such as populations with distinct ancestry, can make races real without essences.",
        "read": "Appiah 1996, Race, Culture, Identity: Misunderstood Connections; Spencer 2014, A Radical Solution to the Race Problem",
    },
    "SOCIALESSENCE": {
        "for": "Suppose 'race' means a group with a shared racial essence. Then social groups without one do not fit the meaning.",
        "against": "The meaning of 'race' may come from the groups that social practice picks out. It need not come from beliefs about essences.",
        "read": "Appiah 1996, Race, Culture, Identity: Misunderstood Connections; Haslanger 2000, Gender and Race: (What) Are They? (What) Do We Want Them to Be?",
    },
    "NOESSENCE": {
        "for": "About 85 percent of human genetic variation lies within populations. And the traits used to sort races do not come together as essences would predict.",
        "against": "Many small differences taken together can still sort people reliably by ancestry. The within-group argument overlooks this.",
        "read": "Lewontin 1972, The Apportionment of Human Diversity; Edwards 2003, Human Genetic Diversity: Lewontin's Fallacy",
    },
    "CLUSTERS": {
        "for": "Studies with many genetic markers find a few clusters that match continental ancestry. These are Africa, Eurasia, East Asia, Oceania and the Americas.",
        "against": "Researchers choose the number of clusters as an input. Clusters also shade into each other at their borders, without sharp divisions.",
        "read": "Rosenberg et al. 2002, Genetic Structure of Human Populations; Spencer 2014, A Radical Solution to the Race Problem",
    },
    "CLUSTERRACE": {
        "for": "Suppose genetic clusters match the groups that ordinary racial terms pick out. Then those terms refer to biologically real populations.",
        "against": "Clusters lack the essences that ordinary race concepts imply. They also do not match racial categories in places like the Americas.",
        "read": "Spencer 2014, A Radical Solution to the Race Problem; Appiah 1996, Race, Culture, Identity: Misunderstood Connections",
    },
    "RACIALIZED": {
        "for": "Sorting by perceived ancestry shapes wealth, health and treatment. That makes racialized groups real social kinds.",
        "against": "Calling them races may endorse the false biology behind the sorting. 'Racialized groups' may be the better term.",
        "read": "Haslanger 2000, Gender and Race: (What) Are They? (What) Do We Want Them to Be?; Taylor 2004, Race: A Philosophical Introduction",
    },
})

# Race categories (race_categories)
REASONS.update({
    "CARRIESESSENCE": {
        "for": "The history of racial classification shows its purpose. People used it to sort humans by supposed inherited moral and intellectual traits.",
        "against": "Current use may rest on ancestry and appearance, not on essences. So the categories need not carry that belief.",
        "read": "Appiah 1996, Race, Culture, Identity: Misunderstood Connections",
    },
    "FALSEBELIEF": {
        "for": "Some categories have a false belief built into them. Keeping such a category spreads and supports that belief. The category 'witch' is an example.",
        "against": "Concepts can lose built-in false beliefs over time and still refer to the same things. Examples are 'atom' and 'mass'.",
        "read": "Appiah 1996, Race, Culture, Identity: Misunderstood Connections",
    },
    "CONSERVE": {
        "for": "Racial groups share histories of struggle and cultures that support solidarity. That is worth keeping. Also, racial sorting makes real social groups, so the categories name something real.",
        "against": "Shared culture and history can be named without racial terms that carry false biology.",
        "read": "Du Bois 1897, The Conservation of Races; Outlaw 1996, On Race and Philosophy",
    },
    "NOREVISION": {
        "for": "If the meaning of 'race' includes essences, removing that belief changes the meaning. So the old concept cannot be kept.",
        "against": "Many concepts have survived the loss of false beliefs by revision. 'Race' may too.",
        "read": "Appiah 1996, Race, Culture, Identity: Misunderstood Connections",
    },
    "DROPFALSE": {
        "for": "If a category cannot be freed of a false belief, using it means endorsing that belief. So honesty favours dropping it.",
        "against": "A category can serve good purposes despite its false beliefs. One example is tracking and fighting injustice.",
        "read": "Appiah 1996, Race, Culture, Identity: Misunderstood Connections; Zack 1993, Race and Mixed Race",
    },
    "TRACKINJUSTICE": {
        "for": "Measuring and fixing racial discrimination, as in policing or housing, needs categories. These name the groups that discrimination targets.",
        "against": "One may track the practice of racial sorting without endorsing races as real groups. The term 'racialized' does this.",
        "read": "Mills 1998, Blackness Visible; Taylor 2004, Race: A Philosophical Introduction",
    },
    "TRACKKEEP": {
        "for": "Suppose fighting a known, real injustice needs some categories. Then using them in some form seems justified.",
        "against": "Using such categories may strengthen racial thinking. And the injustice may be tracked by other means.",
        "read": "Mills 1998, Blackness Visible; Shelby 2005, We Who Are Dark",
    },
})

# Ideal and non-ideal theory (ideal)
REASONS.update({
    "IDEALFIRST": {
        "for": "To know which direction is toward justice, one seems to need a picture of the goal. Navigation needs a destination in the same way.",
        "against": "One can choose to end slavery as a step toward justice. This needs no picture of a perfectly just society.",
        "read": "Rawls 1971, A Theory of Justice; Simmons 2010, Ideal and Nonideal Theory",
    },
    "COMPARATIVE": {
        "for": "People reliably judge that one painting is better than another without knowing the perfect painting. Justice can work the same way.",
        "against": "Comparisons over many dimensions may need an ideal to weigh them. And local improvements may lead away from the best overall.",
        "read": "Sen 2006, What Do We Want from a Theory of Justice?; Sen 2009, The Idea of Justice",
    },
    "NEEDIDEAL": {
        "for": "Choosing a reform is choosing the more just of two options. So if choosing a path of reform needs the ideal, comparing two societies needs it too.",
        "against": "Ideal theory may come first for long-term direction. Comparisons of nearby options may still stay independent.",
        "read": "Sen 2009, The Idea of Justice; Simmons 2010, Ideal and Nonideal Theory",
    },
    "IDEOLOGY": {
        "for": "Ideal theory abstracts from race and gender oppression. So its principles say little about injustices built into real societies.",
        "against": "Ideal theory can supply standards that identify oppression as unjust. So it need not hide oppression.",
        "read": "Mills 2005, 'Ideal Theory' as Ideology; Simmons 2010, Ideal and Nonideal Theory",
    },
    "COMPLIANCE": {
        "for": "Some principles assume complete compliance. They give no guidance where many people do not comply, and that is the real situation.",
        "against": "Principles of justice may be true standards even if people do not meet them. Likewise, truth does not depend on belief.",
        "read": "Farrelly 2007, Justice in Ideal Theory: A Refutation; Cohen 2008, Rescuing Justice and Equality",
    },
    "OICFEASIBLE": {
        "for": "People ought to realize justice only if they can. So principles of justice must be ones that people, as they are, can achieve.",
        "against": "Ought-implies-can concerns what agents can do, not what they will do. So motivational limits need not restrict justice.",
        "read": "Cohen 2008, Rescuing Justice and Equality; Estlund 2014, Utopophobia",
    },
})

# The predictor's two boxes (newcomb)
REASONS.update({
    "DOMINANCE": {
        "for": "Suppose an option does better whatever the state, and the choice cannot change the state. Choosing the other option gives up a sure gain.",
        "against": "In the predictor case, one-boxers reliably end up richer. So dominance may mislead when states correlate with choices.",
        "read": "Gibbard & Harper 1978, Counterfactuals and Two Kinds of Expected Utility; Joyce 1999, The Foundations of Causal Decision Theory",
    },
    "DOMINANCETWOBOX": {
        "for": "The money is already in the boxes or not. Taking both boxes adds the visible thousand in either case.",
        "against": "The predictor's past choice correlates with one's present choice. So the states are not independent of the choice in the relevant sense.",
        "read": "Nozick 1969, Newcomb's Problem and Two Principles of Choice",
    },
    "EVIDENTIALTHEORY": {
        "for": "Rational choice weighs outcomes by how likely they are. The relevant likelihoods are those given what one chooses.",
        "against": "Medical cases with common causes are a problem. There, the evidential theory recommends acts for the good news they bring, not their effects.",
        "read": "Jeffrey 1965, The Logic of Decision; Ahmed 2014, Evidence, Decision and Causality",
    },
    "RELIABLEPREDICTOR": {
        "for": "The case says the predictor has been right in nearly every past case. The chooser has strong evidence of this.",
        "against": "Some argue such a predictor is impossible for a free agent who knows about it. The agent could defy any prediction.",
        "read": "Nozick 1969, Newcomb's Problem and Two Principles of Choice",
    },
    "EVIDENTIALONEBOX": {
        "for": "Given one-boxing, the million is very likely present. Given two-boxing, it is very likely absent. So one-boxing has more expected value.",
        "against": "The tickle defence: a chooser who notices its own inclination gains evidence. This evidence screens off the correlation.",
        "read": "Ahmed 2014, Evidence, Decision and Causality; Joyce 1999, The Foundations of Causal Decision Theory",
    },
    "RICHERCHOICE": {
        "for": "Rationality aims at doing well. If a policy reliably makes its followers richer, it seems irrational to reject it.",
        "against": "The predictor rewards irrationality. One-boxers get rich because the game favours them, not because their choice is rational.",
        "read": "Lewis 1981, Why Ain'cha Rich?",
    },
    "RICHERONEBOX": {
        "for": "The reliable predictor fills the box for nearly all one-boxers. It leaves the box empty for nearly all two-boxers.",
        "against": "This holds as a statistical fact. But each two-boxer gets more than that same person would have got by one-boxing.",
        "read": "Lewis 1981, Why Ain'cha Rich?; Nozick 1969, Newcomb's Problem and Two Principles of Choice",
    },
})

# Practical reason (practical_reason)
REASONS.update({
    "INSTRUMENTALISM": {
        "for": "A reason must be able to motivate, and only a desire can motivate. So every reason must connect to some desire of the agent.",
        "against": "A person who does not care about future agony still has reason to avoid it. This suggests some reasons do not depend on desire.",
        "read": "Williams 1981, Internal and External Reasons; Parfit 2011, On What Matters",
    },
    "AMORALIST": {
        "for": "Some people seem indifferent to others and gain nothing from morality. An example is a clever and powerful exploiter.",
        "against": "Such agents may still have desires that morality serves, such as for friendship or self-respect.",
        "read": "Foot 1972, Morality as a System of Hypothetical Imperatives",
    },
    "NOCATEGORICAL": {
        "for": "If reasons depend on desires, an agent without desires that morality serves has no reason to be moral.",
        "against": "The step may fail. The amoralist's idealized desires, formed with complete information, may include desires that morality serves.",
        "read": "Foot 1972, Morality as a System of Hypothetical Imperatives; Williams 1981, Internal and External Reasons",
    },
    "CONSTITUTIVISM": {
        "for": "Suppose some principles are part of what acting is. Then no agent can escape them while acting, which explains their authority.",
        "against": "The shmagency objection: an agent may not care about being an agent. Then constitutive principles carry no normative force.",
        "read": "Korsgaard 2009, Self-Constitution; Velleman 2000, The Possibility of Practical Reason",
    },
    "CONSTITUTIVECATEGORICAL": {
        "for": "If the moral law is constitutive of agency, every agent is bound by it, whatever it desires.",
        "against": "Formal principles may constitute agency. Even so, getting substantive moral content from them has proved hard.",
        "read": "Korsgaard 2009, Self-Constitution; Enoch 2006, Agency, Shmagency",
    },
    "SHMAGENCY": {
        "for": "Suppose the only argument is that acting needs these principles. Then one can ask: why act, and not do something similar instead?",
        "against": "Agency is inescapable. To ask 'why act?' is already to deliberate, which is to act. So the question cannot be asked from outside.",
        "read": "Enoch 2006, Agency, Shmagency; Korsgaard 2009, Self-Constitution",
    },
    "KANTGUIDE": {
        "for": "If principles constitute agency, every agent already has them. Tests like universalization can then be applied without special insight.",
        "against": "Applying the tests needs judgment about how to describe maxims. That may need the very wisdom the procedure was meant to replace.",
        "read": "Korsgaard 1996, The Sources of Normativity; O'Neill 1989, Constructions of Reason",
    },
    "PRACTICALWISDOM": {
        "for": "Good practical reasoning seems to be seeing what situations call for. Mature and experienced people do this best.",
        "against": "If practical reason is only wisdom, it seems unable to justify its verdicts to those who lack it.",
        "read": "McDowell 1979, Virtue and Reason; Foot 2001, Natural Goodness",
    },
    "WISDOMCATEGORICAL": {
        "for": "Wisdom tracks what a good human life calls for. All humans have such lives at stake. So everyone has reason to follow wisdom.",
        "against": "An agent may lack any motivation to live a good human life. Then the reason may not apply to that agent.",
        "read": "Foot 2001, Natural Goodness; McDowell 1995, Might There Be External Reasons?",
    },
    "UNCODIFIABLE": {
        "for": "Wisdom responds to whole situations. Any rule drawn from its verdicts meets unforeseen cases where it fails.",
        "against": "Rules of thumb can still guide the unwise, even if they cannot replace wisdom. Moral education uses them this way.",
        "read": "McDowell 1979, Virtue and Reason",
    },
    "PROCEDURENEEDED": {
        "for": "Practical reason should guide those who need help. Those people lack the wisdom to see what situations call for.",
        "against": "Practical reason may guide by example and habit, as when children learn virtue. It needs no procedure.",
        "read": "Louden 1984, On Some Vices of Virtue Ethics; Hursthouse 1999, On Virtue Ethics",
    },
    "GUIDINGTHEORY": {
        "for": "If a true theory of right acts can guide the unvirtuous, it must give them a procedure. They must be able to follow it without wisdom.",
        "against": "A theory can guide by giving rules of thumb and examples. These fall short of a complete procedure for any agent.",
        "read": "Louden 1984, On Some Vices of Virtue Ethics",
    },
})
