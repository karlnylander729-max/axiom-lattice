"""The dictionary: every atom (primitive claim) and every technical term.

Clusters take atom texts from here; no other file defines them. A shared
atom therefore cannot mean two things. Terms define the technical words
that atom texts use. Run: uv run dictionary.py > DICTIONARY.md
"""

ATOMS = {
    "L": "we have leeway freedom (we could have done otherwise)",
    "S": "we have source freedom (our acts issue from us in the way responsibility needs)",
    "R": "we are morally responsible",
    "D": "determinism is true",
    "Dp": "mental properties are distinct from (not identical to) physical properties",
    "Kp": "no available act leads to a world with a different past",
    "Kl": "no available act leads to a world where our laws of nature fail",
    "Ul": "our acts are ultimate: not necessitated by a past and laws no one has a choice about",
    "Rr": "our acts issue from mechanisms that respond to reasons: in some situation with a sufficient reason to refrain, the same mechanism would refrain",
    "Cg": "control over an outcome needs an available act that guarantees it",
    "G": "irreducible agent causation exists",
    "Q": "phenomenal consciousness exists",
    "N": "mental states are non-physical: they do not supervene on physical states",
    "C": "mental states cause behaviour",
    "K": "the physical world is causally closed",
    "O": "behaviour systematically has two distinct sufficient causes, a mental one and a physical one",
    "Od": "behaviour is systematically overdetermined in the genuine sense: each of its two causes could happen without the other and would then still bring it about",
    "Pr": "if an effect has a sufficient cause, every other cause of it is also a sufficient cause of it",
    "Z": "non-natural facts exist",
    "B": "moral judgments are beliefs",
    "M": "moral judgments necessarily motivate",
    "T": "some moral facts hold independently of human attitudes: some acts are wrong no matter what anyone believes or desires",
    "E": "we have moral knowledge",
    "Y": "God exists (omnipotent, omniscient, wholly good)",
    "V": "evil exists",
    "Kw": "we know ordinary facts about the external world",
    "X": "we know we are not brains in vats",
    "W": "epistemic reasons (normative facts about belief) exist",
    "Bi": "statements about future contingents are already true or false",
    "Fx": "no one has a choice about any future event (the future is fixed)",
    "Et": "the future is as real as the present (eternalism, block universe)",
    "Fk": "God knows every future act infallibly, from outside time or before the act",
    "Ht": "past truths about our future acts are wholly about the past (hard facts, not soft facts)",
    "Hb": "God's past beliefs about our acts are wholly about the past (hard facts, not soft facts)",
    "Ot": "God's knowledge is in time: God holds beliefs about our acts before we do them",
    "Ps": "psychological continuity suffices for personal identity over time",
    "Fi": "fission is possible (two later people, each completely continuous with one earlier)",
    "On": "in fission, exactly one person exists before the fission (one original)",
    "Ib": "in fission, the original is identical to both later people",
    "Mt": "fission keeps what matters in survival",
    "Ab": "we are human animals",
    "So": "we are immaterial souls",
    "Bv": "we go where our brain goes: personal identity over time consists in having the same brain",
    "Ao": "abstract mathematical objects exist",
    "Tm": "mathematical statements are literally true",
    "Km": "we have mathematical knowledge",
    "Ix": "mathematics is indispensable to our best science",
    "Sr": "our best scientific theories are approximately true",
    "Qs": "our best scientific theories are approximately true about the structure of the world: the mathematical relations they state",
    "Qb": "we have good reason to believe that our best scientific theories are approximately true",
    "Pn": "punishment is sometimes justified",
    "Rt": "punishment is justified by retribution",
    "Cs": "punishment is justified by its consequences",
    "De": "basic desert exists",
    "Pi": "punishing the innocent is sometimes justified",
    "Lt": "by a principle of retribution that does not rest on consequences, only the guilty may be punished (retribution in distribution)",
    "Ac": "act consequentialism is true",
    "Dm": "morality needs us to give away most of what we have",
    "Fb": "pushing one person to save five (footbridge) is permissible",
    "Ri": "agent-relative constraints against harming exist",
    "Db": "death is bad for the one who dies",
    "Hx": "the subject exists when death harms them",
    "Ed": "death ends the subject's existence",
    "Pb": "prenatal non-existence is bad for us",
    "Hl": "laws only summarize what happens and do not govern it",
    "Gv": "laws govern what happens",
    "Cp": "we are responsible only for what is under our control",
    "Bd": "the driver who kills is more blameworthy than the lucky driver",
    "Cd": "the two drivers differ in what was under their control",
    "Su": "our best science is predictively successful",
    "Pf": "many successful past theories were not even approximately true (their central terms did not refer)",
    "Ex": "the content of our thoughts depends on our environment (externalism)",
    "Pa": "we know the content of our own thoughts a priori",
    "Aw": "we can know a priori that water exists",
    "Ea": "externalism is knowable a priori, by reflection alone",
    "Wt": "we know a priori that if we have thoughts about water, water exists",
    "Dd": "people deserve their market income",
    "Dt": "people deserve their innate talents",
    "Au": "we have a duty to act on our own moral judgment",
    "Ah": "some governments have legitimate authority (a duty to obey them)",
    "Cn": "citizens have consented to their government",
    "Ra": "we sometimes act for reasons",
    "Rc": "the reasons we act for cause our acts",
    "Oc": "some composite objects exist",
    "Rs": "composition is restricted (some things do not compose anything)",
    "Ve": "whether composition happens can be vague",
    "Gb": "every meaningful statement is true or false",
    "Sh": "vague predicates like 'heap' have sharp cutoffs: for some number n, n grains are no heap and n + 1 grains are a heap",
    "Cl": "for some number n, 'n grains make a heap' is false and 'n + 1 grains make a heap' is true",
    "Hp": "heaps exist",
    "Af": "mind-independent aesthetic facts exist",
    "Bt": "some judgments of taste are better than others",
    "Fd": "all aesthetic disagreement is faultless",
    "Ft": "the physical constants are fine-tuned for life",
    "Dg": "the universe was designed",
    "Mv": "a physical multiverse exists: many universes in which the physical constants differ",
    "Lm": "the liar sentence ('this sentence is false') is meaningful",
    "Ts": "truth is transparent: 'S is true' and S can always replace each other (intersubstitutivity)",
    "Cf": "causation is simple counterfactual dependence",
    "Ww": "causation is difference-making: every cause makes a difference to its effect, in some cases only when some other facts are kept the same",
    "Th": "causation is the transfer of a conserved quantity, such as energy, from cause to effect",
    "Pe": "in preemption cases, causes need not make a difference",
    "Pv": "an outcome is worse only if it is worse for someone (person-affecting)",
    "Wc": "choosing to conceive a child who will be worse off instead of one who will be better off is wrong",
    "Rp": "a huge population of lives barely worth living is better than a smaller, very happy one (repugnant conclusion)",
    "Ov": "the axiology violates another adequacy condition, e.g. the sadistic conclusion",
    "Tp": "objects persist by having temporal parts (perdurance)",
    "Pz": "only the present exists (presentism)",
    "Ch": "objects change their intrinsic properties",
    "Fn": "mental states are functional roles (functionalism)",
    "Ai": "a computer running a suitable program has genuine understanding",
    "Aq": "a zombie world is possible: a physical duplicate of our world that lacks phenomenal consciousness",
    "Dc": "moral obligations are constituted by God's commands (divine command theory)",
    "Ar": "morality would be arbitrary",
    "Lb": "the readiness-potential starts before the reported time of conscious choice",
    "Cw": "conscious choices start our acts",
    "Mc": "human mathematical reasoning is the output of a consistent formal system",
    "Oa": "human mathematical reasoning is the output of some formal system",
    "Gs": "we can know that our own Gödel sentence is true",
    "Vi": "the principles of justice are those chosen behind a veil of ignorance",
    "Bj": "the principles of justice govern the basic structure of society",
    "Mx": "maximin is the rational rule behind the veil",
    "Ut": "justice needs us to maximize aggregate well-being (total or average)",
    "Wf": "the best outcome is the one with the most aggregate well-being, total or average (welfarism)",
    "Hd": "only experiences are intrinsically good or bad for us (experientialism, including hedonism)",
    "Em": "we have reason not to plug into the experience machine",
    "Ds": "a name means the same as a description its speakers associate with it (descriptivism)",
    "Md": "Aristotle might not have taught Alexander",
    "Ct": "reference is fixed by causal-historical chains back to a naming",
    "Pw": "talk of possible worlds is indispensable to modal theorizing",
    "Ef": "abstract (ersatz) worlds cannot do the work of possible worlds",
    "Lr": "possible worlds are concrete universes like ours (modal realism)",
    "Ij": "inductive inference is justified",
    "Nj": "there is a non-circular justification of inductive inference",
    "Qc": "passing hard tests gives a reason to prefer a theory to other theories",
    "Ie": "we may rely on inference to the best explanation (it is justified)",
    "Tr": "time is real",
    "As": "A-properties (being past, present, future) are objective features of events",
    "Xa": "some event has incompatible A-properties",
    "Bc": "the actual world is feasible and no feasible world beats it",
    "Fe": "every possible world is feasible for God to create",
    "Bw": "some possible world without evil is better than every world with evil",
    "Mk": "there is a God who has middle knowledge",
    "Cc": "true counterfactuals of creaturely freedom exist",
    "Gd": "true counterfactuals of creaturely freedom have something that grounds their truth",
    "Hc": "true counterfactuals of creaturely freedom are wholly about what is before creation (hard facts)",
    "Tw": "transworld depravity holds: in every situation God could create, some creature would freely go wrong",
    "Fw": "some feasible world has moral good and no moral evil: free creatures do some good there and never do wrong",
    "Ne": "natural evil exists",
    "Fa": "natural evil is caused by the free choices of non-human creatures",
    "Gr": "gratuitous evil exists",
    "Uv": "for some evil, we know of no good that would justify God in allowing it",
    "Nr": "nonresistant nonbelief in God exists",
    "Pc": "completed crimes ought to be punished more than failed attempts",
    "Sx": "being caused by a reason suffices for acting for that reason",
    "Dv": "some behaviour is caused by a reason through a deviant causal chain",
    "Ak": "weakness of will (akrasia) happens: people freely act against their judgment of what is best",
    "Wn": "when free, we always do what we most desire",
    "Jw": "judging an act better is the same as desiring to do it more",
    "Pp": "justice needs what people hold to fit a pattern of distribution, e.g. equality",
    "Li": "people may freely transfer what they justly possess",
    "In": "keeping the pattern needs continual interference with what people hold and transfer",
    "Rv": "our language can say of a gappy sentence that it is not true",
    "Ka": "atheists have moral knowledge",
    "Kc": "moral knowledge needs knowledge of God's commands",
    "Vt": "conscious will can veto an act that brain activity has started",
    "Tg": "relief that a pain is over is rational and concerns its being past",
    "Wb": "individuals exist in only one world and have counterparts in others",
    "Hu": "de re modal statements are about the individual itself",
    "Ud": "there are absolutely undecidable mathematical truths",
    "Pk": "behind the veil, the parties cannot assign probabilities to positions",
    "Mi": "a name's meaning is just its referent",
    "Fp": "'Hesperus is Phosphorus' is informative, while 'Hesperus is Hesperus' is not",
    "Sc": "change needs one single object to have incompatible properties at different times",
    "Sb": "the boundary between clear cases and borderline cases is sharp",
    "Ig": "an immortal life would be good for the one whose life it is",
    # analysis of knowledge
    "Fj": "a justified belief can be false (fallibilism)",
    "Gl": "some justified true beliefs are true only by luck, being inferred from a justified false belief (Gettier cases)",
    "Br": "some justified true beliefs inferred from no false belief are true only by luck (fake-barn cases)",
    "Jk": "knowledge is justified true belief",
    "Nl": "knowledge is justified true belief with no false lemmas",
    "An": "knowledge can be analysed into true belief plus further conditions",
    "Ks": "knowing is itself a mental state",
    # epistemic justification
    "Ji": "whether a belief is justified depends only on what the subject can know by reflection",
    "Rl": "that a reliable process produced a belief is what mainly makes it justified (reliabilism)",
    "Nd": "a victim of a deceiving demon, with experiences just like ours, has beliefs as justified as ours",
    "Cv": "the beliefs of a reliable clairvoyant who has no reason to trust that ability are not justified",
    "Yc": "young children and animals have justified beliefs",
    "Hr": "a belief is justified only if the subject has a reason for it",
    "Ob": "only beliefs can be reasons for beliefs",
    "Fo": "some beliefs are justified without support from other beliefs (basic beliefs)",
    "Js": "some of our beliefs are justified",
    "Cr": "a belief can be justified by coherence alone, by fitting into a system of beliefs that support each other",
    "Iy": "a belief can be justified by an infinite chain of reasons, with no reason repeated",
    # knowledge sentences
    "Bl": "when little is at stake, the speaker in the bank cases says something true with 'I know the bank will be open'",
    "Bh": "when much is at stake, the speaker in the bank cases says something true with 'I do not know the bank will be open'",
    "Ns": "what is at stake for someone makes no difference to whether they know (purism)",
    "Cx": "the content of 'knows' differs with the context of the speaker (contextualism)",
    "Rx": "the truth of a knowledge sentence differs with the context of the one who assesses it (relativism)",
    "Dr": "people who say 'S knows p' and 'S does not know p' in different contexts disagree with each other",
    "Xo": "in an ordinary context, a speaker says something true with 'we know we are not brains in vats'",
    # a priori knowledge and concepts
    "Ap": "we have some a priori knowledge",
    "Ad": "a principled distinction exists between analytic and synthetic truths",
    "Ys": "some a priori knowledge is of synthetic truths",
    "Im": "any statement could rationally be revised because of experience",
    "Ni": "some concepts are innate: not learned from experience",
    "Hy": "learning a concept is testing a hypothesis that already uses that concept",
    # belief and credence
    "Fc": "belief is credence above a threshold (Lockean thesis)",
    "Bb": "credences are beliefs about probabilities",
    "Bk": "belief is more basic than credence",
    "Cj": "if it is rational to believe each of two propositions, it is rational to believe their conjunction",
    "Cb": "rational beliefs are consistent: they can all be true together",
    # Sleeping Beauty
    "Sp": "on waking, Sleeping Beauty's credence in heads ought to be one half",
    "Nv": "on waking, Sleeping Beauty gains no new evidence about the coin that she lacked on Sunday",
    "Ic": "given tails, Sleeping Beauty ought to give equal credence to its being Monday and its being Tuesday",
    "Mh": "if told that it is Monday, Sleeping Beauty's credence in heads ought to be one half",
    # rational disagreement
    "Un": "any evidence makes exactly one attitude toward a proposition rational (uniqueness)",
    "Lu": "given one's evidence, luck alone can fix which rational attitude one holds",
    "Eq": "on learning that an epistemic peer disagrees, one ought to give the peer's view the same weight as one's own (conciliationism)",
    "Mg": "epistemic peers disagree about how to respond to disagreement",
    # trolley cases and double effect
    "Sw": "turning the trolley in the switch case is permissible",
    "Dx": "harming someone as a means can be wrong when causing the same harm as a foreseen side effect is permissible (means principle, part of the doctrine of double effect)",
    "Lp": "turning the trolley in the loop case is permissible",
    "It": "whether an act is permissible can depend on what the agent intends",
    "Sf": "a bystander who would not turn the trolley onto himself, were that an option, may not turn it onto the one",
    "Da": "the duty not to kill someone outweighs the duty to save others from death, even five others (a strong form of the doctrine of doing and allowing)",
    # virtue ethics
    "Vr": "an act is right if and only if a virtuous agent would do it in the circumstances (virtue ethics)",
    "Dn": "whether an act is right is fixed by moral rules, such as duties and constraints, that do not depend on consequences alone (deontology)",
    "Ag": "a true theory of right acts can guide the choices of agents who are not virtuous",
    "Ip": "some acts are right for an agent who is not virtuous that a virtuous agent would never do, such as trying to overcome one's own vices",
    "Mz": "it can be wrong to violate a constraint even to prevent more violations of the same constraint by others",
    # eating animals
    "Sa": "animal suffering has direct moral weight",
    "Hs": "the suffering of humans who cannot reason has direct moral weight",
    "Fm": "most meat comes from farms that cause animals much suffering",
    "Nc": "most people can live healthy lives without eating meat",
    "Wm": "eating meat is wrong for those who can live healthy lives without it",
    "Df": "a single person's buying meat makes a difference to how many animals suffer",
    "Vg": "eating eggs and dairy from farmed animals is wrong",
    # abortion
    "Bp": "abortion in the first trimester is permissible in every case, for any reason",
    "Bf": "abortion in the first trimester is permissible when the pregnancy comes from rape or from sex with contraception that failed",
    "Fl": "killing a being is seriously wrong when it deprives the being of a future like ours",
    "Kf": "killing a fetus in the first trimester is seriously wrong",
    "By": "abortion in the first trimester is permissible in most cases",
    "Pq": "only beings who are self-conscious and can reason have a right to life (personhood view)",
    "Iw": "killing a healthy newborn infant is seriously wrong",
    "Bo": "a right to life does not include a right to use another person's body",
    "Rn": "a woman who becomes pregnant through voluntary sex with contraception gives the fetus a right to use her body",
    # human genetic engineering
    "Gt": "genetic therapy is permissible",
    "Ge": "genetic enhancement of humans is permissible",
    "Te": "a principled moral distinction separates genetic therapy from genetic enhancement",
    "Bn": "parents ought to choose, of the children they could have, the one expected to have the best life",
    "Gf": "we ought to accept our children as gifts, and not seek mastery over their traits",
    "Dz": "when parents choose a child's genes, the child cannot question or undo the plans they fixed in its genes as it can question and undo plans made in its upbringing",
    "Eg": "genetic enhancement does not differ morally from improving children through education and training",
    # environmental ethics
    "Nh": "some non-human natural things have intrinsic value",
    "Lx": "the last human alive would act wrongly in destroying all remaining plants and animals",
    "Ho": "wholes such as species and ecosystems have intrinsic value that can outweigh the good of individual organisms",
    "Ez": "it can be right to sacrifice individual people for the good of an ecosystem",
    # moral principles
    "Hz": "a feature that is a reason in one case can be no reason, or a reason the other way, in another case (holism of reasons)",
    "Gn": "the moral facts follow from true moral principles that a finite mind can learn",
    "Sv": "moral properties supervene on natural properties",
    "Ln": "we can learn moral concepts and apply them to new cases",
    # ought implies can
    "Oi": "one ought to do something only if one can do it",
    "Gi": "a moral ought must be able to guide the choice of the one it applies to",
    "Si": "someone who has made himself unable to keep a promise still ought to keep it",
    "Wd": "some people act wrongly",
    "Dl": "genuine moral dilemmas exist",
    "Gm": "if one ought to do each of two things, one ought to do both",
    # normative concepts
    "Rf": "the concept of a reason is the most basic normative concept",
    "Vf": "the concept of value is the most basic normative concept",
    "Of": "the concept of ought is the most basic normative concept",
    "Tf": "the concept of fittingness is the most basic normative concept",
    "Wk": "some reasons to admire a thing do not make it admirable (wrong kind of reasons)",
    # meaning of life
    "Ml": "some people live a meaningful life",
    "Mo": "a meaningful life needs engagement with things of objective value",
    "Mj": "a meaningful life needs God",
    "Vo": "objective value needs God: nothing would have objective value if God did not exist",
    "Sy": "Sisyphus, rolling a stone up a hill forever, would live a meaningful life if he loved rolling it",
    "Ci": "nothing we do matters when seen against the whole universe",
    # well-being
    "Dw": "well-being consists in the satisfaction of one's desires",
    "Ol": "well-being consists in having the things on an objective list",
    "Sg": "the satisfaction of a desire that a stranger recover from a disease, of which one never learns, makes one's own life go better",
    "Rz": "nothing is good for a person unless it engages what that person cares about, or would care about",
    # capital punishment
    "Cq": "capital punishment is sometimes permissible",
    "Mu": "people who commit murder deserve to die",
    "Er": "any system of capital punishment will sometimes execute innocent people",
    "Dk": "capital punishment deters murder better than imprisonment for life",
    # communitarianism and self-ownership
    "Rg": "the principles of justice can be justified without relying on any comprehensive view of the good life (the priority of the right over the good)",
    "Cm": "some of a person's attachments, e.g. to family, community or nation, partly make up who the person is: the person cannot stand back from them and revise them (constitutive attachments)",
    "Ca": "the distribution of natural talents is a common asset, whose benefits all members of society may share",
    "Ow": "each person completely owns their own body, talents and labour (self-ownership)",
    "Rd": "justice needs the government to tax some people to benefit the worse off (redistribution)",
    # capitalism and socialism
    "Sl": "we ought to prefer socialism to capitalism",
    "Ay": "socialism is achievable on a large scale",
    "Xp": "capitalism exploits workers: capitalists wrongly take part of the economic value that workers produce",
    "Sd": "socialist principles of equality and community are desirable",
    # legal positivism
    "Lw": "what the law is depends at bottom on social facts alone: the moral value of a rule matters to it only where an accepted social rule makes it matter (legal positivism)",
    "Lc": "every legal system says of itself that it has legitimate authority",
    "Pl": "in hard cases, judges are legally bound by moral principles whose force comes from their moral weight, not from their social source",
    "Uj": "some valid laws are unjust",
    "Tj": "judges sometimes disagree about what makes a statement of law true, while agreeing on all the relevant social facts (theoretical disagreement)",
    # gender
    "Gx": "being a woman or a man is being an adult human female or male (biological view)",
    "Gp": "being a woman or a man is having the gender identity of a woman or a man (psychological view)",
    "Gq": "being a woman or a man is having a place in a social structure: how one is seen and treated because of one's observed or imagined biological sex (social view)",
    "Ws": "all women share a single social position that makes them women",
    # gender categories
    "Ga": "we ought to define gender terms so that they best help to end gender injustice (ameliorative project)",
    "Kg": "we ought to keep gender categories with their present meaning",
    "Hg": "the best definition of 'woman' is the hierarchy analysis",
    "Xg": "we ought to work toward a society without gender categories",
    "Ti": "an acceptable concept of woman counts trans women as women",
    # race
    "Rb": "races are biologically real",
    "Ro": "races are real social groups, made by practices that sort people by observed or imagined ancestry (social view)",
    "Re": "racial essences exist",
    "Gc": "genetic clustering methods sort humans into a few populations by continent of ancestry, which match common racial divisions",
    # race categories
    "Ep": "racial categories, as now used, rest on the belief that racial essences exist",
    "Mr": "we ought to keep racial categories with their present meaning",
    "Kr": "we ought to use racial categories in some form",
    "Rq": "racial categories can be revised so that they stop resting on the belief that racial essences exist",
    "Tk": "fighting racial injustice needs categories for the groups into which people are sorted by race",
    # ideal and non-ideal theory
    "Iq": "to choose a path of reform toward a more just society, we first need to know what a perfectly just society is like (ideal theory comes first)",
    "Jc": "we can judge which of two societies is more just without knowing what a perfectly just society is like",
    "Fq": "principles of justice must be achievable by people as they are (feasibility constraint)",
    # properties and universals
    "Px": "properties exist",
    "Ua": "universals exist",
    "To": "tropes exist",
    "Cy": "properties are sets of their instances (class nominalism)",
    "Ir": "a thing has a property only by standing in a relation of instantiation to it",
    "Rm": "the likeness of things is primitive resemblance",
    "Hk": "some distinct properties have exactly the same actual instances, e.g. having a heart and having a kidney",
    # transcendent and immanent universals
    "Ub": "transcendent universals exist",
    "Uu": "some universals have no instances",
    "Wh": "one thing can be wholly located in two or more places at once",
    "Fs": "transcendent universals, if there are any, each have the property they are, e.g. largeness itself, if there is such a thing, is large (self-predication)",
    # principle of sufficient reason
    "Pd": "every fact has an explanation (principle of sufficient reason)",
    "Cu": "some facts are contingent",
    "Xn": "an explanation of a fact always necessitates it",
    "Nb": "a necessary concrete being exists",
    # metaontology
    "Qv": "many meanings of 'there exists' are equally good, and none is privileged (quantifier variance)",
    "Ey": "existence questions can be answered by trivial inferences from ordinary truths, e.g. from 'there is a table' to 'there is an object' (easy ontology)",
    "Hv": "existence questions have true answers that do not depend on which language we choose to speak",
    "Ev": "no possible observation could tell us whether composite objects exist",
    # statue and lump
    "St": "the statue and the lump of clay that makes it up are one and the same object",
    "Se": "the statue and the lump of clay both exist",
    "Sm": "the lump of clay could survive being squashed into a ball, but the statue could not",
    # time travel
    "Tt": "time travel into the past is possible",
    "Gk": "a time traveller can kill his grandfather before the traveller's father was conceived",
    "Gu": "a time traveller cannot kill his grandfather before the traveller's father was conceived, since the grandfather in fact lived to have children",
    # spacetime
    "Ss": "spacetime is a substance: spacetime points exist independently of the material things in them",
    "Hh": "two possible worlds alike in every relation among material things, but differing in which spacetime points those things occupy, are distinct possibilities",
    "Gy": "the laws of general relativity, with the state of the world at one time, fix exactly one possible future",
    "Rw": "whether an object rotates does not depend only on its relations to other material things",
    # quantum mechanics
    "Wq": "the wave function of a system describes all of its physical properties",
    "Lq": "the wave function always changes by the linear dynamics, never by collapse",
    "Dq": "every measurement has a single determinate outcome",
    "Hq": "particles have exact locations that the wave function does not describe (hidden variables)",
    "We": "the wave function describes an agent's information or degrees of belief, not a physical state",
    "Fv": "a preferred frame of simultaneity exists, though no observation can reveal it",
    "Os": "the systems that quantum mechanics describes have real physical states",
    "Qd": "physical systems set up separately have independent physical states (preparation independence)",
    "Qr": "some measurement outcomes happen by irreducible chance: nothing earlier fixes them",
    "Bq": "the probabilities that quantum mechanics gives for measurement outcomes are genuine probabilities of what will happen",
    # transcendental idealism
    "Td": "space and time are features of things in themselves",
    "Ik": "space and time are forms of intuition",
    "Wg": "the world in space and time had a start in time",
    "Kx": "we know objects only as they appear to us in space and time",
    "Ty": "we know that things in themselves affect us, causing our sensations",
    "Kt": "we can know things as they are in themselves",
    "Gw": "we know a priori which geometry space has",
    # continuum hypothesis
    "Cz": "the continuum hypothesis is either determinately true or determinately false",
    "Uw": "exactly one universe of sets exists",
    "Mw": "more than one universe of sets exists, each as real as the others, and the continuum hypothesis holds in some and fails in others",
    "Sk": "the concept of a set of real numbers is exact enough to fix which sets of real numbers exist",
    # perceptual experience
    "Hn": "some hallucination is, for its subject, indistinguishable from a veridical perception",
    "Ck": "a veridical perception and a hallucination indistinguishable from it are experiences of the same fundamental kind (common factor)",
    "Nk": "in veridical perception, the perceived objects themselves partly make up the experience (naive realism)",
    "Pm": "if something appears to a subject to have sensible qualities, then something the subject is conscious of has those qualities (phenomenal principle)",
    "Sj": "in every perceptual experience, what we are directly conscious of are mind-dependent objects (sense data)",
    "Tx": "on introspection, an experience shows only the qualities that its objects appear to have, not qualities of the experience itself (transparency)",
    "Rh": "the phenomenal character of an experience is fixed by what it represents (representationalism)",
    "Iv": "two experiences could represent exactly the same things and yet differ in phenomenal character (inverted spectrum)",
    # grounds of intentionality
    "Tl": "the content of a mental state is fixed by its causal relations and biological functions, which depend on evolutionary history (teleosemantics)",
    "Il": "the content of a mental state is fixed by its inferential role: by what it follows from and what follows from it",
    "Ii": "the content of a mental state is fixed by the best interpretation of the thinker's behaviour (interpretationism)",
    "Pg": "the content of a mental state is fixed by phenomenal consciousness (phenomenal intentionality)",
    "Pt": "the content of a mental state is a basic feature of it, fixed by nothing else",
    "Hw": "a being that starts to exist by chance as an exact physical duplicate of a thinker, with no history, would have thoughts with content",
    "Sq": "two thinkers who differ in some of their beliefs can still have thoughts with the same content",
    "Dy": "what our words mean and what our thoughts are about is determinate",
    "Uc": "some mental states with no phenomenal character, e.g. beliefs one is not now thinking of, have content of their own, not derived from conscious states",
    # propositional attitudes
    "Ba": "beliefs and desires exist",
    "Fy": "folk psychology, the ordinary theory that explains behaviour by beliefs and desires, is false",
    "Rk": "to have a belief is to have, stored in the brain, an internal representation with that content",
    "Dj": "to have a belief is to have a pattern of dispositions to behave, feel and think as if its content were true",
    "Hj": "to have a belief is to be in a state with a certain phenomenal character",
    "Nx": "a chess program can believe that it ought to move its queen out early without storing any representation with that content",
    "Bz": "a completely paralysed person, with no disposition to behave in any way, can still have beliefs",
    # propositions
    "Po": "propositions exist: things that are true or false and that we believe, assert and doubt",
    "Wz": "propositions are sets of possible worlds",
    "Sn": "propositions are structured abstract objects, built from the meanings of the parts of sentences",
    "Uq": "propositions are abstract objects with no parts",
    "Aj": "propositions are types of acts of predicating, e.g. the act of predicating being red of a rose",
    "Qi": "from 'she believes everything he says' and 'he says that snow is white' it follows that she believes that snow is white",
    "Hi": "one can believe one necessary truth without believing every other, e.g. a simple truth of arithmetic without a hard theorem",
    "Ux": "no structure of meanings, such as an ordered list, represents anything as being some way by its nature alone",
    "Lg": "we can understand infinitely many propositions only because they are built from parts we understand",
    "Ta": "acts and types of acts are not the kind of thing that is true or false",
    # semantic content
    "Mn": "the semantic content of every sentence is a complete proposition that context affects only through obvious indexicals such as 'I', 'here' and 'now' (minimalism)",
    "Lk": "the semantic content of some sentences depends on context beyond the obvious indexicals, but only through a limited set of expressions whose meaning needs a context (moderate contextualism)",
    "Ry": "no sentence has truth conditions independent of the context of its use (radical contextualism)",
    "Kh": "some sentences with no obvious indexical, such as 'the leaves are green', say something true in one context and false in another",
    # theories of truth
    "Co": "a statement is true because it corresponds to a fact (correspondence theory)",
    "Dh": "there is nothing more to truth than that 'S is true' and S can always replace each other: truth is not a substantive property (deflationism)",
    "Eh": "a statement is true if and only if it would be accepted at the ideal end of inquiry (epistemic theory of truth)",
    "Nf": "negative facts exist, e.g. the fact that there are no unicorns",
    "Tc": "the meaning of a sentence is given by the conditions under which it is true",
    "Kb": "every truth is knowable: some human or other finite knower could know it",
    "Uz": "some truths are never known by any human or other finite knower",
    # meaning and rule-following
    "Du": "what a speaker means by a word is fixed by how the speaker is disposed to use it",
    "Is": "what a speaker means by a word is fixed by an inner state, such as an image or a feeling, that guides the speaker's use",
    "Ma": "what a speaker means by a word is fixed by agreement in use with the speaker's linguistic community",
    "Mp": "what a speaker means by a word is a basic fact about the speaker, fixed by nothing else",
    "Nm": "meaning is normative: what a word means fixes how it ought to be applied, not how it will be applied",
    "Iz": "a person who lived alone from birth could follow rules and mean things by signs",
    "Fz": "no state of a finite mind could by itself fix how a word applies to infinitely many new cases",
    # saying and showing
    "Pj": "a sentence has sense only if it depicts a possible state of affairs by sharing its logical form (picture theory)",
    "Lf": "no sentence can depict the logical form that it shares with what it depicts",
    "Fh": "some sentence about logical form has sense",
    "Tq": "the picture theory itself has sense",
    "Ih": "the picture theory conveys insight into the nature of language and logic",
    # extended mind
    "Om": "Otto's notebook plays the same role in guiding his behaviour as biological memory plays in other people",
    "Xm": "Otto's notebook entries are part of his beliefs (extended mind)",
    "Kq": "Otto's notebook is coupled with his brain in a reliable way: always available, consulted at once and automatically trusted",
    "Ng": "every cognitive state has non-derived content: content that does not come from conventions or from the content of other states",
    "Nn": "the marks in a notebook have only derived content, which comes from conventions",
    # other minds
    "Og": "by the laws of nature, any system with the same fine-grained functional organization as a conscious being is conscious (organizational invariance)",
    "Bs": "some possible digital computer has the same fine-grained functional organization as a human brain",
    "Kd": "some possible digital computer is conscious by running the right program",
    "Iu": "a system is conscious exactly when it has integrated information (integrated information theory)",
    "Di": "a digital computer, running any program, has almost no integrated information",
    "Fr": "fish respond to injury as we do in pain: they trade pain against reward, and painkillers change their behaviour",
    "Fu": "fish are conscious",
    "Ce": "only animals with a cortex like ours are conscious",
    # aesthetic experience
    "Ae": "aesthetic experience is pleasure taken in attending to an object for its own sake",
    "Av": "aesthetic experience is perceptual attention to an object's form and sensible qualities",
    "Ax": "aesthetic experience is a kind of experience different from every other kind",
    "Tb": "some aesthetic experiences, e.g. of tragedy, are painful and not pleasant",
    "Lj": "some aesthetic experiences, e.g. of novels or of mathematical proofs, include no perception of sensible qualities",
    "Nq": "introspection finds no special kind of experience in attending to art, only ordinary attention",
    # Newcomb's problem
    "Oj": "in Newcomb's problem, taking only the opaque box is the rational choice",
    "Do": "if one option does better than another in every state of the world that the choice cannot causally affect, it is the rational choice (causal dominance)",
    "Ew": "the rational choice is the one with the most expected value, where the probabilities of states are taken given each option (evidential theory)",
    "Rj": "the predictor in Newcomb's problem is highly reliable, and the one who chooses knows it",
    "Wr": "a choice is rational if those who make it can be predicted to end up richer than those who do not",
    # units of selection
    "Gj": "some natural selection acts on genes",
    "Ok": "some natural selection acts on whole organisms",
    "Ru": "only things passed on as exact copies over many generations can be units of selection",
    "Gh": "a gene's effect on survival and reproduction depends on the other genes it is combined with",
    "Ox": "some genes spread while they lower the survival and reproduction of the organisms that carry them (meiotic drive)",
    # values in science
    "Ha": "scientists, as scientists, accept or reject hypotheses",
    "Pu": "some hypotheses, e.g. in pure research, do no practical harm when wrongly accepted",
    "Lv": "non-epistemic values properly affect the acceptance of every scientific hypothesis",
    "Vl": "non-epistemic values properly affect the acceptance of some scientific hypotheses",
    "Tz": "in toxicology, how much evidence is enough to call a chemical safe depends on how bad it would be to call it safe wrongly",
    # panpsychism
    "Ny": "consciousness cannot arise from things that wholly lack it (no radical emergence)",
    "Ph": "fundamental physical things have conscious experience (panpsychism)",
    "Kj": "our experiences arise by combining the experiences of our physical parts",
    # idealism and the external world
    "Oo": "ordinary physical objects exist independently of minds",
    "Up": "physical objects go on existing when no human or animal perceives them",
    "Yp": "some mind that is not a creature perceives every object that no creature perceives",
    # responses to external-world skepticism
    "Jn": "we are justified in believing that we are not brains in vats",
    "Xk": "our justification for believing that we are not brains in vats rests on our justified perceptual beliefs about ordinary objects",
    "Xj": "we have justification to believe we are not brains in vats that does not rest on our perceptual beliefs",
    "Xe": "our experiences alone, not our perceptual beliefs, favour the hypothesis that we are not brains in vats over the hypothesis that we are",
    "Xr": "a reliable process can justify our belief that we are not brains in vats without evidence that favours it",
    "Xt": "practical reasons make it rational to trust, without evidence, that we are not brains in vats",
    # pragmatic arguments for theism
    "Ee": "practical reasons for a belief never make it rational in any way, epistemic or practical",
    "Es": "our evidence leaves it open whether God exists",
    "Wa": "believing in God has a larger expected value than not believing",
    "Bg": "believing in God is rational in some way, epistemic or practical",
    # classical and non-classical logic
    "El": "excluded middle is a law of logic: 'S or not S' holds for every statement S",
    "Ec": "explosion is a law of logic: from a contradiction, every statement follows",
    "Xc": "some contradictions are true",
    "Xl": "the laws of logic could rationally be revised because of experience",
    # foundations of mathematics
    "La": "arithmetic is part of logic: it follows from laws of logic and definitions alone",
    "Lo": "logic alone proves that infinitely many things exist",
    "Fg": "mathematics is a game played with symbols by rules, and its statements are not about anything",
    "Ko": "a mathematical statement is true only if it has a constructive proof",
    "Nt": "every mathematical object, the numbers included, is a set",
    "Us": "mathematics is about structures: a number is a place in a structure",
    "Wo": "some fact fixes which sets the natural numbers are",
    # metaphilosophy
    "Mq": "philosophy uses only the methods of the natural sciences",
    "Py": "some philosophical knowledge is a priori",
    "Ia": "intuitions about cases are evidence in philosophy",
    "Vv": "intuitions about cases differ between cultures and with the order in which the cases are given, though neither makes a difference to which answer is true",
    # teletransportation and mind uploading
    "Tu": "the replica that a teletransporter builds from new cells is psychologically continuous with the person scanned",
    "Tv": "a person survives teletransportation: the replica is that person",
    "Ue": "a person survives uploading that destroys the brain: the brain is scanned and destroyed, and a computer emulation of it runs",
    "Ug": "a person survives uploading in which computer parts that do the same work replace the neurons one at a time",
    "Uk": "a computer emulation of a human brain would be conscious",
    # the hard problem and zombies
    "Sz": "physical truths say only how things are structured and how that structure changes",
    "Xh": "a zombie is ideally conceivable: the physical truths do not a priori entail that anything is conscious (explanatory gap)",
    "Mm": "physical things have intrinsic natures that physics does not describe, and consciousness rests on these natures",
    "Qj": "our judgments that consciousness exists give us reason to believe that it exists",
    "Qm": "our judgments that consciousness is hard to explain have a complete physical and functional explanation in which consciousness plays no part",
    # ontological arguments
    "Go": "possibly a maximally great being exists",
    "Gz": "possibly no maximally great being exists",
    "Gg": "we understand the idea of a greatest thinkable being: one than which no greater being can be thought of",
    "Eo": "existing in reality makes a thing greater than existing only in the understanding (existence is a real predicate)",
    "Xi": "a greatest thinkable island exists",
    "Mb": "a maximally great being exists",
    # moral argument
    "Bm": "moral facts that hold independently of human attitudes are brute necessary truths: nothing outside them makes them hold",
    # necessary connection
    "Na": "causes necessitate their effects: given the cause, the effect must happen (necessary connection)",
    "Kk": "we can know that causes necessitate their effects",
    "Id": "we have an idea of necessary connection as a feature of causes and effects themselves, not of our minds",
    "Io": "we have an impression of necessary connection in causes and effects themselves, not only a feeling of expecting the effect",
    # interlevel metaphysics
    "Vs": "supervenience alone can state how higher-level facts depend on lower-level facts",
    "Vd": "identity alone can state how higher-level facts depend on lower-level facts: higher-level properties are lower-level properties",
    "Vz": "realization alone can state how higher-level facts depend on lower-level facts",
    "Vn": "a general relation of grounding, distinct from identity, realization and every other more particular relation, is needed to state how higher-level facts depend on lower-level facts",
    "Nz": "some higher-level properties, e.g. moral properties, are not functional roles",
    "Ms": "some higher-level properties are realized by different lower-level properties in different systems",
    # which beings are conscious
    "Hf": "a mental state is conscious only if its subject has a thought about that very state",
    "Nw": "newborn human infants are conscious",
    "Ke": "cats are conscious",
    "Bu": "insects are conscious",
    "Bx": "insect brains do not have enough neurons to support consciousness",
    "Vp": "plants are conscious",
    "Aa": "some computer programs that exist now, such as large language models, are conscious",
    # practical reason
    "Hm": "every reason for acting depends on some desire of the agent",
    "Am": "some agents have no desire that being moral would serve",
    "Ku": "the principles of practical reason get their authority from being constitutive of acting: anyone who acts at all is bound by them",
    "Kv": "everyone has a reason to be moral, no matter what they desire",
    "Wi": "practical reason is practical wisdom: the virtuous person's ability to see what a good human life calls for in each situation",
    "Qp": "practical reason gives a procedure that any agent, wise or not, can follow",
    "Qx": "phenomenal concepts explain the explanatory gap, and what makes them explain it has a physical explanation",
    # free speech (Zh, the harm principle, is shared with assisted dying and drug laws)
    "Zh": "the government may limit the liberty of adults only to prevent harm to others (harm principle)",
    "Za": "the law may ban hate speech",
    "Zb": "hate speech harms the people it targets, beyond offending them",
    "Zc": "in open debate, true views tend in time to win out over false ones (marketplace of ideas)",
    "Zg": "a law against hate speech would in time be used to silence views that are only unpopular",
    "Ze": "it is permissible for large social media platforms to remove lawful posts for the views they express",
    "Zf": "a few large social media platforms are now the main place of public debate",
    # assisted dying
    "Ya": "the law may forbid assisted dying for adults of sound mind who are terminally ill and ask for it",
    "Yb": "even with safeguards, a law that allows assisted dying would lead some vulnerable people, such as the old, the disabled or the poor, to end their lives under pressure",
    "Yf": "intentionally ending an innocent person's life is always wrong, even when that person asks for it (sanctity of life)",
    "Yu": "some patients who are terminally ill suffer in ways that no care can relieve without ending their lives",
    "Ye": "killing someone is not in itself morally worse than letting them die",
    # drug laws (Zh and Ow are shared)
    "Qa": "the law may punish adults for using drugs such as cocaine or heroin",
    "Qh": "using drugs such as cocaine or heroin harms mainly those who use them, not other people",
    "Qe": "addiction takes away the free choice of those who are addicted to a drug",
    "Qf": "punishing drug use does more harm than the drug use it prevents",
    "Qg": "the law may punish adults for drinking alcohol",
    # immigration (Ow is shared)
    "Ja": "a country may refuse to let in peaceful foreigners who are not fleeing persecution (right to exclude)",
    "Jb": "freedom to move to and live in any part of one's own country is a human right",
    "Jg": "no one deserves the advantages of being born in a rich country",
    "Jd": "a people has a right to govern itself, including a right to choose who joins it and to keep its shared culture",
    "Je": "a country ought to give more weight to the interests of its own citizens than to the interests of foreigners",
    "Jf": "immigration in large numbers makes the lowest-paid citizens worse off",
    # war and pacifism
    "Wp": "war is sometimes permissible",
    "Ki": "a person may kill an attacker when that is the only way to save an innocent life, their own or another's",
    "Wv": "every war kills some civilians",
    "Ls": "sometimes no peaceful means of ending a conflict remains",
    "Vh": "war to stop a mass killing in another country is sometimes permissible",
    "Xb": "deliberately killing civilians to win a war is sometimes permissible",
    # giving to the distant poor
    "Qk": "one ought to save a child drowning in a pond in front of one, even at the cost of one's expensive clothes",
    "Yw": "giving money to the most effective aid charities saves lives at a low cost",
    "Yn": "distance makes no moral difference: the life of a stranger far away counts as much as the life of a stranger nearby",
    "Yg": "well-off people have a duty to give some of their money to save the lives of distant poor people",
    "Yh": "well-off people share in causing global poverty, through trade rules and other institutions that harm poor people",
    "Ym": "people who give money ought to give it where it does the most good",
    # guns and self-defence
    "Ur": "law-abiding adults have a right to own a gun",
    "Uh": "armed citizens help protect a people against a government that turns tyrannical",
    "Uy": "more guns in private hands lead to more deaths from guns",
    "Ui": "the state may ban most private ownership of guns",
    "Uf": "the state may make a person get a licence, after a background check, before owning a gun",
    # affirmative action
    "Va": "giving some weight to an applicant's race in university admissions or hiring is sometimes permissible",
    "Vq": "the best-qualified applicants deserve the places",
    "Vw": "some racial groups still suffer from the effects of past racial injustice",
    "Vk": "equal opportunity needs more than equal treatment: people of every group need real chances to develop their talents",
    "Vb": "giving some weight to an applicant's race in university admissions or hiring helps the applicants it favours",
    "Vm": "a racially diverse student body or workforce benefits everyone in it",
    # minimum wage (Ow is shared)
    "Mf": "the government ought to set the minimum wage at a living wage",
    "Yy": "anyone who works forty hours a week ought to have enough money to meet the basic costs of living",
    "Ll": "a minimum wage set at a living wage would lift many low-paid working families out of poverty",
    "Jo": "a minimum wage set at a living wage would cost many low-paid workers their jobs or working hours",
    # wealth tax (Ow is shared)
    "Wu": "the government ought to tax the wealth of the very rich every year, not only their income (wealth tax)",
    "Xv": "great wealth gives the very rich far more power over politics than other citizens have",
    "Zv": "without a wealth tax, the part of all wealth that the very rich own keeps growing",
    "Zr": "a wealth tax would raise little money, because the very rich would move their wealth or themselves abroad, or hide what they own",
    "Zn": "money that has already been taxed as income ought not be taxed again just because its owner keeps it",
    "Xf": "most of the wealth of the very rich comes from income that has already been taxed",
    # universal basic income
    "Uo": "the government ought to pay every adult a universal basic income enough to meet basic needs",
    "Yr": "everyone ought to have enough money to live on without having to accept whatever work is offered",
    "Al": "within a few decades, machines will do so much of the work now done by people that many people will be unable to earn a living from work",
    "Jt": "a universal basic income enough to meet basic needs would lead many people to stop working or to work much less",
    "Eb": "people who are able to work and who live on what others produce ought to contribute something in return",
    "Kz": "a universal basic income enough to meet basic needs would cost more than a country could raise in taxes without great harm to its economy",
    # free trade and protection (Je is shared with immigration)
    "Zz": "a country ought to give some of its industries protection from foreign competition",
    "Jy": "imports from countries where wages are low cost many workers their jobs, and many of those workers never find work as good again",
    "En": "some new industries can grow strong enough to compete with foreign rivals only if they are protected from foreign competition for a time",
    "Oz": "free trade makes each country that takes part in it richer as a whole, even though some of its people lose",
    "Zj": "people have a right to buy goods from whoever they choose, wherever the seller lives",
    # universal healthcare (Ow is shared)
    "Ld": "the government has a duty to pay, from taxes, for at least a decent minimum of healthcare for everyone living in the country",
    "Ly": "everyone has a right to at least a decent minimum of healthcare, whether or not they can pay",
    "Oe": "justice needs people with the same talents and effort to have the same chances in life (fair equality of opportunity)",
    "Yz": "systems in which the government pays for everyone's healthcare give health as good as systems in which most people pay through private insurance, at a lower total cost",
    "Wx": "systems in which the government pays for everyone's healthcare make patients wait longer for healthcare, and give them less access to new drugs, than systems in which most people pay through private insurance",
    # climate policy
    "Zk": "the world's governments have a duty to cut greenhouse gas emissions to near zero by about 2050, even at a large cost to people alive now",
    "Yl": "the well-being of people who will live later counts as much as the well-being of people alive now: a harm does not matter less because it comes later",
    "Zo": "unless greenhouse gas emissions are cut to near zero by about 2050, climate change will harm people who live later far more than cutting them would cost people alive now",
    "Yd": "people who will live in 2100 will be much richer than people alive now, even with climate change",
    "Zw": "those most able to pay ought to pay most of the cost of a problem that many people share (ability to pay)",
    "Yt": "rich countries have a duty to pay most of the cost of fighting climate change, including help for poor countries to cut their emissions and to adapt",
    "Zs": "those whose emissions cause harm ought to pay for that harm, in proportion to their emissions (polluter pays)",
    "Ei": "the countries that are now rich caused most of the carbon dioxide emissions from burning coal, oil and gas since 1850",
    # surveillance and privacy
    "Jj": "it is permissible for the government to collect and keep the communication records of all its citizens, without suspecting them of any crime",
    "Jz": "everyone has a right not to have their communication records collected by the government unless there is good reason to suspect them of a crime (right to privacy)",
    "Jp": "collecting the communication records of all citizens prevents many terrorist attacks that watching only suspects would miss",
    "Ju": "a person who does nothing wrong loses nothing of value when the government collects their communication records, if the records are never misused",
    "Xq": "records that the government collects about all its citizens will in time be used against people who did nothing wrong, such as journalists, protesters or political opponents",
    # policing and prisons (Rt and Cs are shared with punishment and capital punishment)
    "Qt": "the main aim of prison ought to be to rehabilitate offenders: to help them live without crime after release",
    "Vc": "prisons whose main aim is harsh punishment prevent at least as much crime as prisons whose main aim is to rehabilitate offenders",
    "At": "governments ought to move a large part of the money that now goes to the police to social services such as mental health care, housing and youth work",
    "Eu": "money given to social services such as mental health care, housing and youth work prevents more violent crime than the same money given to the police",
    "My": "more police lead to less violent crime",
    # inheritance tax (Oe is shared with healthcare, Li with justice)
    "Zt": "the government ought to tax large inheritances at a high rate",
    "Yi": "large inheritances make the differences in wealth between families larger in each new generation",
    "Zx": "a high tax on large inheritances would lead the rich to save and invest much less, and so make the whole economy grow more slowly",
    "Xs": "wealth that was taxed as income ought not be taxed again when its owner dies and leaves it to others",
    "Xx": "most of the wealth passed on in large inheritances was already taxed as income",
    # billionaires and desert (Dd is shared with justice)
    "Az": "some people deserve to own a billion dollars or more",
    "Zl": "most of those who own a billion dollars or more gained it by building firms that sell goods or services people choose to buy, not by inheritance, monopoly power or favours from government",
    "Le": "most of the difference between the wealth of a billionaire and the wealth of others who worked as hard and as well comes from luck",
    "Lz": "no one deserves what comes to them by luck",
    "Ej": "people deserve reward only for their effort and for the risks and costs they take on, not for the value that their work happens to produce",
    # rent control (Li is shared with justice and inheritance tax)
    "Qn": "the government ought to limit by law how much landlords may raise rents (rent control)",
    "Yo": "everyone has a right to a secure home at a rent they can afford",
    "Yv": "rent control lets many tenants remain in homes that rising rents would otherwise force them to leave",
    "Zp": "rent control leads landlords to offer less housing for rent, which raises the rents that other tenants pay",
    "Qu": "rents are high in many cities mainly because rules on the use of land stop enough homes from being built",
    # automation and jobs (Al is shared with basic income)
    "Jq": "the government ought to slow the use of machines that replace workers, e.g. by a tax on such machines",
    "Wj": "everyone who is able to work ought to have a real chance to earn a living by work",
    "Jv": "workers who lose their jobs to machines are owed enough help to keep them from being made worse off by the change",
    "Jl": "workers who lose their jobs to machines earn much less for many years after, and the help they get makes up little of what they lose",
    "Wy": "machines that replace workers make the country that uses them richer as a whole, even though some of its people lose",
    "Kn": "no one has a moral right to keep a job when someone finds a way to get the work done at a lower cost",
    # price gouging (Li is shared with justice)
    "Xd": "the government ought to ban price gouging: raising the prices of necessities far above their ordinary prices in an emergency",
    "Xu": "it is wrong for a seller to raise the prices of necessities far above their ordinary prices in an emergency",
    "Yq": "a ban on price gouging leads to worse shortages of necessities in an emergency than there would be without the ban",
    "Ek": "in an emergency, prices far above ordinary prices bring in few more necessities: mostly they move the necessities there are to those who can pay most",
    "Lh": "in an emergency, necessities ought to go first to those who need them most, not to those who can pay most",
    "Zi": "a seller who sells necessities in an emergency at prices far above their ordinary prices does no greater wrong than a seller who does not sell them there at all",
    # experts or voters (Ky and Oy are shared with compulsory voting)
    "Me": "on some political questions, the final choice ought to rest with those who know most about them, not with all citizens equally",
    "Ky": "people have a right not to have political power used over them by those who choose incompetently or dishonestly (the competence principle)",
    "Jx": "most citizens who vote know so little about politics that they cannot judge well which policies would serve even their own aims",
    "Np": "on some political questions, those who know most about them would choose policies that serve citizens better than the policies chosen by a vote in which all citizens count equally",
    "Op": "the right way to share political power is whatever way leads to the best policies for those governed: equal votes have no value in themselves",
    "Oy": "treating citizens as equals needs an equal say for each of them in political choices",
    "Qo": "any test of political knowledge would give more power to groups that are already richer and more educated, and their choices would favour their own interests and views over those of others",
    # compulsory voting (Oy, Ky and Zh are shared)
    "Be": "it is permissible for the government of a democracy to fine citizens who do not vote in national elections (compulsory voting)",
    "Wl": "citizens of a democracy have a moral duty to vote in national elections",
    "Yj": "compulsory voting makes governments choose policies that serve poor citizens better, because poor citizens then vote as much as rich citizens",
    "Xy": "citizens who would vote only if they were fined for not voting know less about politics, on average, than citizens who vote freely",
    # nationalism and globalism (Jd, Je and Cm are shared)
    "Zm": "each country ought to keep the final say over its own laws, and not be bound by laws made by a supranational body (national sovereignty)",
    "Zq": "people are willing to pay taxes to help those in need, and to trust one another, mainly when they share a national identity",
    "Zu": "some great dangers, such as climate change, pandemics and nuclear war, can be overcome only if countries are bound by laws made by a supranational body",
    "Zy": "every person has equal moral worth, whatever country they belong to (moral cosmopolitanism)",
    # civil disobedience (Ah is shared with politics)
    "Qw": "it is sometimes morally permissible for citizens of a democracy to break a law in protest against a serious injustice",
    "Ff": "citizens of a democracy have a moral duty to obey every one of its laws, even an unjust law",
    "If": "a seriously unjust law gives no one a moral duty to obey it",
    "Jm": "breaking laws in public protest has helped to end some serious injustices sooner than lawful means alone would have, as with racial segregation in the United States",
    "No": "when some citizens break laws in protest because they judge them unjust, others come to break laws they merely dislike, and respect for the law declines",
    "Oh": "it is sometimes morally permissible for citizens of a democracy to break a law in secret or while evading punishment, to resist a serious injustice",
    # political violence and protest (Ki is shared with war and guns, Oy with experts or voters)
    "Or": "it is sometimes morally permissible for protesters in a democracy to use violence against people in protest against a serious injustice",
    "Ql": "it is sometimes morally permissible for protesters in a democracy to damage or destroy things that others own, such as shop windows, cars or machines, in protest against a serious injustice, when no person is hurt or put in danger",
    "Qz": "in a democracy, protests in which protesters hurt people or damage what others own turn public opinion against the protesters' cause, and so set the cause back more than they help it",
    "Um": "in a democracy, protests in which protesters hurt people or damage what others own have sometimes won changes in policy that peaceful protest alone had not won",
    # term and age limits (Ky is shared with experts or voters)
    "Vu": "the law of a democracy ought to limit the number of terms of office that one person may serve as president or prime minister",
    "Vy": "the law of a democracy ought to bar people over a fixed age, such as seventy-five, from becoming or staying president or prime minister",
    "Xz": "presidents and prime ministers who face no limit on their number of terms of office tend to use the power of their office to stay in it, by weakening the elections, courts and press that could remove them",
    "Yx": "most people over seventy-five think and remember less well than they did when younger, enough to make them lead a government less well",
    "Baa": "term limits make government worse, because they force leaders out when they have the most experience, and leaders in their last term of office have less reason to serve voters well",
    "Bab": "in a democracy, only the voters ought to judge whether a candidate is fit to lead the government",
    # reparations (Vw is shared with affirmative action)
    "Bac": "the governments of countries that carried out slavery or colonial rule owe reparations for it today, to the descendants of those who were enslaved or ruled, or to their countries",
    "Bad": "a country's government owes repair for grave wrongs that the country did, even after all who did them or suffered them have died",
    "Bae": "no person owes repair for a wrong that was done before they were born",
    "Baf": "much of the wealth of some rich countries today comes from slavery or colonial rule",
    "Bag": "help given to people by their present need, whatever their ancestry, would do as much as reparations to repair any lasting harm of slavery and colonial rule",
    # parents' right (school choice, theology in public life, social media and children)
    "Vj": "parents have a right to choose how their own children are brought up and taught, including in the parents' own beliefs and values, within limits that protect the children from serious harm",
    # state neutrality (theology in public life, marriage and family policy)
    "He": "the government ought to favour none of the views of the good life that its citizens hold, including their beliefs about God, over the others (state neutrality)",
    # school choice and elite schools (Vj and Oe are shared)
    "Nu": "the government ought to give parents the public money that pays for their child's schooling as a school voucher, which they may spend at any school they choose, public or private (school vouchers)",
    "Jh": "pupils who use school vouchers to move from public schools to private schools learn more, on average, than they would have learned if they had stayed in the public schools",
    "Jr": "school vouchers lead private schools to fill their places with the pupils who need least help, and leave public schools with more of the pupils who need most help",
    "Oq": "it is permissible for the law to allow private schools and selective schools, even where they give a better education than the schools open to all",
    "Ou": "private and selective schools give their pupils better chances of places at the best universities, and of jobs that pay well, than pupils of the same ability get at the schools open to all",
    # theology in public life (Vj and He are shared)
    "Qq": "it is permissible for citizens and lawmakers to support a law that binds everyone for theological reasons alone",
    "Qy": "laws that bind everyone ought to be supported only by reasons that every reasonable citizen can accept, whatever their beliefs about God (public reason)",
    "Tn": "asking citizens to support laws only for reasons that others can accept wrongs those whose most basic reasons are theological reasons: it asks them to leave out of public life the beliefs by which they live",
    "Vx": "it is permissible for a country to have an established church",
    "Xw": "the government ought to fund faith schools on the same terms as public schools",
    # social media and children (Vj is shared)
    "Yk": "the government ought to forbid social media platforms to let children under sixteen have accounts",
    "Zd": "heavy use of social media is one of the main causes of the rise in anxiety and depression among teenagers since about 2012",
    "Caa": "the government has a duty to protect children from serious harm to their health, including their mental health, even when their parents allow what harms them",
    "Cab": "parents who choose to can keep their own children off social media, or limit their use of it, by settings on their phones and by family rules, without leaving them cut off from their friends",
    "Cac": "an age limit for social media accounts can be enforced only by making every user, including adults, prove their age, e.g. by an identity document or a scan of their face",
    "Cad": "children of thirteen to fifteen have a right to take part in life online: to speak, to learn and to meet others there",
    # marriage and family policy (He and Eb are shared)
    "Cae": "the government ought to give married couples advantages in tax or benefits that couples who are not married do not get",
    "Caf": "marriage itself makes parents more likely to stay together, and their children better off, than the same parents would be if they raised their children without marrying",
    "Cag": "advantages in tax or benefits for married couples lead few couples to marry, or to stay married, who would not have done so without them",
    "Cah": "the government ought to pay parents a regular sum of money for each child they raise, whatever the parents' income and whether or not they work (universal child benefit)",
    "Cai": "the cost of raising children ought to be shared by all citizens, not carried by parents alone, since everyone depends on the next generation",
    # cancel culture and accountability (Zb and Zc are shared)
    "Cak": "it is sometimes permissible to press an employer to fire someone, or a publisher to drop them, because of lawful views they have expressed outside their work",
    "Cal": "it is permissible for anyone to refuse to work with, buy from or listen to someone because of the political views that person expresses (freedom of association)",
    "Cam": "the fear of losing one's job or one's friends now keeps many people from saying what they think about political questions",
    "Can": "the law ought to forbid employers to fire workers for lawful political views that the workers express outside their work",
    "Cao": "no one's job ought to depend on the lawful political views they express outside their work",
    # nationalism: self-government alone (Jd adds choosing members and keeping a culture)
    "Eaa": "a people has a right to govern itself",
}

# Notes shown with an atom under "Precise wording" (site) and in DICTIONARY.md. STRONGER: where the
# atlas states an atom more strongly than its usual source does.
STRONGER = {
    "M": "most internalists hold a weaker form: a moral judgment motivates unless the agent is "
         "practically irrational (defeasible internalism). The atlas states the strict form.",
    "Fk": "it adds that God's knowledge cannot be wrong and covers every future free act. Open "
          "theists deny that God knows future free acts. The argument for theological fatalism needs "
          "both parts.",
    "Tw": "the free will defense needs only that transworld depravity is possible (Plantinga 1974). "
          "The atlas states that it holds.",
    "Gi": "the definition from base notions says that some reason for the act guides the person, "
          "not only that it is able to guide.",
    "Ag": "the definition from base notions says that the theory guides every agent who is not "
          "virtuous, not only that it can guide.",
    "Uo": "many who argue for a basic income propose, at first, one smaller than what basic needs "
          "cost, the highest a country can keep paying (Van Parijs & Vanderborght 2017). The atlas "
          "states the version enough to live on, the one the public debate is about.",
    "Qy": "Rawls 1997 applies public reason only to constitutional essentials and questions of basic "
          "justice, and lets citizens give theological reasons too, if they also give public reasons "
          "in due course (the proviso). The atlas states it for every law that binds everyone; the "
          "word «alone» in the claim on theological reasons leaves room for the proviso.",
}
# Other notes on one atom.
NOTES = {
    "In": "'continual interference' is Nozick's own strong phrase. Critics reply that fixed rules "
          "in the background, such as taxes, can keep a pattern without continual interference.",
    "Gj": "'acts on' has one sense for genes and organisms: the unit whose differences in fitness "
          "selection acts on, as in the debate between Dawkins and Sober & Lewontin. Hull 1980 "
          "separates two roles: replicators, which are copied (such as genes), and interactors, "
          "which meet the environment (often organisms). In his terms genes can be the replicators "
          "and organisms the interactors at the same time. The atlas does not encode this split.",
}
NOTES["T"] = ("realists read this in a robust sense. Quasi-realists accept the same sentence in a "
              "minimal sense (Blackburn 1993), so the atlas lets quasi-realism keep it.")
NOTES["Ok"] = NOTES["Gj"]
# Atoms whose "can", "could" or "possible" speak of possible cases (possibilist atoms).
POSSIBLE = ("Mz", "Dx", "It", "Ez", "Fj", "Cr", "Iy", "Tt", "Bs", "Kd", "Iv", "Fi")
POSSIBLE_NOTE = ("'can', 'could' and 'possible' here speak of possible cases: the claim says that "
                 "some possible case is like this, not that an actual case is.")
WE_NOTE = "'we' and 'our' mean the people the claim is about: human beings in general."
TRAVELLER_NOTE = ("'a time traveller' means one traveller in the story, the same one in both "
                  "claims about killing the grandfather (Lewis 1976).")


def atom_notes():
    """{atom: [note, ...]}: the strength note first ("Stronger than the usual source: ..."),
    then NOTES and the notes on possible cases, "we" and the time traveller."""
    import re
    out = {a: [f"Stronger than the usual source: {n}"] for a, n in STRONGER.items()}
    for a, n in NOTES.items():
        out.setdefault(a, []).append(n)
    for a in POSSIBLE:
        out.setdefault(a, []).append(POSSIBLE_NOTE)
    for a, t in ATOMS.items():
        if re.search(r"\b(we|our|us)\b", t):
            out.setdefault(a, []).append(WE_NOTE)
    for a in ("Gk", "Gu"):
        out.setdefault(a, []).append(TRAVELLER_NOTE)
    return out

# Technical terms used in atom texts: term → (definition, source).
TERMS = {
    "leeway freedom": ("The ability to do otherwise: at the time of acting, more than one "
                       "act was available to the agent.", "van Inwagen 1983; Frankfurt 1969", "lean/NoChoice.lean: World.Leeway"),
    "source freedom": ("Being the source of one's acts in the way moral responsibility "
                       "needs. Some say this needs the act to be ultimate (nothing outside "
                       "the agent completely determines it); others deny it.",
                       "Kane 1996; Pereboom 2001; McKenna 2008"),
    "morally responsible": ("Able to deserve praise or blame for an act.",
                            "Fischer & Ravizza 1998"),
    "determinism": ("The state of the world at one time, together with the laws of nature, "
                    "fixes exactly one future.", "van Inwagen 1983", "lean/NoChoice.lean: World.Det"),
    "laws of nature": ("The general facts that govern, or summarize, how events unfold.",
                       "Armstrong 1983; Lewis 1973"),
    "keep premises": ("The two premises that no available act leads to a world with a "
                      "different past, and that no available act leads to a world where our "
                      "laws of nature fail.", "van Inwagen 1983"),
    "agent causation": ("Causation of an event by an agent as a substance, not by events or "
                        "states in the agent.", "Chisholm 1964; O'Connor 2000"),
    "phenomenal consciousness": ("The feature a state has when there is something it is "
                                 "like to be in it.", "Nagel 1974; Block 1995"),
    "non-physical": ("That does not supervene on physical states.", "Kim 1984", "lean/Mind.lean: Mental.NonPhysical"),
    "causally closed": ("Every physical event that has a cause has a sufficient physical cause.",
                        "Kim 1998; Papineau 2002"),
    "overdetermined": ("Having two distinct causes, each sufficient on its own. Overdetermined in the genuine sense: also, each cause could happen without the other and would then still bring the effect about.", "Kim 1998; Bennett 2003", "lean/Exclusion.lean: Overdetermined"),
    "non-natural facts": ("Facts that are not facts of the natural sciences and do not reduce to "
                          "them.", "Moore 1903"),
    "moral judgments": ("Sincere judgments that an act is right or wrong, or that a thing is "
                        "good or bad.", ""),
    "necessarily motivate": ("Anyone who sincerely makes the judgment has some motivation to act "
                             "on it (internalism).", "Smith 1994"),
    "mind-independent": ("Holding regardless of what anyone believes, desires or would "
                         "approve of.", ""),
    "human attitudes": ("What people believe, desire or would approve of.", ""),
    "evil": ("Suffering or wrongdoing that a wholly good being would, other things equal, "
             "prevent.", "Mackie 1955"),
    "sufficient cause": ("A cause that, if it happens, guarantees the effect, given the laws.",
                         "Kim 1998"),
    "functional roles": ("Defined by typical causes, effects and relations to other states, "
                         "not by what realizes them.", "Putnam 1967; Lewis 1972"),
    "genuine understanding": ("Understanding meaning, not only manipulating symbols by their shape.",
                              "Searle 1980"),
    "functional duplicate": ("A being with exactly the same functional organization.",
                             "Block 1978; Chalmers 1996"),
    "divine command theory": ("An act is right or wrong because God commands or forbids it.",
                              "R. M. Adams 1999"),
    "arbitrary": ("Holding for no reason: God could have commanded the opposite with equal "
                  "reason (Euthyphro's second horn).", "Plato, Euthyphro 10a"),
    "readiness-potential": ("A slow rise in brain activity before voluntary movement.",
                            "Kornhuber & Deecke 1965; Libet 1985"),
    "formal system": ("A set of axioms and rules that a computer can check mechanically.",
                      "Gödel 1931"),
    "Gödel sentence": ("A sentence that says of itself that the system cannot prove it; a "
                       "consistent system cannot prove its own.", "Gödel 1931"),
    "veil of ignorance": ("Choosing principles without knowing one's own place, talents or "
                          "values in society.", "Rawls 1971"),
    "maximin": ("Choose the option whose worst outcome is best.", "Rawls 1971"),
    "aggregate well-being": ("The total or average of everyone's well-being.",
                          "Sidgwick 1874; Harsanyi 1955"),
    "hedonism": ("Only pleasure and pain are good or bad for a person in themselves.",
                 "Bentham 1789; Feldman 2004"),
    "experientialism": ("Only experiences are intrinsically good or bad for a person; hedonism "
                        "is one form of it.", ""),
    "experience machine": ("A machine that gives you any experiences you desire while you float "
                           "in a tank.", "Nozick 1974"),
    "descriptivism": ("A name means what a description associated with it means, e.g. "
                      "'Aristotle' = 'the teacher of Alexander'.", "Frege 1892; Russell 1910-11"),
    "causal-historical chains": ("Uses of a name connected, speaker to speaker, back to a first "
                                 "naming of the object.", "Kripke 1980"),
    "possible worlds": ("Complete ways things could have been.", "Lewis 1986"),
    "ersatz": ("Possible worlds taken as abstract objects, e.g. maximal consistent sets of "
               "propositions.", "R. M. Adams 1974; Plantinga 1974"),
    "modal realism": ("Every possible world exists concretely, just as ours does.", "Lewis 1986"),
    "inductive inference": ("Inferring unobserved cases from observed ones, e.g. the future "
                            "from the past.", "Hume 1748"),
    "non-circular justification": ("A justification that does not itself rely on inductive "
                                   "inference.", "Hume 1748"),
    "inference to the best explanation": ("Inferring that the hypothesis that best explains the "
                                          "evidence is true.", "Harman 1965; Lipton 2004"),
    "A-properties": ("Being past, present or future; they change as time passes.",
                     "McTaggart 1908"),
    "natural evil": ("Suffering not caused by human choices, e.g. from earthquakes and "
                     "disease.", "Hick 1966"),
    "gratuitous evil": ("Evil that a perfect being could prevent without losing a greater good "
                        "or allowing a worse evil: a better feasible world lacks it.", "Rowe 1979", "lean/Theology.lean: Creation.Gratuitous"),
    "nonresistant nonbelief": ("Not believing in God through no resistance or fault of one's "
                               "own.", "Schellenberg 1993"),
    "failed attempts": ("Trying to commit a crime and failing through circumstances outside "
                        "one's control.", "Feinberg 1995"),
    "deviant causal chain": ("A reason causes the behaviour, but not in the ordinary way, e.g. a "
                             "climber's desire to drop his partner unnerves him so that he "
                             "drops him.", "Davidson 1973"),
    "akrasia": ("Freely acting against one's own judgment of what is best.",
                "Aristotle c. 350 BC; Davidson 1970"),
    "pattern of distribution": ("Distribution that differs as some dimension differs, e.g. "
                                "need, merit or equality.", "Nozick 1974"),
    "basic structure": ("The central rules of a society, such as its laws, property rules and "
                        "markets, that together fix the rights and duties of people and how they "
                        "share the gains of social life.", "Rawls 1971; Rawls 1993"),
    "retribution in distribution": ("The principle that only those guilty of a crime may be "
                                    "punished, justified because it is fair to each person, not "
                                    "by the consequences, while punishment as a whole aims at "
                                    "good consequences.", "Hart 1968"),
    "gappy": ("Neither true nor false.", "Kripke 1975"),
    "veto": ("Stopping an act already started, before it is carried out.", "Libet 1999"),
    "counterparts": ("Individuals in other worlds that resemble one closely enough to represent "
                     "what one could have done.", "Lewis 1968"),
    "de re": ("About a particular individual, e.g. 'Humphrey could have won'.", "Kripke 1980"),
    "absolutely undecidable": ("Neither provable nor refutable by any method humans can use, "
                               "not just in one formal system.", "Gödel 1951"),
    "informative": ("Able to extend knowledge; not knowable just by understanding the "
                    "sentence.", "Frege 1892"),
    "borderline cases": ("Cases where it is unclear, even with complete information, whether the "
                         "predicate applies.", "Fine 1975"),
    "immortal life": ("A life that never ends.", "Williams 1973"),
    "ultimate": ("Not necessitated by conditions no one has a choice about.", "Kane 1996", "lean/NoChoice.lean: World.Ultimate"),
    "respond to reasons": ("A mechanism responds to reasons if, as a rule, it sees reasons "
                           "as reasons and, in some situation with sufficient reason to act "
                           "differently, would lead to a different act (the formal "
                           "definition has only the second part).",
                           "Fischer & Ravizza 1998", "lean/NoChoice.lean: Agent.ReasonsResponsive"),
    "supervene": ("B supervenes on A if any two possible worlds alike in A are alike in B.",
                  "Kim 1984; Lewis 1983", "lean/Mind.lean: Mental.Supervenes"),
    "physical properties": ("Properties that physics, or sciences that reduce to it, ascribe.",
                            "Smart 1959; Kim 1998"),
    "feasible": ("A world is feasible if the creator can bring it about, given what free "
                 "creatures would freely do in it.", "Plantinga 1974; Flint 1998", "lean/Theology.lean: Creation.feasible"),
    "middle knowledge": ("God's knowledge, before choosing what to create, of what every "
                         "possible free creature would freely do in every possible situation.",
                         "Molina 1588; Flint 1998", "lean/Theology.lean: Molinist"),
    "counterfactuals of creaturely freedom": ("Conditionals of the form 'if creature C were in "
                                              "situation S, C would freely do A'.",
                                              "Plantinga 1974; Flint 1998"),
    "grounds": ("What makes a truth true: a fact or thing in virtue of which it holds.",
                "R. M. Adams 1977; Hasker 1989"),
    "transworld depravity": ("A creature has it if, in every feasible world where it is "
                             "significantly free, it freely goes wrong at least once.",
                             "Plantinga 1974"),
    "God": ("A perfect being: omnipotent, omniscient and wholly good.",
            "Anselm 1078; Plantinga 1974"),
    "omnipotent": ("Able to bring about any feasible world.",
                   "Flint & Freddoso 1983", "lean/Theology.lean: Creation.feasible"),
    "omniscient": ("Knowing every truth, including truths about the future.", ""),
    "wholly good": ("Morally perfect: never acting wrongly.", ""),
    "perfectly loving": ("Always seeking, for their own good, a conscious personal "
                         "relationship with every creature able to have one.",
                         "Schellenberg 2015"),
    "zombie": ("A physical duplicate of a conscious being that is not conscious.",
               "Chalmers 1996"),
    "zombie world": ("A possible world that is a physical duplicate of ours but has no "
                     "phenomenal consciousness.", "Chalmers 1996",
                     "lean/Mind.lean: Mental.ZombiePossible"),
    "epistemic reasons": ("Normative facts about what one ought to believe, given one's "
                          "evidence.", "Cuneo 2007"),
    "brains in vats": ("Brains kept alive in a vat, to which a computer gives experiences "
                       "like ours.", "Putnam 1981"),
    "future contingents": ("Statements about future events that are neither necessary nor "
                           "impossible, e.g. 'there will be a sea battle tomorrow'.",
                           "Aristotle, De Interpretatione 9"),
    "eternalism": ("Past, present and future times, and what is in them, are equally real.",
                   "Sider 2001"),
    "infallibly": ("Without possible error: necessarily, if God believes p, then p.",
                   "Pike 1965"),
    "hard facts": ("Facts wholly about the past: every world with our past agrees on them. "
                   "If no available act leads to a world with a different past, no one "
                   "has a choice about them.", "Ockham c. 1320; Fischer 1983", "lean/NoChoice.lean: World.AboutPast"),
    "soft facts": ("Facts about the past that are partly about the future, e.g. 'it was true "
                   "yesterday that I will act tomorrow'.", "Ockham c. 1320; M. M. Adams 1967"),
    "psychological continuity": ("Overlapping chains of direct psychological connections: "
                                 "memories, intentions, beliefs, character.", "Parfit 1984"),
    "fission": ("A case where one person's psychology continues completely in two later people, "
                "e.g. each brain hemisphere is transplanted.", "Parfit 1984; Wiggins 1967"),
    "personal identity over time": ("A person at one time being the same person as a person at "
                                    "another time.", "Locke 1694; Parfit 1984"),
    "multiple occupancy": ("The view that two people can share one body before a fission: each "
                           "later person continues one of them.", "Lewis 1976"),
    "what matters in survival": ("What gives a person reason for special concern about their "
                                 "own future.", "Parfit 1984"),
    "human animals": ("Members of the human species, taken as biological organisms.",
                      "Olson 1997"),
    "immaterial souls": ("Non-physical substances that have mental states and can exist without "
                         "a body.", "Swinburne 1984"),
    "abstract mathematical objects": ("Objects such as numbers and sets that are not in space or "
                                      "time and have no causes or effects.", "Benacerraf 1973"),
    "indispensable": ("Science cannot be expressed without quantifying over it.",
                      "Quine 1981; Putnam 1971"),
    "approximately true": ("Close to the truth, including about unobservable things.",
                           "Psillos 1999"),
    "retribution": ("Punishing because the offender deserves it, not for the consequences.",
                    "Kant 1797"),
    "basic desert": ("Desert that holds only because of what the agent knowingly did, not "
                     "because of good consequences or agreements.", "Pereboom 2001; Feinberg 1970"),
    "act consequentialism": ("An act is right if and only if no alternative act has better "
                             "overall consequences.", "Sidgwick 1874"),
    "agent-relative constraints": ("Rules that forbid each agent to do certain things, stated "
                                   "in terms of what that agent does.", "Nozick 1974; Scheffler 1982"),
    "footbridge": ("The trolley case in which the only way to save five is to push one person "
                   "off a bridge into the trolley's path.", "Thomson 1976"),
    "prenatal non-existence": ("The time before one's conception.", "Lucretius c. 50 BC"),
    "necessitation": ("Laws are relations between universals that make their instances happen.",
                      "Armstrong 1983"),
    "control": ("An agent controls something if what the agent chooses fixes whether it "
                "happens.", "Nagel 1979"),
    "predictively successful": ("Making new predictions that come true.", "Putnam 1975"),
    "externalism": ("The content of some thoughts depends on things outside the thinker "
                    "(water vs. twin-water).", "Putnam 1975; Burge 1979"),
    "a priori": ("Knowable by reflection alone, without empirical evidence.", ""),
    "warrant": ("What gives a belief positive epistemic standing: justification or "
                "entitlement.", "Wright 2000; Burge 1993; cf. Plantinga 1993"),
    "entitlement": ("Positive epistemic standing that a belief or trust has without evidence "
                    "that the subject can give.", "Burge 1993; Wright 2004"),
    "transmits": ("Warrant for the premises gives warrant for the conclusion through the "
                  "inference.", "Wright 1985; Davies 1998"),
    "authority": ("A government has authority if its citizens have a duty to obey its laws because "
                  "they are its laws.", "Wolff 1970; Raz 1986"),
    "consented": ("Agreed to the government's authority, explicitly or tacitly.", "Locke 1689"),
    "weakness of will": ("Freely acting against one's own judgment of what is best (akrasia).",
                         "Davidson 1970"),
    "conscious will": ("The ability to choose consciously what to do.", "Libet 1999; Wegner 2002"),
    "act for reasons": ("Act because of things that, as the agent sees them, count in "
                        "favour of the act.", "Davidson 1963"),
    "composite objects": ("Objects with proper parts.", "van Inwagen 1990"),
    "proper part": ("A part of a thing that is not the whole thing.", ""),
    "composition is restricted": ("Some collections of things do not make up any further "
                                  "object.", "van Inwagen 1990"),
    "vague": ("Having borderline cases.", "Williamson 1994; Fine 1975"),
    "sharp cutoffs": ("An exact point, e.g. a number of grains, where the predicate stops "
                      "applying.", "Williamson 1994"),
    "faultless": ("Two people disagree and neither makes an error.", "Kölbel 2004; MacFarlane 2014"),
    "fine-tuned": ("Small changes in the physical constants would make life impossible.",
                   "Collins 2009"),
    "multiverse": ("Many universes, in which the physical constants differ.", ""),
    "physical multiverse": ("Many physical universes, in which the physical constants differ, "
                            "e.g. as some theories in physics predict; not the "
                            "possible worlds of modal realism.", "Leslie 1989; Carr 2007"),
    "liar sentence": ("The sentence 'this sentence is false'.", ""),
    "intersubstitutivity": ("'S is true' and S can replace each other in any context that is "
                            "not a quotation.", "Field 2008"),
    "difference-making": ("c makes a difference to e if, had c not happened or been different, "
                          "e would not have happened or would have been different, in some cases "
                          "only when some other facts are kept the same.", "Lewis 2000; Woodward 2003"),
    "simple counterfactual dependence": ("c causes e exactly when, had c not happened, e would not "
                                         "have happened.", "Hume 1748; Lewis 1973",
                                         "lean/Metaphysics.lean: Causation.Cf"),
    "energy": ("A physical quantity that the laws of nature keep the same in a closed system; one "
               "body gives some of it to another body when it moves that body.", ""),
    "conserved quantity": ("A physical quantity whose total the laws of nature keep the same "
                           "in a closed system, e.g. energy.", "Salmon 1984; Dowe 2000"),
    "preemption": ("A case where a backup cause would have caused the effect if the actual "
                   "cause had not.", "Lewis 1973"),
    "person-affecting": ("Outcomes are better or worse only by being better or worse for "
                         "someone.", "Parfit 1984"),
    "repugnant conclusion": ("A huge population of lives barely worth living is better than a "
                             "smaller, very happy one.", "Parfit 1984"),
    "adequacy condition": ("A condition any acceptable population axiology must meet.",
                           "Arrhenius 2000"),
    "presentism": ("Only present things exist.", "Prior 1970; Merricks 1999"),
    "temporal parts": ("Parts of an object that exist at only one time and, at that time, "
                       "overlap everything that is part of the object then.", "Lewis 1986; Sider 2001"),
    "intrinsic properties": ("Properties an object has independently of anything else, e.g. "
                             "shape.", "Lewis 1986"),
    "causation": ("The relation between a cause and what it causes.", ""),
    "counterfactual": ("A conditional of the form 'if it were that p, it would be that q'.",
                       "Lewis 1973"),
    "axiology": ("A theory of which outcomes are better than which.", ""),
    "sadistic conclusion": ("Adding a few lives not worth living can be better than adding "
                            "many lives worth living.", "Arrhenius 2000"),
    "perdurance": ("Persisting by having temporal parts at different times.", "Lewis 1986"),
    "functionalism": ("The view that mental states are functional roles.",
                      "Putnam 1967; Lewis 1972"),
    "welfarism": ("Only well-being matters to how good an outcome is.", "Sen 1979"),
    "internalism": ("The view that a sincere moral judgment brings with it some motivation "
                    "to act on it.", "Smith 1994"),
    "defeasible internalism": ("The view that a sincere moral judgment brings with it some "
                               "motivation to act on it, unless the person who makes it is not "
                               "rational.", "Smith 1994"),
    "universals": ("Properties that are one and the same in all the things that have them.",
                   "Armstrong 1978"),
    "block universe": ("Another name for eternalism.", ""),
    "fallibilism": ("The view that a belief can be justified and yet false.", ""),
    "Gettier cases": ("Cases of justified true belief that is true only by luck, so that it "
                      "seems not to be knowledge, e.g. a true belief inferred from a justified "
                      "false belief.", "Gettier 1963"),
    "fake-barn cases": ("Cases where one sees a real barn in a region of fake barns that look "
                        "just like real ones, so one's justified true belief that it is a barn "
                        "is true only by luck.", "Goldman 1976"),
    "no false lemmas": ("The condition that a belief is not inferred from any false belief.",
                        "Clark 1963"),
    "reliabilism": ("The view that a belief is justified if and only if a reliable process "
                    "produced it.", "Goldman 1979"),
    "coherence": ("The way the beliefs of a system support each other and fit together "
                  "without conflict.", "BonJour 1985"),
    "bank cases": ("Two cases where a speaker has the same evidence that the bank will be open "
                   "on Saturday. When little is at stake, saying 'I know it will be open' seems "
                   "true; when much is at stake, saying 'I do not know' seems true.",
                   "DeRose 1992"),
    "purism": ("The view that what is at stake for someone makes no difference to whether "
               "they know.", "Fantl & McGrath 2009"),
    "contextualism": ("The view that the content of 'knows' differs from one speaker's context "
                      "to another, as the content of 'here' does.",
                      "Cohen 1988; DeRose 1992; Lewis 1996"),
    "relativism": ("The view that whether a knowledge sentence is true depends on the context "
                   "from which it is assessed.", "MacFarlane 2005"),
    "analytic": ("True in virtue of meaning alone.", "Kant 1781; Quine 1951"),
    "synthetic": ("True partly in virtue of how the world is, not by meaning alone.",
                  "Kant 1781"),
    "credence": ("A degree of confidence in a proposition, from zero to one.", "Ramsey 1926"),
    "Lockean thesis": ("Believing a proposition is having a credence in it above some "
                       "threshold below one.", "Foley 1992"),
    "fair coin": ("A coin as likely to land heads as tails.", ""),
    "Sleeping Beauty": ("An agent put to sleep on Sunday. A fair coin is tossed. On heads she is "
                        "woken on Monday only; on tails on Monday and Tuesday, with her memory "
                        "of the Monday waking erased. Each time she wakes, she does not know "
                        "which day it is.", "Elga 2000"),
    "uniqueness": ("The view that, for any evidence and proposition, exactly one attitude "
                   "toward the proposition is rational on that evidence.",
                   "Feldman 2007; White 2005"),
    "epistemic peer": ("A person as well placed as oneself to judge a question: alike in "
                       "evidence and in skill at judging it.", "Kelly 2005"),
    "conciliationism": ("The view that disagreement with an epistemic peer ought to lower one's "
                        "confidence, e.g. by giving the peer's view the same weight as one's "
                        "own.", "Elga 2007; Christensen 2007"),
    "switch case": ("The trolley case in which a bystander can turn a trolley, which will kill five "
                    "people, onto another track, where it will kill one person.",
                    "Thomson 1985 (the driver's version: Foot 1967)"),
    "loop case": ("A switch case in which the other track loops back to the five, so that the "
                  "trolley would kill them if the one person's body did not stop it.", "Thomson 1985"),
    "as a means": ("As a way of bringing about a goal: the harm is part of how the good outcome "
                   "comes about.", ""),
    "foreseen side effect": ("A consequence of an act that the agent expects but does not intend, "
                             "either as a goal or as a means.", ""),
    "doctrine of double effect": ("The principle that harming someone as a means to a good goal "
                                  "can be wrong when causing the same harm as a foreseen side "
                                  "effect is permissible, where harming as a means is intending "
                                  "the harm as a means.", "Aquinas c. 1270; Quinn 1989; criticized by Foot 1967"),
    "means principle": ("The principle that harming someone as a means can be wrong when causing "
                        "the same harm as a foreseen side effect is permissible. The doctrine of "
                        "double effect is this principle with as a means fixed by what the agent "
                        "intends.", "Quinn 1989; Tadros 2016"),
    "doctrine of doing and allowing": ("The principle that it is worse to kill someone than to "
                                       "allow someone to die, other things equal.",
                                       "Foot 1967; Woollard 2015"),
    "virtues": ("Stable traits of character, such as honesty, courage and kindness, from which a "
                "person acts and feels well.", "Aristotle c. 350 BC; Hursthouse 1999"),
    "virtuous": ("Having the virtues.", ""),
    "virtuous agent": ("An agent who has the virtues and acts from them.", "Hursthouse 1999"),
    "virtue ethics": ("The view that an act is right if and only if a virtuous agent would "
                      "characteristically do it in the circumstances.",
                      "Anscombe 1958; Hursthouse 1999"),
    "deontology": ("The view that whether an act is right is fixed by moral rules, such as duties "
                   "and constraints, that do not depend on consequences alone.",
                   "Kant 1785; Ross 1930"),
    "abortion": ("Ending a pregnancy in a way that kills the fetus.", ""),
    "first trimester": ("The first three months of a pregnancy.", ""),
    "future like ours": ("A future with experiences, activities and projects of the kind that "
                         "make our own futures valuable to us.", "Marquis 1989"),
    "self-conscious": ("Conscious of oneself as a subject that continues over time.",
                       "Tooley 1972"),
    "right to life": ("A right not to be killed.", ""),
    "personhood view": ("The view that only persons, beings who are self-conscious and can reason, "
                        "have a right to life.", "Tooley 1972; Warren 1973"),
    "genetic therapy": ("Changing a human's genes, e.g. in an embryo, to prevent or cure disease.",
                        ""),
    "genetic enhancement": ("Changing a human's genes to improve traits beyond what health needs, "
                            "e.g. memory or height.", "Sandel 2007; Harris 2007"),
    "intrinsic value": ("Value a thing has because of its intrinsic properties, not because of "
                        "its relations to anything else.", "Moore 1903; cf. Korsgaard 1983"),
    "ecosystem": ("The living things of a place together with their physical environment.", ""),
    "holism of reasons": ("The view that whether a feature is a reason, and which way it counts, "
                          "can differ from one case to another.", "Dancy 2004"),
    "moral dilemmas": ("Cases where one ought to do each of two things but cannot do both.",
                       "Williams 1965; Marcus 1980"),
    "fittingness": ("The relation of an attitude to an object it suits, e.g. of fear to danger, "
                    "or of admiration to what is admirable.", "Chappell 2012; McHugh & Way 2016"),
    "wrong kind of reasons": ("Reasons for an attitude given by the benefits of having it, not by "
                              "features of its object, e.g. a demon's threat to punish us unless "
                              "we admire him.", "Rabinowicz & Rønnow-Rasmussen 2004"),
    "meaningful life": ("A life that has significance beyond the "
                        "pleasure in it, e.g. through love, achievement or creation.",
                        "Wolf 2010; Metz 2013"),
    "objective value": ("Value that does not depend on anyone's attitudes toward the thing that "
                        "has it.", ""),
    "robust": ("Of facts: real in more than the minimal sense in which any true sentence states "
               "a fact.", "Enoch 2011; cf. Blackburn 1993 (quasi-realism)"),
    "objective list": ("A list of things good for anyone, e.g. knowledge, friendship and "
                       "achievement, whether or not one desires them.", "Parfit 1984; Finnis 1980"),
    "capital punishment": ("Punishment by death.", ""),
    # political, legal and social philosophy
    "priority of the right over the good": ("The view that principles of justice can be "
                                            "justified without relying on any view of the good "
                                            "life.", "Rawls 1971; Sandel 1982"),
    "constitutive attachments": ("Attachments that partly make up who a person is, so that the "
                                 "person cannot simply stand back from them and choose them "
                                 "anew.", "Sandel 1982"),
    "comprehensive view": ("A view of what is good in human life as a whole, not only in "
                           "the rules of a society.", "Rawls 1993"),
    "common asset": ("Something whose benefits all members of a group may share.", "Rawls 1971"),
    "self-ownership": ("The view that each person has over their own body, talents and labour "
                       "all the rights that an owner has over a thing.",
                       "Nozick 1974; Cohen 1995"),
    "redistribution": ("Taxing some people to benefit others, e.g. the worse off.", ""),
    "means of production": ("Land, machines and other resources used to produce goods.", ""),
    "socialism": ("An economy in which the means of production are owned in common, by the "
                  "public or by workers.", "Cohen 2009; Roemer 1994"),
    "capitalism": ("An economy in which the means of production are privately owned and labour "
                   "is hired in markets.", ""),
    "capitalists": ("Owners of means of production who hire workers to use them.", ""),
    "exploits": ("Takes for oneself surplus value: the economic value that workers produce "
                 "beyond what their wages pay for.", "Marx 1867; Roemer 1982"),
    "economic value": ("What a good is worth in exchange; on the labour theory, the labour "
                       "time needed to produce it.", "Marx 1867"),
    "achievable": ("Able to be brought about, and kept stable, by people as they are.",
                   "Gilabert & Lawford-Smith 2012"),
    "socialist principles": ("The principles that people ought to have equal access to the "
                             "goods of life, and that they ought to care for and serve one "
                             "another, not only trade for gain.", "Cohen 2009"),
    "legal positivism": ("The view that what the law is depends at bottom on social facts, not "
                         "on the moral value of the law.", "Hart 1961; Raz 1979"),
    "hard cases": ("Cases in which no clear legal rule fixes the outcome.", "Dworkin 1975"),
    "valid law": ("A rule that is part of the law of a society, so that its courts ought to "
                  "apply it.", "Hart 1961"),
    "theoretical disagreement": ("Disagreement about what makes statements of law true, not "
                                 "about which social facts hold.", "Dworkin 1986"),
    "biological sex": ("Whether a body is female or male.", ""),
    "gender identity": ("A person's inner sense of which gender is their own.", ""),
    "ameliorative project": ("Defining a concept by what it ought to be used for, so that it "
                             "best serves a chosen aim, not by how it is now used.",
                             "Haslanger 2000"),
    "hierarchy analysis": ("The definition of 'woman' as someone who is systematically "
                           "subordinated because of observed or imagined bodily features taken "
                           "as evidence of a female role in reproduction.", "Haslanger 2000"),
    "trans women": ("People who were sorted as male at birth and who live as women or have the "
                    "gender identity of a woman.", ""),
    "racial essences": ("Inherited features, shared by all members of a race, that explain much "
                        "of their character and behaviour.", "Appiah 1996"),
    "genetic clustering methods": ("Statistical methods that sort individuals into a chosen "
                                   "number of groups by how similar their genes are.",
                                   "Rosenberg et al. 2002"),
    "ideal theory": ("A theory of a perfectly just society, which assumes that everyone complies "
                     "with its principles and that conditions are favourable.", "Rawls 1971"),
    "feasibility constraint": ("The view that principles of justice must be achievable.",
                               "Gilabert & Lawford-Smith 2012"),
    # metaphysics: properties, ontology, space, time and quantum mechanics
    "tropes": ("Properties that are particular: the colour of this ball belongs to this ball alone "
               "and is distinct from the colour of any other ball, however alike.",
               "Williams 1953; Campbell 1990"),
    "class nominalism": ("The view that a property is the set of all its actual and possible "
                         "instances.", "Lewis 1983; Lewis 1986"),
    "instantiation": ("The relation between a thing and one of the universals it has.", "Armstrong 1978"),
    "primitive resemblance": ("Likeness between things that is not explained by anything they "
                              "share, such as universals.", "Rodriguez-Pereyra 2002"),
    "transcendent universals": ("Universals that are abstract and can exist without instances.",
                                "Russell 1912"),
    "self-predication": ("The view that transcendent universals each have the property they are.",
                         "Vlastos 1954"),
    "principle of sufficient reason": ("The principle that every fact has an explanation: a "
                                       "reason why it holds and not otherwise.",
                                       "Leibniz 1714; Pruss 2006"),
    "contingent": ("True, but possibly false.", ""),
    "necessary being": ("A thing that could not have failed to exist.", ""),
    "carves reality at its joints": ("Matches the structure that the world has independently of "
                                     "our language.", "Sider 2011"),
    "quantifier variance": ("The view that 'there exists' can mean many things, each as good as "
                            "the others.", "Hirsch 2002"),
    "existence questions": ("Questions whether things of some kind exist, e.g. numbers, "
                            "properties or composite objects.", ""),
    "easy ontology": ("The view that existence questions can be answered by trivial inferences "
                      "from ordinary truths, with only the rules of use of our terms.",
                      "Thomasson 2015"),
    "time travel": ("Travel on which the traveller's own time and the time of the world differ, "
                    "e.g. arriving before one started.", "Lewis 1976"),
    "time traveller": ("Someone who makes a journey of time travel.", ""),
    "spacetime": ("Space and time taken together as one whole.", "Minkowski 1908"),
    "spacetime points": ("The smallest places in spacetime: each is a place at a time.", ""),
    "general relativity": ("The physical theory of gravity on which spacetime is curved by the "
                           "material things in it.", "Einstein 1915"),
    "quantum mechanics": ("The physical theory of very small material things, such as "
                          "electrons.", ""),
    "wave function": ("The mathematical object that quantum mechanics uses to describe a system "
                      "and to give the probabilities of measurement outcomes.", ""),
    "linear dynamics": ("The rule of quantum mechanics by which a wave function changes smoothly "
                        "over time, so that a sum of states changes into the sum of their later "
                        "states.", "Schrödinger 1926"),
    "collapse": ("A sudden change of the wave function, at a measurement or by chance, into one "
                 "that gives a single outcome probability one.",
                 "von Neumann 1932; Ghirardi, Rimini & Weber 1986"),
    "hidden variables": ("Physical quantities, such as the locations of particles, that a theory "
                         "adds to the wave function.", "Bohm 1952"),
    "preferred frame of simultaneity": ("A single objective fact about which distant events "
                                        "happen at the same time.", ""),
    "things in themselves": ("Things as they are independently of how they appear to any mind.",
                             "Kant 1781"),
    "forms of intuition": ("Ways in which anything must appear to us in sensation, which come "
                           "from our own minds and not from the things that appear.", "Kant 1781"),
    "continuum hypothesis": ("The statement that no set is larger than the set of natural numbers "
                             "and smaller than the set of real numbers.",
                             "Cantor 1878; Gödel 1940; Cohen 1963"),
    "natural numbers": ("The numbers 0, 1, 2 and so on.", ""),
    "real numbers": ("The numbers that measure continuous quantities, such as lengths.", ""),
    "veridical perception": ("A perception of things as they really are.", ""),
    "hallucination": ("An experience as of perceiving something that is not there.", ""),
    "common factor": ("A fundamental kind of experience that a veridical perception shares with a "
                      "hallucination indistinguishable from it.", "Martin 2004"),
    "naive realism": ("The view that, in veridical perception, the perceived objects themselves "
                      "partly make up the experience.", "Campbell 2002; Martin 2004"),
    "phenomenal principle": ("The principle that if something appears to have sensible qualities, "
                             "something has them.", "Robinson 1994"),
    "sensible qualities": ("Qualities that can be perceived, such as colours, sounds and shapes.", ""),
    "sense data": ("Objects of direct consciousness in experience that, on most theories, "
                   "depend on the one who perceives them.", "Russell 1912"),
    "mind-dependent": ("Existing only as an object of some mind's experience.", ""),
    "transparency": ("The feature of experience that introspection finds only the qualities its "
                     "objects appear to have.", "Harman 1990"),
    "phenomenal character": ("What it is like for the subject to have an experience.", "Nagel 1974"),
    "representationalism": ("The view that the phenomenal character of an experience is fixed by "
                            "what it represents.", "Harman 1990; Tye 1995"),
    "inverted spectrum": ("A case of two experiences that represent the same colours but differ in "
                          "phenomenal character, e.g. one person's red looks like another's green.",
                          "Locke 1690; Shoemaker 1982"),
    "teleosemantics": ("The view that mental content is fixed by causal relations and biological "
                       "functions.", "Millikan 1984; Papineau 1987"),
    "biological functions": ("The effects of a trait that explain why natural selection favoured "
                             "it.", "Millikan 1984"),
    "evolutionary history": ("The history of how a kind of living thing has come to exist by "
                             "natural selection.", ""),
    "natural selection": ("The process in which inherited differences in survival and "
                          "reproduction make some inherited traits more common.", "Darwin 1859"),
    "inferential role": ("The pattern of inferences that a state or sentence takes part in: what "
                         "it follows from and what follows from it.", "Block 1986"),
    "interpretationism": ("The view that mental content is fixed by the best interpretation of a "
                          "thinker's behaviour.", "Davidson 1973; Dennett 1987"),
    "intentionality": ("The feature of mental states of being about things: having content.",
                       "Brentano 1874"),
    "phenomenal intentionality": ("Intentionality fixed by phenomenal consciousness.",
                                  "Horgan & Tienson 2002; Kriegel 2013"),
    "folk psychology": ("The ordinary theory that explains and predicts behaviour by beliefs and "
                        "desires.", "Churchland 1981"),
    "semantic content": ("What a sentence says, in a context, by virtue of its meaning.", ""),
    "indexical": ("A word whose reference depends on the context of its use, such as 'I', "
                  "'here' or 'now'.", "Kaplan 1989"),
    "minimalism": ("The view that context affects the semantic content of a sentence only through "
                   "obvious indexicals.", "Borg 2004; Cappelen & Lepore 2005"),
    "moderate contextualism": ("The view that context affects semantic content beyond the obvious "
                               "indexicals, but only through a limited set of expressions.",
                               "Stanley 2000"),
    "radical contextualism": ("The view that no sentence has truth conditions independent of the "
                              "context of its use.", "Travis 1997; Recanati 2004"),
    "correspondence theory": ("The theory that a statement is true because it corresponds to a "
                              "fact.", "Russell 1912"),
    "deflationism": ("The view that truth is not a substantive property: there is nothing more to "
                     "it than that 'S is true' and S can replace each other.", "Horwich 1998"),
    "epistemic theory of truth": ("The theory that truth is what would be accepted at the ideal "
                                  "end of inquiry.", "Peirce 1878; Putnam 1981"),
    "ideal end of inquiry": ("The point at which inquiry has all the evidence it could have and "
                             "reasons without error.", "Peirce 1878"),
    "negative facts": ("Facts that consist in something's not being so.", "Russell 1918"),
    "has sense": ("Of a sentence: to say that things are a certain way, so that it is true "
                  "or false.", "Wittgenstein 1921"),
    "picture theory": ("The theory that a sentence has sense by depicting a possible state of "
                       "affairs.", "Wittgenstein 1921"),
    "logical form": ("The form a picture must share with what it depicts in order to depict it "
                     "at all.", "Wittgenstein 1921"),
    "state of affairs": ("A way things could be, e.g. snow's being white.", ""),
    "extended mind": ("The view that some mental states are partly made up of things outside the "
                      "brain and body.", "Clark & Chalmers 1998"),
    "derived content": ("Content that something has only because of conventions or the content of "
                        "other states, as words and marks do.", "Searle 1983"),
    "non-derived content": ("Content that is not derived content.", "Adams & Aizawa 2001"),
    "organizational invariance": ("The principle that systems with the same fine-grained "
                                  "functional organization have the same conscious experiences.",
                                  "Chalmers 1996"),
    "fine-grained functional organization": ("The pattern of causal roles among a system's "
                                             "smallest working parts, e.g. the neurons of a "
                                             "brain.", "Chalmers 1996"),
    "digital computer": ("A computer that stores everything as the numbers 0 and 1 and changes "
                         "them by running a program.", ""),
    "integrated information": ("Causal power that a system as a whole has over its own states "
                               "beyond what its parts have separately.", "Tononi 2004"),
    "integrated information theory": ("The theory that a system is conscious exactly when, and as "
                                      "much as, it has integrated information.",
                                      "Tononi 2004; Tononi & Koch 2015"),
    "opaque box": ("In Newcomb's problem, a closed box that a highly reliable predictor has filled "
                   "with a million dollars if and only if it predicted that one would take only "
                   "that box; an open box always holds a thousand dollars, and one may take the "
                   "closed box alone or both boxes.", "Nozick 1969"),
    "causal dominance": ("The principle that an option that does better than another in every "
                         "state the choice cannot causally affect is the rational choice.",
                         "Nozick 1969; Joyce 1999"),
    "expected value": ("The sum, over the possible outcomes of an option, of each outcome's value "
                       "times its probability.", ""),
    "evidential theory": ("The theory that the rational choice has the most expected value, with "
                          "the probabilities of states taken given each option.", "Jeffrey 1965"),
    "units of selection": ("The things on whose differences in survival and reproduction natural "
                           "selection acts.", "Lewontin 1970"),
    "preparation independence": ("The view that physical systems set up separately, with no causal "
                                 "connection between them, have independent physical states.",
                                 "Pusey, Barrett & Rudolph 2012"),
    "meiotic drive": ("The process by which a gene gets into more than half of the sex cells of "
                      "a carrier that has one copy of it.", "Burt & Trivers 2006"),
    "non-epistemic values": ("Values other than truth and the features that make a belief likely "
                             "to be true, e.g. moral, social and economic values.",
                             "Rudner 1953; Douglas 2009"),
    "pure research": ("Research done to know, not for any practical use.", ""),
    "radical emergence": ("The coming into existence of consciousness from things that wholly lack "
                          "it.", "G. Strawson 2006"),
    "panpsychism": ("The view that fundamental physical things have conscious experience.",
                    "G. Strawson 2006; Goff 2017"),
    "universe of sets": ("All the sets, built in stages: each stage adds every set of things "
                         "from earlier stages.", "Zermelo 1930"),
    # batch 5
    "contradiction": ("A statement of the form 'S and not S'.", ""),
    "excluded middle": ("The principle that, for every statement S, 'S or not S' is true.",
                        "Aristotle, Metaphysics IV"),
    "explosion": ("The principle that every statement follows from a contradiction.", ""),
    "constructive proof": ("A proof that never uses excluded middle: a proof that something exists "
                           "must show how to find or build it.", "Brouwer 1908; Heyting 1930"),
    "intuitions about cases": ("Judgments about real or imagined cases that seem true on reflection.",
                               "Bealer 1998; Williamson 2007"),
    "teletransporter": ("A machine that scans a person's body cell by cell, destroys it, and builds "
                        "an exact copy from new cells in another place.", "Parfit 1984"),
    "teletransportation": ("Travel by teletransporter.", "Parfit 1984"),
    "replica": ("The exact copy of a person that a teletransporter builds.", "Parfit 1984"),
    "emulation": ("A program that does exactly what another system does, in the same order and "
                  "from the same causes.", ""),
    "uploading": ("Making a computer emulation of a person's brain, so that the person's mind runs "
                  "on a computer.", "Chalmers 2010"),
    "ideally conceivable": ("Such that no reflection, however good, could find a contradiction in "
                            "it a priori.", "Chalmers 2002"),
    "explanatory gap": ("The lack of any way to derive truths about consciousness a priori from "
                        "physical truths.", "Levine 1983"),
    "phenomenal concept": ("A concept of a conscious experience that one has by having that kind of "
                           "experience.", "Loar 1990"),
    "maximally great being": ("A being that is omnipotent, omniscient and wholly good in every "
                              "possible world.", "Plantinga 1974"),
    "impression": ("A perception or feeling itself, as against an idea, which is only a copy of one "
                   "in memory or thought.", "Hume 1739"),
    "supervenience": ("The relation that holds when one set of facts supervenes on another.",
                      "Kim 1993"),
    "realization": ("The relation between a functional role and a lower-level property that fills "
                    "that role in a given system.", "Shoemaker 2007; Kim 1998"),
    "grounding": ("A relation in which one fact holds in virtue of other facts, which make it hold "
                  "and explain it.", "Fine 2001; Schaffer 2009; Rosen 2010"),
    "large language models": ("Computer programs that learn, from huge collections of "
                              "sentences, to predict the following word, and so produce sentences "
                              "of their own.", ""),
    "practical wisdom": ("The trait of character by which a person sees what a good human life calls "
                         "for in a particular situation, and acts on it.",
                         "Aristotle, Nicomachean Ethics VI"),
    # Glossary: views and technical words a student meets in the atlas.
    "compatibilism": ("The view that free will and moral responsibility can exist even if determinism is true.", ""),
    "incompatibilism": ("The view that free will cannot exist if determinism is true.", ""),
    "semicompatibilism": ("The view that moral responsibility can exist with determinism, even if leeway freedom cannot.", ""),
    "libertarianism": ("About free will, the view that we are free and determinism is false; about justice, that self-ownership is complete.", ""),
    "hard determinism": ("The view that determinism is true, so no one has free will.", ""),
    "hard incompatibilism": ("The view that no one is morally responsible in the basic desert sense, whether or not determinism is true.", ""),
    "indeterminism": ("The view that determinism is false: the past and the laws leave more than one future open.", ""),
    "physicalism": ("The view that every fact supervenes on physical facts.", ""),
    "dualism": ("The view that mental things or mental properties are a distinct kind from physical ones.", ""),
    "interactionism": ("The view that non-physical mental states cause physical events.", ""),
    "epiphenomenalism": ("The view that mental states exist but cause no physical events, including behaviour.", ""),
    "illusionism": ("The view that phenomenal consciousness does not exist, though it seems to us to exist.", ""),
    "eliminativism": ("The view that a kind of thing that ordinary thought accepts, such as beliefs, does not exist.", ""),
    "nihilism": ("The view that nothing of the kind at issue exists, such as composite objects or meaningful lives.", ""),
    "multiple realization": ("The fact that one mental state, such as pain, can be realized by different physical states.", ""),
    "hard problem": ("The problem of explaining why any physical process comes with phenomenal consciousness at all.", ""),
    "combination problem": ("The problem of how small conscious subjects could combine to make up a larger conscious subject.", ""),
    "higher-order theory": ("The view that a state is conscious only if its subject has a thought about it.", ""),
    "computationalism": ("The view that thinking is running a program: changing symbols by rules.", ""),
    "strong AI": ("The view that a computer running the right program would really have a mind.", ""),
    "cosmopsychism": ("The view that the whole universe is conscious and our experiences derive from its experience.", ""),
    "cognitivism": ("The view that moral judgments are beliefs that can be true or false.", ""),
    "non-cognitivism": ("The view that moral judgments are not beliefs but desires or other attitudes.", ""),
    "expressivism": ("The view that moral judgments express attitudes of approving or disapproving and do not state facts.", ""),
    "error theory": ("The view that moral judgments are beliefs, but all of them are false, since no moral facts exist.", ""),
    "quasi-realism": ("The view that moral judgments express attitudes, yet we may still call them true and speak of moral facts.", ""),
    "constructivism": ("The view that moral truths are made from the point of view of practical reason, not given by facts independent of minds.", "Korsgaard 1996"),
    "constitutivism": ("The view that moral principles follow from what it is to act at all.", ""),
    "moral realism": ("The view that robust moral facts exist and hold independently of human attitudes.", ""),
    "naturalism": ("The view that everything is part of the natural world that science describes.", ""),
    "non-naturalism": ("The view that some facts, such as moral facts, are non-natural facts.", ""),
    "subjectivism": ("The view that whether a thing is good or meaningful depends on the attitudes of a subject.", ""),
    "instrumentalism": ("The view that every practical reason depends on some desire of the agent.", ""),
    "particularism": ("The view that no set of moral principles can say, for every case, what is right.", ""),
    "atomism": ("The view that a feature that is a reason in one case is a reason in every case.", ""),
    "holism": ("The view that a whole, not each part taken alone, is what counts, e.g. for value or evidence.", ""),
    "consequentialism": ("The view that whether an act is right depends only on how good its consequences are.", ""),
    "contractualism": ("The view that an act is wrong if it violates principles that no one could reject with good reason.", ""),
    "retributivism": ("The view that punishment is justified by retribution.", ""),
    "abolitionism": ("The view that capital punishment is never permissible.", ""),
    "deterrence": ("Preventing crime by making people fear punishment.", ""),
    "consequentialist grounds": ("Reasons that justify punishment by its good consequences, such as less crime. Here grounds are justifying reasons, not what makes a truth true.", ""),
    "theism": ("The view that God exists.", ""),
    "atheism": ("The view that God does not exist.", ""),
    "theodicy": ("An explanation of why God allows the evil that exists.", ""),
    "skeptical theism": ("The view that we cannot expect to see the reasons God may have for allowing evil.", "Wykstra 1984; Bergmann 2001"),
    "open theism": ("The view that God exists but does not know what free creatures will freely do.", ""),
    "free will defense": ("A defense: it is possible that God has a good reason for evil, because not every world is feasible.", "Plantinga 1974"),
    "ontological argument": ("An argument that God exists from the concept of God alone, without empirical evidence.", ""),
    "cosmological argument": ("An argument that contingent things need a necessary being as their cause or explanation.", ""),
    "design argument": ("An argument that the order of nature is best explained by the design of God.", ""),
    "moral argument": ("An argument that moral facts or moral knowledge are best explained by God.", ""),
    "skepticism": ("The view that we lack knowledge of some kind, such as knowledge of the external world.", ""),
    "foundationalism": ("The view that some beliefs are justified without support from other beliefs, and they justify the rest.", ""),
    "coherentism": ("The view that a belief is justified by how well it fits with one's other beliefs.", ""),
    "infinitism": ("The view that justification comes from an infinite chain of reasons, each supported by a further one.", ""),
    "dogmatism": ("The view that an experience as of p gives justification to believe p without other evidence.", ""),
    "evidentialism": ("The view that a belief is justified only if one's evidence supports it.", ""),
    "permissivism": ("The view that the same evidence can make more than one belief rational.", ""),
    "invariantism": ("The view that the content of 'knows' is the same in every context.", ""),
    "closed under known entailment": ("Of knowledge: if one knows p and knows that p entails q, then one also knows q.", ""),
    "epistemology": ("The part of philosophy about knowledge and justified belief.", ""),
    "a posteriori": ("Knowable only with empirical evidence.", ""),
    "metaphysical": ("About the basic nature of what exists, not about how we know it.", ""),
    "pragmatic": ("Depending on the practical benefits of a belief or act, not on evidence for its truth.", ""),
    "realism": ("The view that things of the kind at issue exist and are mind-independent.", ""),
    "anti-realism": ("The view that statements of the kind at issue are not true of a mind-independent reality.", ""),
    "nominalism": ("The view that no abstract objects, such as universals or numbers, exist.", ""),
    "platonism": ("The view that abstract objects, such as numbers, exist.", ""),
    "structuralism": ("The view that mathematics is about structures, not about particular objects such as numbers.", ""),
    "logicism": ("The view that arithmetic is logic plus definitions.", ""),
    "intuitionism": ("The view that numbers are made by the mind and a mathematical statement is true only if proved.", ""),
    "fictionalism": ("The view that statements of some kind, such as mathematical ones, are false, though we may still use them.", ""),
    "formalism": ("The view that mathematics is a game played with symbols by rules.", ""),
    "dialetheism": ("The view that some contradictions are true.", ""),
    "supervaluationism": ("The view that a vague statement is true if it is true on every way of making its terms sharp.", ""),
    "epistemicism": ("The view that vague terms have sharp cutoffs that we cannot know.", ""),
    "bivalence": ("The principle that every statement is either true or false.", ""),
    "endurantism": ("The view that objects persist through time by being wholly present at each time.", ""),
    "substantivalism": ("The view that spacetime is a thing that exists by itself, not just relations between objects.", ""),
    "relationism": ("The view that space and time are only relations between objects, not things that exist by themselves.", ""),
    "universalism": ("The view that any group of things composes an object.", ""),
    "monism": ("The view that there is only one thing or kind where others see two or more.", ""),
    "pluralism": ("The view that there is more than one thing or kind where others see only one.", ""),
    "primitivism": ("The view that a concept, such as truth or content, is basic and cannot be defined from other concepts.", ""),
    "necessitarianism": ("The view that every fact is necessary, so no fact is contingent.", ""),
    "regularity theory": ("The view that laws or causes are only patterns in what happens, with no necessary connection.", ""),
    "A-theory": ("The view that the difference between past, present and future is real and objective.", ""),
    "B-theory": ("The view that times are only earlier or later than one another, with no objective present.", ""),
    "idealism": ("The view that reality is mental: objects are collections of ideas or depend on minds.", ""),
    "ersatzism": ("The view that possible worlds are abstract objects, such as sets of propositions, not concrete worlds.", ""),
    "many worlds": ("The view that the wave function never collapses and every possible outcome happens, each in a separate world.", ""),
    "S5": ("The modal logic in which what is possibly necessary is necessary.", ""),
    "empiricism": ("The view that all knowledge of the world comes from experience.", ""),
    "rationalism": ("The view that some knowledge of the world comes from reason alone, not from experience.", ""),
    "nativism": ("The view that some concepts or knowledge are innate.", ""),
    "classical logic": ("The logic in most common use, in which excluded middle and explosion both hold.", ""),
    "paraconsistent logic": ("A logic in which a contradiction does not entail every statement.", ""),
    "conditionalization": ("The rule that new credence in p equals the earlier credence in p given the new evidence.", ""),
    "halfer": ("One who holds that Sleeping Beauty's credence in heads on waking ought to be one half.", ""),
    "thirder": ("One who holds that Sleeping Beauty's credence in heads on waking ought to be one third.", ""),
    "amoralist": ("One who makes moral judgments but has no motivation to act on them.", ""),
    "direct realism": ("The view that in perception we perceive objects themselves, not ideas or sense data.", ""),
    "indirect realism": ("The view that we perceive objects only by perceiving ideas or sense data that they cause.", ""),
    "disjunctivism": ("The view that veridical perception and hallucination are different kinds of state.", ""),
    "adverbialism about perception": ("The view that an experience of red is experiencing in a certain way, not a relation to a red object.", ""),
    "adverbialism about temporary intrinsics": ("The view that an object has a shape at a time in a certain way, not by a relation to a time.", "Johnston 1987; Lowe 1988; Haslanger 1989"),
    "egalitarianism": ("The view that justice needs people to be more equal, e.g. in resources or well-being.", ""),
    "communitarianism": ("The view that justice depends on a community's shared view of the good.", ""),
    "liberalism": ("The view that the state ought to allow each person to live by their own view of the good.", ""),
    "anarchism": ("The view that no state has legitimate authority.", ""),
    "exploitation": ("Gaining from the labour of others in a way that is not fair, e.g. by paying less than its value.", ""),
    "veganism": ("The view that eating animals, or any use of them, is wrong.", ""),
    "vegetarianism": ("The view that eating meat is wrong.", ""),
    "omnivorism": ("The view that eating meat is permissible.", ""),
    "non-anthropocentrism": ("The view that some non-human things have intrinsic value.", ""),
    "racialism": ("The view that races exist and have racial essences.", ""),
    "constructionism": ("The view that a kind, such as race or gender, is made by social practice, not by nature.", ""),
    # war and pacifism (2026-12-01)
    "mass killing": ("The killing of very many civilians because of who they are, by a government or another group.", ""),
    "pacifism": ("The view that war is never permissible. One form adds that killing is never permissible, even in self-defence.", "Tolstoy 1894; Holmes 1989"),
    "self-defence": ("Harming an attacker when that is needed to save oneself or another person from the attacker.", ""),
    "just war theory": ("The view that war is sometimes permissible, but only for a just cause, as a last resort, with harm that the good it does outweighs, and without deliberately killing civilians.", "Walzer 1977"),
    "domestic analogy": ("The argument that a nation may go to war to save its people from an attacker, as a person may kill an attacker to save their own life.", "Walzer 1977"),
    "well-off": ("Having more money than one needs to live well.", ""),
    "effective altruism": ("The view that one ought to use some of one's money or time to do the most good one can.", "Singer 2015; MacAskill 2015"),
    "law-abiding": ("Obeying the law: having committed no crime.", ""),
    "background check": ("A check of a person's past, e.g. for crimes, made before the person may own something such as a gun.", ""),
    "best-qualified": ("Having more of the skills and achievements that a place calls for than any other applicant.", ""),
    "equal treatment": ("Judging every applicant by the same rules, giving no weight to race or to any other group a person belongs to.", ""),
    "equal opportunity": ("Fair chances for everyone to gain places, e.g. at a university or in work.", "Rawls 1971"),
    "race-conscious": ("Giving some weight to a person's race, e.g. in university admissions or hiring.", ""),
    "colour-blind": ("Of a rule: giving no weight to anyone's race.", ""),
    "last resort": ("Of a war: started only when no peaceful means of ending the conflict remains.", ""),
    # Idea names for cases usually named after people; the names live in the source.
    "hidden-controller cases": ("Cases where another agent would force an act if needed but never has to, so the agent acts alone.",
                                "Frankfurt cases: Frankfurt 1969"),
    "soft-fact view": ("The view that a fact about the past that depends on a later act is not fixed like the past.",
                       "Ockhamism: Plantinga 1986, On Ockham's Way Out"),
    "losing-candidate objection": ("The argument that a statement about what someone could have done is about that very person.",
                                   "the Humphrey objection: Kripke 1980"),
    "ancient-king case": ("A case where the mind of a person from the past is now in someone with no memories of that person.",
                          "the Nestor case: Locke 1694"),
    "endless-life case": ("A case where a life without end would use up the desires that give reason to live.",
                          "the Makropulos case: Williams 1973"),
    # Argument names shown in plain claims (round 14: a student met them with no definition).
    "Consequence Argument": ("The argument that if determinism is true, no one can do otherwise, because no one can change the past or the laws of nature.",
                             "van Inwagen 1983, An Essay on Free Will"),
    "Mind Argument": ("The argument that if the past and the laws of nature do not fix an act, the act is a matter of luck, so the agent does not control it.",
                      "van Inwagen 2000, Free Will Remains a Mystery"),
    # free speech (2026-12-01)
    "harm principle": ("The principle that the government may limit the liberty of adults only to prevent harm "
                       "to others: not to protect them from themselves, and not to stop what only offends.",
                       "Mill 1859"),
    "hate speech": ("Speech that demeans people, or stirs up hatred against them, because of their race, "
                    "faith, sex, sexuality or a like trait. Here it does not include threats or calls to "
                    "violence, which every side allows the law to ban.", "Waldron 2012"),
    "marketplace of ideas": ("The idea that in open debate true views win out over false ones, as better "
                             "goods win out in a free market.", "Holmes 1919"),
    "social media platforms": ("Websites where many people post words, pictures and video for others to "
                               "read and see, run by private companies.", ""),
    # assisted dying (2026-12-01)
    "assisted dying": ("A doctor's help to die, given to a patient who asks for it: a drug the doctor "
                       "prescribes for the patient to take, or gives to the patient.", ""),
    "terminally ill": ("Having a disease that cannot be cured and is expected to cause death in a "
                       "few months.", ""),
    "of sound mind": ("Able to understand a choice, judge the reasons for it and make it for oneself.", ""),
    "palliative care": ("Care that relieves the pain and other suffering of people who are terminally ill, "
                        "without aiming to cure them or to end their lives.", ""),
    "sanctity of life": ("The worth of every human life, which no one may intentionally end, however "
                         "good or bad that life is.", "Keown 2002"),
    "counterspeech": ("Answering false or demeaning speech with more speech, instead of banning it.",
                      "Brandeis 1927; Strossen 2018"),
    "offence principle": ("The principle that the law may limit liberty to prevent great offence to "
                          "others, as well as harm to them.", "Feinberg 1985"),
    # drug laws (2026-12-01)
    "addiction": ("A state in which a person goes on taking a drug even when it harms them, with a "
                  "craving for it and little control over its use.", ""),
    "paternalism": ("Limiting a person's liberty for that person's own good.", "Dworkin 1972"),
    "decriminalization": ("Ending punishment by law for taking a drug, or for having it for one's own "
                          "use; selling it may still be against the law.", ""),
    # immigration (2026-12-01)
    "right to exclude": ("A right of a country to refuse to let in foreigners as it chooses, other "
                         "than refugees fleeing persecution.", "Wellman 2008"),
    "human right": ("A right that every person has simply as a human being, in any country.", ""),
    # right as a noun, an entitlement (2026-12-03); the word «right» stays «morally correct»
    "a right": ("Something owed to a person: others have a duty to let them do or have it, or to "
                "give it to them.", "cf. Hohfeld 1919"),
    "rights": ("The things owed to a person: others have a duty to let them do or have these "
               "things, or to give these things to them.", "cf. Hohfeld 1919"),
    "moral right": ("A right that morality gives a person, whether or not the law gives it.", ""),
    # «the leaves» (Travis's example): a plant's leaves, not the verb «leave» (2026-12-03)
    "the leaves": ("The green parts of a plant.", ""),
    "immigration": ("Moving from one country to live in another.", ""),
    "open borders": ("The view that a country may not refuse to let in peaceful foreigners.", "Carens 1987"),
    "persecution": ("Harm done to people by others, or by a government, because of their race, faith, "
                    "views or a like trait.", ""),
    # economics: minimum wage, wealth tax, basic income, trade (2026-12-02)
    "minimum wage": ("The least pay for an hour of work that the law lets an employer pay a worker.", ""),
    "living wage": ("A wage on which a person who works forty hours a week can meet their own basic "
                    "costs of living. Many definitions also count the costs of the worker's family.",
                    "Anker & Anker 2017"),
    "basic costs of living": ("The cost of food, housing, heat, clothing and the other things a person "
                              "must have to live decently.", ""),
    "basic needs": ("Food, housing, heat, clothing and the other things a person must have to live "
                    "decently.", ""),
    "wealth": ("The value of everything a person owns, less what they owe.", ""),
    "wealth tax": ("A tax charged every year on the part of a person's wealth above a high threshold, "
                   "e.g. fifty million dollars.", "Saez & Zucman 2019"),
    "very rich": ("Having wealth far above that of most people, e.g. more than fifty million dollars.", ""),
    "universal basic income": ("A regular payment of money from the government to every adult, with no "
                               "test of how much they already have and no duty to work or to look for "
                               "work.", "Van Parijs & Vanderborght 2017"),
    "protection from foreign competition": ("Shielding a country's own industries from goods made abroad, "
                                            "by tariffs or limits on imports, for reasons other than "
                                            "national defence.", ""),
    "tariff": ("A tax on goods brought into a country from abroad.", ""),
    "free trade": ("Trade between countries with no tariffs and no limits on imports.", ""),
    # universal healthcare, climate policy, surveillance, policing and prisons (2026-12-02)
    "healthcare": ("Medicine as people get it: help from doctors and others to prevent, cure or relieve "
                   "disease.", ""),
    "decent minimum of healthcare": ("A set of healthcare that holds the care that matters most for "
                                     "life and health, such as care for serious disease and injury, but not "
                                     "every treatment that could help, e.g. not every expensive new "
                                     "drug.", "Buchanan 1984; Dworkin 2000"),
    "fair equality of opportunity": ("The principle that people with like talents, who try as hard, ought "
                                     "to have like chances in life, whether they are born rich or poor. "
                                     "Disease can take such chances away.", "Rawls 1971; Daniels 1985"),
    "greenhouse gas": ("A gas, such as carbon dioxide, that traps heat in the air and so warms the earth.", ""),
    "carbon dioxide": ("The gas that burning coal, oil or gas puts into the air.", ""),
    "emissions": ("Greenhouse gas that human activity puts into the air, e.g. by burning coal, oil or "
                  "gas.", ""),
    "climate change": ("The warming of the earth, with the changes in weather it brings, caused by emissions.",
                       ""),
    "ability to pay": ("The principle that those most able to pay ought to pay most of the cost of a "
                       "problem that many people share.", "Shue 1999; Caney 2010"),
    "polluter pays": ("The principle that those who put things that do harm into the air, water or land, "
                      "such as emissions, ought to pay for that harm.", "Shue 1999"),
    "right to privacy": ("A right not to have one's private life, such as one's calls, messages and "
                         "movements, watched or recorded by others without good reason.",
                         "Warren & Brandeis 1890"),
    "terrorist attack": ("An attack on civilians whose aim is to spread fear for political ends.", ""),
    "communication records": ("Records of whom a person calls or messages, when, and which websites they "
                              "use, but not what they say in their calls and messages.", ""),
    "rehabilitate": ("To help an offender change, so that they can live without crime.", ""),
    "social services": ("Help that the government pays for, given to people in need, such as mental health "
                        "care, housing and youth work.", ""),
    "mental health care": ("Healthcare for diseases of the mind.", ""),
    "youth work": ("Help given to young people, outside their families, by trained workers.", ""),
    "violent crime": ("Crime that uses violence against a person, such as murder.", ""),
    # inheritance tax, billionaires and desert, rent control, automation and jobs (2026-12-03)
    "inheritance": ("Money or property that a person gets from someone who has died.", ""),
    "large inheritance": ("An inheritance worth more than a high threshold, e.g. one million dollars, to the "
                          "person who gets it.", ""),
    "billionaire": ("A person whose wealth is a billion dollars or more.", ""),
    "monopoly power": ("The power of a firm with no real rivals to charge more than it could if it had "
                       "rivals.", ""),
    "landlord": ("A person or firm that owns housing and lets others live in it for rent.", ""),
    "tenant": ("A person who pays rent to live in housing that someone else owns.", ""),
    "rent control": ("A law that limits how much a landlord may charge for housing, or how much a landlord "
                     "may raise the rent of a tenant each year.", ""),
    "artificial intelligence": ("Machines, such as computers that run programs, that do work which only "
                                "human thought could do before.", ""),
    # price gouging, experts or voters, compulsory voting, nationalism and globalism (2026-12-03)
    "price gouging": ("Raising the prices of necessities far above their ordinary prices in an emergency.",
                      "Zwolinski 2008; Snyder 2009"),
    "necessities": ("Goods that people need to live safely, such as water, food, fuel, medicine and "
                    "building materials.", ""),
    "shortage": ("A state in which there is less of a good on offer than people seek to buy at its price.", ""),
    "epistocracy": ("A system of government in which those who know more about politics have more "
                    "political power than those who know less.", "Estlund 2008; Brennan 2016"),
    "competence principle": ("The principle that people have a right not to have political power used "
                             "over them by those who choose incompetently or dishonestly.", "Brennan 2011"),
    "compulsory voting": ("A law under which citizens who do not vote in national elections pay a small "
                          "fine. They may still vote for no one.", ""),
    "democracy": ("A system of government in which citizens choose those who govern them, by votes in "
                  "which each citizen counts equally.", ""),
    "supranational body": ("A body that makes laws by which the countries that belong to it are bound, "
                           "even against the will of some of them; a world government would be one.", ""),
    "world government": ("A single government with power over every country.", ""),
    "national sovereignty": ("A country's final say over its own laws.", ""),
    "national identity": ("A sense, shared by many people, of being one nation, with a shared history "
                          "and culture.", "Miller 1995"),
    "moral cosmopolitanism": ("The view that every person has equal moral worth, whatever country they "
                              "belong to.", "Pogge 1992; Nussbaum 1994"),
    "moral worth": ("The value a person has in themselves, on which what others owe them rests.", ""),
    "pandemic": ("A disease that spreads across many countries at once.", ""),
    # civil disobedience, political violence, term and age limits, reparations (2026-12-03)
    "civil disobedience": ("Breaking a law in public, without violence, in protest against an "
                           "injustice, while accepting the punishment the law sets.", "Rawls 1971"),
    "respect for the law": ("Being willing to obey the law because it is the law.", ""),
    "racial segregation": ("A system of laws that keeps people of different races from living, learning "
                           "or working together, and gives some races fewer rights than others.", ""),
    "public opinion": ("What most people in a country believe or feel about a question.", ""),
    "term of office": ("The fixed time, such as five years, for which a person holds an office after "
                       "an election.", ""),
    "term limit": ("A law that limits how many terms of office one person may serve in the same "
                   "office.", ""),
    "slavery": ("A system in which some people own other people, may buy and sell them, and force "
                "them to work without pay.", ""),
    "colonial rule": ("Rule by one country over another land and its people, which it has taken or "
                      "holds by force, without their agreement.", ""),
    "reparations": ("Money, land or other goods that a government gives to those wronged by a grave "
                    "injustice, or to their descendants or countries, to repair the injustice.",
                    "Boxill 1972; Thompson 2002"),
    # school choice, theology in public life, social media and children, marriage and family policy,
    # cancel culture (2026-12-03)
    "school voucher": ("A sum of public money that parents may spend on their child's schooling at any "
                       "school they choose, public or private.", "Friedman 1955"),
    "public school": ("A school that taxes pay for and that charges no fees. (In England an old private school "
                      "is sometimes called a public school; here the words never mean that.)", ""),
    "private school": ("A school that the fees parents pay, not taxes, mainly pay for.", ""),
    "selective school": ("A school, public or private, that takes only pupils who pass a test "
                         "of ability.", ""),
    "faith school": ("A school run by a church or another body of a faith, which teaches that faith's "
                     "beliefs as true and may give children of that faith the first places.", ""),
    "established church": ("A church that the law recognizes as the nation's own and gives a public role, "
                           "e.g. in national ceremonies, as the law of England does for the Church of "
                           "England.", ""),
    "theological reason": ("A reason that rests on a belief about God, or on the teaching of a faith or of "
                           "its sacred texts.", ""),
    "reasonable citizen": ("A citizen who is ready to live with others on terms that all can accept as "
                           "fair, and who grants that others may in good faith hold beliefs about God and "
                           "the good life different from their own.", "Rawls 1993"),
    "public reason": ("A reason that every reasonable citizen can accept, whatever their beliefs about God "
                      "or the good life; also the view that laws that bind everyone ought to rest on such "
                      "reasons.", "Rawls 1993"),
    "state neutrality": ("The view that the government ought to favour no view of the good life, including "
                         "any belief about God, over others.", "Rawls 1993; criticized by Raz 1986"),
    "social media": ("Websites and phone programs where many people post words, pictures and video for "
                     "others to read, see and answer.", ""),
    "universal child benefit": ("A regular sum of money that the government pays to parents for each "
                                "child, whatever their income.", ""),
    "freedom of association": ("The freedom to choose whom one works with, joins, buys from or spends time "
                               "with.", ""),
}


def atoms(*names):
    """The atoms a cluster uses, with their dictionary texts, in order."""
    return {n: ATOMS[n] for n in names}


def terms_in(text):
    return [t for t in TERMS if t.lower() in text.lower()]


def formal(term):
    """Where the term is defined in Lean, if anywhere."""
    entry = TERMS[term]
    return entry[2] if len(entry) > 2 else ""


def primitives_and_names():
    """Markdown sections for the undefined base words and the proper names."""
    import vocabulary
    lines = ["", "## Primitives", "",
             "Undefined base words. The gloss fixes one sense. Words marked (loaded) "
             "are contested within the atlas.", ""]
    for word in sorted(vocabulary.PRIMITIVES):
        mark = " (loaded)" if word in vocabulary.LOADED else ""
        lines.append(f"- **{word}**{mark}: {vocabulary.PRIMITIVES[word]}")
    lines += ["", "## Names", ""]
    lines += [f"- **{n}**: {r}" for n, r in sorted(vocabulary.NAMES.items())]
    return lines


def markdown(usage, axioms):
    """usage: atom name → cluster names; axioms: list of (cluster name, Axiom)."""
    lines = ["# Dictionary", "", "Generated by `uv run dictionary.py`. Do not edit by hand.",
             "", "## Terms", ""]
    for term in sorted(TERMS, key=str.lower):
        definition, source = TERMS[term][:2]
        cite = f" ({source})" if source else ""
        lean = f" Formal: `{formal(term)}`." if formal(term) else ""
        lines.append(f"- **{term}**: {definition}{cite}{lean}")
    lines += primitives_and_names()
    lines += ["", "## Atoms", "", "| Atom | Claim | Terms | Clusters |", "|---|---|---|---|"]
    for name, claim in ATOMS.items():
        terms = ", ".join(terms_in(claim))
        lines.append(f"| `{name}` | {claim} | {terms} | {', '.join(usage.get(name, []))} |")
    lines += ["", "## Atom notes", "", f"- Possible cases ({', '.join(POSSIBLE)}): {POSSIBLE_NOTE}",
              f"- Every atom with 'we', 'our' or 'us': {WE_NOTE}", f"- `Gk`, `Gu`: {TRAVELLER_NOTE}"]
    lines += [f"- `{a}`: stronger than the usual source: {n}" for a, n in STRONGER.items()]
    lines += [f"- `{a}`: {n}" for a, n in NOTES.items()]
    lines += ["", "## Axioms", "", "| Axiom | Cluster | Claim | Formula | Terms | Sources |",
              "|---|---|---|---|---|---|"]
    for cluster, a in axioms:
        terms = ", ".join(terms_in(a.claim))
        lines.append(f"| `{a.id}` | {cluster} | {a.claim} | `{a.formula}` | {terms} | {a.sources} |")
    return "\n".join(lines)


if __name__ == "__main__":
    import joint
    usage, axioms, seen = {}, [], set()
    for c in joint.CLUSTERS:
        for name in c.ATOMS:
            usage.setdefault(name, []).append(c.__name__)
        for a in c.AXIOMS:
            if a.id not in seen:
                seen.add(a.id)
                axioms.append((c.__name__, a))
    print(markdown(usage, axioms))
