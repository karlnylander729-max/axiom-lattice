"""Depth: how far down each atom and axiom of the atlas goes.

Atoms (dictionary.ATOMS) get exactly one status:
- defined: the atom is a statement about Lean primitives. The detail is
  "lean/File.lean: Name", and Name is a `def` in that file.
- posit: a basic posit of some theory. Defining it from other primitives
  would beg the question against its defenders or critics.
- normative: an evaluative or normative claim (good, wrong, deserve,
  justified, rational, duty).
- empirical: a claim that observation or history settles, if anything does.
- thesis: a substantive philosophical thesis that this atlas does not yet
  reduce to primitives.

Axioms (every id in joint.CLUSTERS, plus hub.NATONLY) get exactly one kind:
- proven: the axiom has a `proof` field (a machine-checked Lean pointer)
  and Lean proves the inference.
- consistent: the axiom has a `proof` field, but Lean shows only that the
  premise is consistent with others, not that it is true.
- definitional: true by the meanings of its terms or by logic, but not yet
  proven in Lean. These are candidates for future Lean proofs.
- independent: a premise with a `proof` field whose Lean file builds one
  model where it holds and one where it fails (theorems ID_can and
  ID_cannot): the definitions of its atoms neither prove nor refute it.
- premise: a substantive claim that someone in the literature denies.

Run: uv run depth.py
"""
import re
from collections import Counter
from pathlib import Path

import hub
import joint
from dictionary import ATOMS

HERE = Path(__file__).parent


def _d(file, name):
    return ("defined", f"lean/{file}.lean: {name}")


ATOM_STATUS = {
    # free will
    "L": _d("NoChoice", "World.Leeway"),
    "S": ("thesis", "Neutral placeholder; its connection to ultimacy or reasons-responsiveness is the disputed bridge."),
    "R": ("normative", "Moral responsibility is a normative status."),
    "D": _d("NoChoice", "World.Det"),
    "Dp": ("thesis", "Type identity theorists deny it; Lean has only the bare distinctness m ≠ p."),
    "Kp": _d("NoChoice", "World.KeepPast"),
    "Kl": _d("NoChoice", "World.KeepLaws"),
    "Ul": _d("NoChoice", "World.Ultimate"),
    "Rr": _d("NoChoice", "Agent.ReasonsResponsive"),
    "Cg": ("thesis", "A thesis about what control is; Kane's plural voluntary control denies it."),
    "G": ("posit", "Agent causation is a sui generis power that its defenders posit and critics deny."),
    # mind
    "Q": ("posit", "Consciousness is the primitive `conscious` of Mental; illusionists deny it."),
    "N": _d("Mind", "Mental.NonPhysical"),
    "C": ("thesis", "Mental causation; epiphenomenalists deny it."),
    "K": ("empirical", "Causal closure rests mainly on the record of physics."),
    "O": ("thesis", "Two distinct sufficient causes of behaviour, systematically; Lean's Overdetermined (and OverAudit.O) covers only one effect, so the atom is not defined by it."),
    "Od": ("thesis", "Genuine (counterfactually independent) overdetermination of behaviour, systematically; OverAudit.Od covers only one effect."),
    "Pr": ("thesis", "The production reading of causation; difference-making theorists deny it."),
    "Z": ("thesis", "The denial of metaphysical naturalism."),
    # metaethics, theology, epistemology
    "B": ("thesis", "Cognitivism about moral judgment."),
    "M": ("thesis", "Motivational internalism."),
    "T": ("thesis", "Moral realism: a metaethical thesis about what exists."),
    "E": ("thesis", "An epistemic statement; moral skeptics deny it."),
    "Y": ("posit", "The existence of God is the basic posit of theism."),
    "V": ("empirical", "That evil happens is a matter of observation."),
    "Kw": _d("AuditEpistemology", "AEKnow.Kw"),
    "X": ("thesis", "An epistemic statement; skeptics deny it."),
    "W": ("normative", "Epistemic reasons are normative facts about belief."),
    # time and fatalism
    "Bi": _d("Logic", "Truth.Bi"),
    "Fx": _d("NoChoice", "Model.N"),
    "Et": _d("Metaphysics", "Time.Et"),
    "Fk": ("thesis", "Infallible foreknowledge; open theists deny it."),
    "Ht": _d("NoChoice", "World.AboutPast"),
    "Hb": _d("NoChoice", "World.AboutPast"),
    "Ot": ("thesis", "Whether God's knowledge is in time; the timeless view (Boethius) denies it."),
    # personal identity, mathematics, science
    "Ps": _d("Experience", "Survival.Ps"),
    "Fi": ("thesis", "A modal statement about fission cases."),
    "Ib": _d("Metaphysics", "Fission.Ib"),
    "On": _d("Metaphysics", "Fission.On"),
    "Bv": ("thesis", "The physical (brain) criterion of personal identity; psychological and animalist views deny it."),
    "Mt": ("normative", "What matters in survival is an evaluative question."),
    "Ab": _d("Metaphysics", "Mereology.Ab"),
    "So": ("posit", "Immaterial souls are the basic posit of substance dualism."),
    "Ao": ("posit", "Abstract objects are the basic posit of platonism."),
    "Tm": _d("Logic", "Math.Tm"),
    "Km": _d("Logic", "Math.Km"),
    "Ix": _d("AuditScience", "SciMain.Ix"),
    "Sr": _d("AuditScience", "SciMain.Sr"),
    "Qs": _d("AuditScience", "SciMain.Qs"),
    "Qb": ("normative", "A statement about epistemic reasons: what we have good reason to believe."),
    # punishment, ethics, death
    "Pn": ("normative", "Justified punishment is a normative statement."),
    "Rt": ("normative", "A normative ground of punishment."),
    "Cs": ("normative", "A normative ground of punishment."),
    "De": ("normative", "Basic desert is a normative relation."),
    "Pi": ("normative", "A statement about what is justified."),
    "Lt": ("normative", "A principle that limits who may be punished, and its ground."),
    "Ac": ("normative", "A first-order normative theory."),
    "Dm": ("normative", "A statement about what morality needs."),
    "Fb": ("normative", "A statement about what is permissible."),
    "Ri": ("normative", "A statement about moral constraints."),
    "Db": ("normative", "A statement about what is bad for someone."),
    "Hx": ("thesis", "A metaphysical statement about when the subject of a harm exists."),
    "Ed": ("thesis", "The termination thesis about death."),
    "Pb": ("normative", "A statement about what is bad for us."),
    # laws, moral luck, science
    "Hl": _d("Metaphysics", "Laws.Hl"),
    "Gv": ("thesis", "Governing view of laws (necessitation or primitive laws)."),
    "Cp": ("normative", "The control principle for responsibility."),
    "Bd": ("normative", "A comparative judgment of blameworthiness."),
    "Cd": ("thesis", "A descriptive statement about what the drivers controlled."),
    "Su": ("empirical", "The predictive success of science is observed."),
    "Pf": ("empirical", "A statement about the history of science."),
    # language and a priori knowledge
    "Ex": _d("AuditLanguage", "LangRef.Ex"),
    "Pa": _d("Apriori", "Frame.K"),
    "Aw": _d("Apriori", "Frame.K"),
    "Ea": _d("AuditLanguage", "LangRef.Ea"),
    "Wt": _d("Apriori", "Frame.K"),
    # justice and politics
    "Dd": ("normative", "A statement about desert."),
    "Dt": ("normative", "A statement about desert."),
    "Au": ("normative", "A statement about duty."),
    "Ah": ("normative", "Legitimate authority is a duty to obey."),
    "Lc": ("thesis", "A thesis about the nature of law: what every legal system says of itself."),
    "Cn": ("empirical", "Whether citizens consented is a historical fact."),
    # action
    "Ra": _d("AuditEthics", "EthAction.Ra"),
    "Rc": _d("AuditEthics", "EthAction.Rc"),
    # composition and vagueness
    "Oc": _d("Metaphysics", "Mereology.Oc"),
    "Rs": _d("AuditMetaphysics", "MetaAudit.Rs"),
    "Ve": ("thesis", "Vague existence; Lewis and Sider deny it."),
    "Gb": _d("Logic", "Truth.Gb"),
    "Sh": _d("Logic", "Truth.Sh"),
    "Cl": _d("Logic", "Truth.Cl"),
    "Hp": _d("Logic", "Truth.Hp"),
    # aesthetics, fine-tuning, truth, causation
    "Af": _d("AuditScience", "SciMain.Af"),
    "Bt": ("normative", "A statement that some taste is better."),
    "Fd": ("normative", "Faultlessness is an epistemic-normative status."),
    "Ft": ("empirical", "A statement from physics about the constants."),
    "Dg": _d("AuditTheology", "TheoGod.Dg"),
    "Mv": ("empirical", "A cosmological existence statement."),
    "Lm": _d("Logic", "Truth.Lm"),
    "Ts": _d("Logic", "Truth.Ts"),
    "Cf": _d("Metaphysics", "Causation.Cf"),
    "Ww": _d("Metaphysics", "Causation.Ww"),
    "Th": ("thesis", "The conserved-quantity theory of causation; difference-making theorists deny it."),
    "Pe": _d("Metaphysics", "Causation.Pe"),
    # population, persistence, machine minds
    "Pv": ("normative", "The person-affecting restriction on betterness."),
    "Wc": ("normative", "A statement about what is wrong."),
    "Rp": ("normative", "A statement about which outcome is better."),
    "Ov": ("normative", "A statement about axiological adequacy."),
    "Tp": ("thesis", "Perdurantism."),
    "Pz": _d("Metaphysics", "Time.Pz"),
    "Ch": ("thesis", "Intrinsic change."),
    "Fn": _d("Experience", "Machine.Fn"),
    "Ai": _d("AuditMind", "MindAudit.Ai"),
    "Aq": _d("Mind", "Mental.ZombiePossible"),
    # euthyphro, libet, Lucas-Penrose, veil, hedonism
    "Dc": _d("Theology", "Theism.Dc"),
    "Ar": ("thesis", "A statement about the character of morality on DCT."),
    "Lb": ("empirical", "Libet's timing data."),
    "Cw": _d("AuditMind", "MindAudit.Cw"),
    "Mc": _d("AuditMind", "MindAudit.Mc"),
    "Oa": _d("AuditMind", "MindAudit.Oa"),
    "Gs": _d("AuditMind", "MindAudit.Gs"),
    "Vi": ("normative", "A statement about what justice is."),
    "Bj": ("normative", "A statement about what the principles of justice apply to."),
    "Mx": ("normative", "A statement about rational choice."),
    "Ut": ("normative", "A statement about what justice needs."),
    "Wf": ("normative", "A statement about the best outcome."),
    "Hd": ("normative", "A theory of what makes a life go well for the one who lives it."),
    "Em": ("normative", "A statement about what we have reason to do."),
    # reference, modality, induction, McTaggart
    "Ds": _d("AuditLanguage", "LangRef.Ds"),
    "Md": _d("AuditLanguage", "LangRef.Md"),
    "Ct": _d("AuditLanguage", "LangRef.Ct"),
    "Pw": ("thesis", "A statement about modal theorizing."),
    "Ef": ("thesis", "Lewis's case against ersatz worlds."),
    "Lr": ("thesis", "Modal realism."),
    "Ij": ("normative", "Epistemic justification is normative."),
    "Nj": ("normative", "A statement about epistemic justification."),
    "Ie": ("normative", "A statement about epistemic justification."),
    "Qc": ("normative", "A statement about reasons to prefer a theory (corroboration)."),
    "Tr": ("thesis", "The reality of time; McTaggart denies it."),
    "As": ("thesis", "The A-theory of time."),
    "Xa": _d("AuditMetaphysics", "MetaAudit.Xa"),
    # theology on primitives, Molinism
    "Bc": _d("Theology", "Creation.Perfect"),
    "Fe": _d("Theology", "Creation.AllFeasible"),
    "Bw": _d("Theology", "Creation.BetterNoEvil"),
    "Mk": ("posit", "Middle knowledge is the basic posit of Molinism."),
    "Cc": _d("Theology", "MiddleKnowledge.Cc"),
    "Gd": _d("AuditTheology", "TheoGrounding.Gd"),
    "Hc": _d("NoChoice", "World.AboutPast"),
    "Tw": ("thesis", "Transworld depravity; Lean's `MiddleKnowledge.Tw` states only its upshot (every feasible world holds moral evil)."),
    "Fw": _d("Theology", "MiddleKnowledge.Fw"),
    "Ne": ("empirical", "That earthquakes and disease cause suffering is observed."),
    "Fa": ("posit", "Fallen non-human free creatures are a posit of Plantinga's defense."),
    "Gr": _d("Theology", "Creation.Gratuitous"),
    "Uv": ("empirical", "Whether we know of a good that would justify God in allowing a given evil is a fact about what we know."),
    "Nr": ("empirical", "Whether nonresistant nonbelievers exist is an empirical matter."),
    # punishment, action, justice extras
    "Pc": ("normative", "A statement about how much to punish."),
    "Sx": _d("Reasons", "Deviant.Sx"),
    "Dv": _d("Reasons", "Deviant.Dv"),
    "Ak": _d("Reasons", "Akrasia.Ak"),
    "Wn": _d("Reasons", "Akrasia.Wn"),
    "Jw": _d("Reasons", "Akrasia.Jw"),
    "Pp": ("normative", "A statement about what justice needs."),
    "Li": ("normative", "A statement about permissible transfers."),
    "In": ("thesis", "Nozick's statement about the dynamics of free exchange."),
    "Rv": _d("Logic", "Truth.Rv"),
    "Ka": ("thesis", "An epistemic statement about atheists."),
    "Kc": ("thesis", "An epistemic statement about moral knowledge."),
    "Vt": ("empirical", "Whether a conscious veto happens is a question for neuroscience."),
    "Tg": ("normative", "A statement that an attitude is rational."),
    "Wb": ("thesis", "Counterpart theory."),
    "Hu": ("thesis", "A statement about what de re modal statements are about."),
    "Ud": _d("AuditMind", "MindAudit.Ud"),
    "Pk": ("thesis", "A statement about the parties' information behind the veil."),
    "Mi": _d("AuditLanguage", "LangRef.Mi"),
    "Fp": _d("AuditLanguage", "LangRef.Fp"),
    "Sc": ("thesis", "A statement about what change needs."),
    "Sb": ("thesis", "A statement about higher-order vagueness."),
    "Ig": ("normative", "A statement about what is good for someone."),
    # analysis of knowledge
    "Fj": _d("AuditEpistemology", "AEKnow.Fj"),
    "Gl": _d("AuditEpistemology", "AEKnow.Gl"),
    "Br": _d("AuditEpistemology", "AEKnow.Br"),
    "Jk": _d("AuditEpistemology", "AEKnow.Jk"),
    "Nl": _d("AuditEpistemology", "AEKnow.Nl"),
    "An": _d("AuditEpistemology", "AEKnow.An"),
    "Ks": _d("AuditEpistemology", "AEKnow.Ks"),
    # epistemic justification
    "Ji": _d("AuditEpistemology", "AEKnow.Ji"),
    "Rl": _d("AuditEpistemology", "AEKnow.Rl"),
    "Nd": ("normative", "A verdict about whether a case has justified beliefs."),
    "Cv": ("normative", "A verdict about whether a case has justified beliefs."),
    "Yc": ("normative", "A verdict that some beings have justified beliefs."),
    "Hr": _d("AuditEpistemology", "AEKnow.Hr"),
    "Ob": _d("AuditEpistemology", "AEKnow.Ob"),
    "Fo": _d("AuditEpistemology", "AEKnow.Fo"),
    "Js": ("normative", "A statement that some beliefs are justified."),
    "Cr": ("thesis", "The coherentist source of justification."),
    "Iy": ("thesis", "The infinitist source of justification."),
    # knowledge sentences
    "Bl": _d("Reasons", "Bank.Bl"),
    "Bh": _d("Reasons", "Bank.Bh"),
    "Ns": _d("Reasons", "Bank.Ns"),
    "Cx": _d("Reasons", "Bank.Cx"),
    "Rx": _d("Reasons", "Bank.Rx"),
    "Dr": ("thesis", "A statement about disagreement data, read off speakers' behaviour and judgments."),
    "Xo": ("thesis", "A verdict on what an anti-skeptical knowledge sentence says in ordinary contexts."),
    # a priori knowledge and concepts
    "Ap": _d("Reasons", "APriori.Ap"),
    "Ad": ("thesis", "The analytic-synthetic distinction; Quine denies it."),
    "Ys": _d("AuditEpistemology", "AEApriori.Ys"),
    "Im": _d("Logic", "Revision.Im"),
    "Ni": _d("AuditEpistemology", "AEConcepts.Ni"),
    "Hy": _d("AuditEpistemology", "AEConcepts.Hy"),
    # belief and credence
    "Fc": _d("AuditEpistemology", "AELottery.Fc"),
    "Bb": _d("AuditEpistemology", "AELottery.Bb"),
    "Bk": _d("AuditEpistemology", "AELottery.Bk"),
    "Cj": ("normative", "A closure norm on rational belief."),
    "Cb": ("normative", "A consistency norm on rational belief."),
    # Sleeping Beauty
    "Sp": ("normative", "A statement about what credence is rational."),
    "Nv": ("thesis", "A statement about what evidence waking gives."),
    "Ic": ("normative", "A restricted principle of indifference."),
    "Mh": ("normative", "A statement about what credence is rational."),
    # rational disagreement
    "Un": ("normative", "The uniqueness thesis about rational attitudes."),
    "Lu": ("normative", "A statement about what can fix rational attitudes."),
    "Eq": ("normative", "The equal weight norm for peer disagreement."),
    "Mg": ("empirical", "Whether peers disagree about disagreement is observed."),
    # trolley cases and double effect
    "Sw": ("normative", "A verdict on a case: whether turning is permissible."),
    "Dx": ("normative", "The means principle, the core of the doctrine of double effect: a moral principle."),
    "Da": ("normative", "The doctrine of doing and allowing, a moral principle."),
    "Lp": ("normative", "A verdict on a case: whether turning is permissible."),
    "It": ("thesis", "A statement about what permissibility depends on; Thomson and Scanlon deny it."),
    "Sf": ("normative", "A statement about a duty in a case."),
    # virtue ethics
    "Vr": ("thesis", "The virtue-ethical criterion of right acts."),
    "Dn": ("thesis", "The deontological account of right acts."),
    "Ag": ("thesis", "A statement about what a theory of right acts must do."),
    "Ip": ("normative", "A verdict that some acts are right for non-virtuous agents."),
    "Mz": ("normative", "A statement about when violating a constraint is wrong."),
    # eating animals
    "Sa": ("normative", "A statement about moral weight."),
    "Hs": ("normative", "A statement about moral weight."),
    "Fm": ("empirical", "Where most meat comes from, and how much the animals suffer, is observed."),
    "Nc": ("empirical", "Whether people can stay healthy without meat is a question for nutrition science."),
    "Wm": ("normative", "A statement that an act is wrong."),
    "Df": ("empirical", "Whether one purchase changes supply is a question about markets."),
    "Vg": ("normative", "A statement that an act is wrong."),
    # abortion
    "Bp": ("normative", "A statement that an act is permissible."),
    "Bf": ("normative", "A statement that an act is permissible in some cases."),
    "Fl": ("normative", "A principle about the wrong of killing."),
    "Kf": ("normative", "A statement that an act is seriously wrong."),
    "By": ("normative", "A statement that an act is permissible in most cases."),
    "Pq": ("normative", "A statement about who has a right to life."),
    "Iw": ("normative", "A statement that an act is seriously wrong."),
    "Bo": ("normative", "A statement about the scope of a right."),
    "Rn": ("normative", "A statement about how a right is gained."),
    # human genetic engineering
    "Gt": ("normative", "A statement that an act is permissible."),
    "Ge": ("normative", "A statement that an act is permissible."),
    "Te": ("thesis", "A statement that a moral distinction is principled."),
    "Bn": ("normative", "A duty of parents, procreative beneficence."),
    "Gf": ("normative", "A statement about the attitude parents ought to have."),
    "Dz": ("thesis", "A statement about whether a child can question or undo choices fixed in its genes."),
    "Eg": ("thesis", "A statement that two acts do not differ morally."),
    # environmental ethics
    "Nh": ("normative", "A statement about intrinsic value."),
    "Lx": ("normative", "A verdict on a case: whether an act is wrong."),
    "Ho": ("normative", "A statement about intrinsic value."),
    "Ez": ("normative", "A statement about when an act can be right."),
    # moral principles
    "Hz": ("thesis", "The holism of reasons."),
    "Gn": ("thesis", "Generalism about moral principles; particularists deny it."),
    "Sv": ("thesis", "The supervenience of the moral on the natural."),
    "Ln": ("thesis", "A statement about our ability to learn moral concepts."),
    # ought implies can
    "Oi": ("normative", "A principle that ties oughts to abilities."),
    "Gi": _d("AuditEthics", "EthOught.Gi"),
    "Si": ("normative", "A verdict on a case: what someone ought to do."),
    "Wd": ("normative", "A statement that some acts are wrong."),
    "Dl": ("normative", "A statement that some cases have conflicting oughts."),
    "Gm": ("normative", "A closure principle on oughts."),
    # normative concepts
    "Rf": ("thesis", "A statement about the order of definition among normative concepts."),
    "Vf": ("thesis", "A statement about the order of definition among normative concepts."),
    "Of": ("thesis", "A statement about the order of definition among normative concepts."),
    "Tf": ("thesis", "A statement about the order of definition among normative concepts."),
    "Wk": ("normative", "A verdict on a case: what reasons a threat gives."),
    # meaning of life
    "Ml": ("normative", "A statement that some lives have meaning, an evaluative status."),
    "Mo": ("thesis", "Objectivism about meaning in life."),
    "Mj": ("thesis", "The theistic thesis about meaning in life."),
    "Vo": ("thesis", "A thesis that objective value depends on God."),
    "Sy": ("normative", "A verdict on a case: whether a life is meaningful."),
    "Ci": ("thesis", "A statement about cosmic significance."),
    # well-being
    "Dw": ("thesis", "The desire-satisfaction theory of well-being."),
    "Ol": ("thesis", "The objective list theory of well-being."),
    "Sg": ("normative", "A verdict on a case: whether a life goes better."),
    "Rz": ("thesis", "The resonance constraint on well-being."),
    # capital punishment
    "Cq": ("normative", "A statement that a punishment is permissible."),
    "Mu": ("normative", "A statement about desert."),
    "Er": ("empirical", "Whether systems of capital punishment execute innocent people is observed."),
    "Dk": ("empirical", "Whether capital punishment deters is a question for criminology."),
    # communitarianism and self-ownership
    "Rg": ("thesis", "The priority of the right; communitarians deny it."),
    "Cm": ("thesis", "A thesis about what makes up the self."),
    "Ca": ("normative", "A statement about who may share the benefits of talents."),
    "Ow": ("normative", "Self-ownership is a set of moral rights."),
    "Rd": ("normative", "A statement about what justice needs."),
    # capitalism and socialism
    "Sl": ("normative", "A statement about which economy we ought to prefer."),
    "Ay": ("empirical", "Whether socialism can work on a large scale is a question for economics and history."),
    "Xp": ("thesis", "The exploitation charge mixes an economic analysis with a moral verdict."),
    "Sd": ("normative", "A statement that some principles are desirable."),
    # legal positivism
    "Lw": _d("AuditSocial", "Law.Lw"),
    "Pl": _d("AuditSocial", "Law.Pl"),
    "Uj": ("normative", "A statement that some laws are unjust."),
    "Tj": ("empirical", "Whether judges disagree in this way is observed in legal practice."),
    # gender
    "Gx": _d("AuditSocial", "Gender.Gx"),
    "Gp": _d("AuditSocial", "Gender.Gp"),
    "Gq": _d("AuditSocial", "Gender.Gq"),
    "Ws": _d("Reasons", "Hierarchy.Ws"),
    # gender categories
    "Ga": ("normative", "A statement about how we ought to define terms."),
    "Kg": ("normative", "A statement about which categories we ought to keep."),
    "Hg": _d("Reasons", "Hierarchy.Hg"),
    "Xg": ("normative", "A statement about which society we ought to work toward."),
    "Ti": ("normative", "A condition on an acceptable concept."),
    # race
    "Rb": ("thesis", "Biological realism about race."),
    "Ro": ("thesis", "Social constructionism about race."),
    "Re": ("empirical", "Whether such inherited features exist is a question for genetics."),
    "Gc": ("empirical", "What clustering methods find is a question for population genetics."),
    # race categories
    "Ep": _d("AuditSocial", "Race.Ep"),
    "Mr": ("normative", "A statement about which categories we ought to keep."),
    "Kr": ("normative", "A statement about which categories we ought to use."),
    "Rq": _d("AuditSocial", "Race.Rq"),
    "Tk": ("thesis", "A thesis about what fighting injustice needs."),
    # ideal and non-ideal theory
    "Iq": _d("AuditSocial", "Ideal.Iq"),
    "Jc": _d("AuditSocial", "Ideal.Jc"),
    "Fq": ("normative", "A condition on principles of justice."),
    # properties and universals
    "Px": ("thesis", "Realism about properties; ostrich nominalists deny it."),
    "Ua": ("posit", "Universals are a basic posit of realists; nominalists deny them."),
    "To": ("posit", "Tropes are a basic posit of trope theory."),
    "Cy": ("thesis", "Class nominalism."),
    "Ir": ("thesis", "A thesis about what having a property is."),
    "Rm": ("posit", "Primitive resemblance is a basic posit of resemblance nominalism and trope theory."),
    "Hk": ("empirical", "Whether two properties have the same actual instances is observed."),
    # transcendent and immanent universals
    "Ub": ("posit", "Transcendent universals are a basic posit of platonists."),
    "Uu": _d("Metaphysics", "Universals.Uu"),
    "Wh": ("thesis", "A thesis about how things can be located."),
    "Fs": _d("AuditMetaphysics", "MetaAudit.Fs"),
    # principle of sufficient reason
    "Pd": ("thesis", "The principle of sufficient reason."),
    "Cu": ("thesis", "A modal thesis; necessitarians deny it."),
    "Xn": ("thesis", "A thesis about what explanation is."),
    "Nb": ("thesis", "The existence of a necessary concrete being."),
    # metaontology
    "Qv": ("thesis", "Quantifier variance."),
    "Ey": ("thesis", "Easy ontology."),
    "Hv": ("thesis", "Heavyweight realism about existence questions."),
    "Ev": ("thesis", "A thesis about what observation can tell us."),
    # statue and lump
    "St": _d("AuditMetaphysics", "MetaAudit.St"),
    "Se": _d("Metaphysics", "Mereology.Se"),
    "Sm": ("thesis", "A statement of modal intuition about the case."),
    # time travel
    "Tt": ("thesis", "A modal thesis about time travel."),
    "Gk": _d("AuditMetaphysics", "MetaAudit.Gk"),
    "Gu": _d("AuditMetaphysics", "MetaAudit.Gu"),
    # spacetime
    "Ss": ("thesis", "Substantivalism about spacetime."),
    "Hh": ("thesis", "Haecceitism about spacetime points."),
    "Gy": ("thesis", "Whether the theory is deterministic depends on how its possibilities are counted."),
    "Rw": ("empirical", "Whether rotation is absolute is a question for physics."),
    # quantum mechanics
    "Wq": _d("Metaphysics", "Quantum.Wq"),
    "Lq": ("empirical", "Whether the wave function ever collapses could in principle be tested."),
    "Dq": _d("Metaphysics", "Quantum.Dq"),
    "Hq": ("posit", "Hidden variables are a basic posit of pilot-wave theory."),
    "We": _d("AuditScience", "SciQuantum.We"),
    "Fv": ("posit", "A preferred frame is a posit no observation can test."),
    "Os": ("thesis", "Realism about quantum systems."),
    "Qd": ("thesis", "Preparation independence, an assumption of the PBR theorem."),
    "Qr": ("thesis", "Indeterminism at measurement; it depends on the interpretation."),
    "Bq": ("thesis", "A thesis about what quantum probabilities are."),
    # transcendental idealism
    "Td": ("thesis", "Transcendental realism about space and time."),
    "Ik": ("thesis", "The ideality of space and time."),
    "Wg": ("thesis", "A thesis about the world as a whole, which no observation tests."),
    "Kx": ("thesis", "A thesis about the limits of knowledge."),
    "Ty": _d("AuditEpistemology", "AEKant.Ty"),
    "Kt": _d("AuditEpistemology", "AEKant.Kt"),
    "Gw": _d("Reasons", "APriori.Gw"),
    # continuum hypothesis
    "Cz": _d("Metaphysics", "Sets.Cz"),
    "Uw": _d("Metaphysics", "Sets.Uw"),
    "Mw": _d("AuditScience", "SciMain.Mw"),
    "Sk": _d("AuditScience", "SciMain.Sk"),
    # perceptual experience
    "Hn": ("empirical", "Whether some hallucinations match perceptions is a question for psychology."),
    "Ck": _d("AuditMind", "PerceptAudit.Ck"),
    "Nk": _d("Experience", "Perception.Nk"),
    "Pm": ("thesis", "The phenomenal principle."),
    "Sj": _d("Experience", "Perception.Sj"),
    "Tx": ("thesis", "A thesis about what introspection finds."),
    "Rh": _d("Experience", "Qualia.Rh"),
    "Iv": _d("Experience", "Qualia.Iv"),
    # grounds of intentionality
    "Tl": ("thesis", "Teleosemantics."),
    "Il": ("thesis", "Inferential role semantics."),
    "Ii": ("thesis", "Interpretationism."),
    "Pg": _d("Experience", "Qualia.Pg"),
    "Pt": ("thesis", "Primitivism about content."),
    "Hw": ("thesis", "A modal intuition about a case."),
    "Sq": ("thesis", "Holists deny it."),
    "Dy": ("thesis", "Meaning sceptics and interpretationists deny it."),
    "Uc": _d("AuditMind", "MindAudit.Uc"),
    # propositional attitudes
    "Ba": _d("AuditMind", "MindAudit.Ba"),
    "Fy": ("thesis", "A thesis about the truth of a folk theory."),
    "Rk": _d("Experience", "Belief.Rk"),
    "Dj": _d("AuditMind", "MindAudit.Dj"),
    "Hj": _d("AuditMind", "MindAudit.Hj"),
    "Nx": _d("Experience", "Belief.Nx"),
    "Bz": _d("AuditMind", "MindAudit.Bz"),
    # propositions
    "Po": _d("AuditLanguage", "LangProp.Po"),
    "Wz": _d("Logic", "Coarse.Wz"),
    "Sn": _d("AuditLanguage", "LangProp.Sn"),
    "Uq": _d("AuditLanguage", "LangProp.Uq"),
    "Aj": _d("Logic", "ActTypes.Aj"),
    "Qi": ("thesis", "A thesis about which inferences are valid."),
    "Hi": _d("Logic", "Coarse.Hi"),
    "Ux": _d("AuditLanguage", "LangProp.Ux"),
    "Lg": _d("AuditLanguage", "LangProp.Lg"),
    "Ta": _d("Logic", "ActTypes.Ta"),
    # semantic content
    "Mn": _d("AuditLanguage", "LangContent.Mn"),
    "Lk": _d("AuditLanguage", "LangContent.Lk"),
    "Ry": _d("AuditLanguage", "LangContent.Ry"),
    "Kh": _d("AuditLanguage", "LangContent.Kh"),
    # theories of truth
    "Co": _d("AuditLanguage", "LangTruth.Co"),
    "Dh": _d("AuditLanguage", "LangTruth.Dh"),
    "Eh": _d("AuditLanguage", "LangTruth.Eh"),
    "Nf": ("posit", "Negative facts are a basic posit of some correspondence theories."),
    "Tc": ("thesis", "Truth-conditional semantics."),
    "Kb": _d("Logic", "Fitch.Kb"),
    "Uz": _d("Logic", "Fitch.Uz"),
    # meaning and rule-following
    "Du": _d("AuditLanguage", "LangRule.Du"),
    "Is": _d("AuditLanguage", "LangRule.Is"),
    "Ma": _d("AuditLanguage", "LangRule.Ma"),
    "Mp": _d("AuditLanguage", "LangRule.Mp"),
    "Nm": ("normative", "The normativity of meaning."),
    "Iz": ("thesis", "A modal thesis about rule-following."),
    "Fz": _d("AuditLanguage", "LangRule.Fz"),
    # saying and showing
    "Pj": _d("AuditLanguage", "LangShow.Pj"),
    "Lf": _d("AuditLanguage", "LangShow.Lf"),
    "Fh": _d("AuditLanguage", "LangShow.Fh"),
    "Tq": _d("AuditLanguage", "LangShow.Tq"),
    "Ih": ("thesis", "Resolute readers deny it."),
    # extended mind
    "Om": ("thesis", "A description of the case, which critics dispute."),
    "Xm": ("thesis", "The extended mind thesis."),
    "Kq": ("thesis", "A description of the case."),
    "Ng": ("thesis", "A proposed mark of the cognitive."),
    "Nn": ("thesis", "A thesis about the content of marks."),
    # other minds
    "Og": _d("Experience", "Machine.Og"),
    "Bs": _d("Experience", "Machine.Bs"),
    "Kd": _d("Experience", "Machine.Kd"),
    "Iu": _d("Experience", "Machine.Iu"),
    "Di": _d("Experience", "Machine.Di"),
    "Fr": ("empirical", "Behavioural experiments on fish test it."),
    "Fu": _d("AuditMind", "MindAudit.Fu"),
    "Ce": _d("AuditMind", "MindAudit.Ce"),
    # aesthetic experience
    "Ae": _d("Experience", "Aesthetic.Ae"),
    "Av": _d("Experience", "Aesthetic.Av"),
    "Ax": _d("AuditScience", "SciMain.Ax"),
    "Tb": _d("Experience", "Aesthetic.Tb"),
    "Lj": _d("Experience", "Aesthetic.Lj"),
    "Nq": _d("AuditScience", "SciMain.Nq"),
    # Newcomb's problem
    "Oj": ("normative", "A thesis about rational choice."),
    "Do": ("normative", "A principle of rational choice."),
    "Ew": ("normative", "A theory of rational choice."),
    "Rj": _d("Reasons", "Newcomb.Rj"),
    "Wr": ("normative", "A principle of rational choice."),
    # units of selection
    "Gj": _d("AuditScience", "SciSelection.Gj"),
    "Ok": _d("AuditScience", "SciSelection.Ok"),
    "Ru": _d("AuditScience", "SciSelection.Ru"),
    "Gh": ("empirical", "Genetics establishes context-dependent gene effects."),
    "Ox": ("empirical", "Genetics establishes meiotic drive."),
    # values in science
    "Ha": ("thesis", "A thesis about what scientists do as scientists."),
    "Pu": _d("AuditScience", "SciValues.Pu"),
    "Lv": ("normative", "A thesis about which values properly affect acceptance."),
    "Vl": ("normative", "A thesis about which values properly affect acceptance."),
    "Tz": ("normative", "A thesis about evidence thresholds in a case."),
    # panpsychism
    "Ny": ("thesis", "The denial of radical emergence."),
    "Ph": ("thesis", "Panpsychism."),
    "Kj": ("thesis", "Constitutive panpsychism."),
    # idealism and the external world
    "Oo": ("thesis", "Realism about ordinary objects; idealists deny it."),
    "Up": _d("AuditEpistemology", "AEKnow.Up"),
    "Yp": _d("AuditEpistemology", "AEKnow.Yp"),
    # responses to external-world skepticism
    "Jn": ("normative", "A thesis about what justification we have; skeptics deny it."),
    "Xk": _d("Reasons", "Skeptic.Xk"),
    "Xj": ("normative", "A thesis about what justification we have."),
    "Xe": ("thesis", "Whether our evidence favours the real world; underdetermination arguments deny it."),
    "Xr": ("normative", "A thesis about what can justify a belief."),
    "Xt": ("normative", "A thesis about what makes trust rational."),
    # pragmatic arguments for theism
    "Ee": ("normative", "Anti-pragmatism about belief, a principle of rational belief."),
    "Es": _d("AuditTheology", "TheoWager.Es"),
    "Wa": _d("AuditTheology", "TheoWager.Wa"),
    "Bg": ("normative", "A thesis about rational belief."),
    # classical and non-classical logic
    "El": _d("Logic", "Truth.El"),
    "Ec": _d("Logic", "Truth.Ec"),
    "Xc": _d("Logic", "Truth.Xc"),
    "Xl": _d("Logic", "Revision.Xl"),
    # foundations of mathematics
    "La": _d("Logic", "Math.La"),
    "Lo": _d("AuditScience", "SciFound.Lo"),
    "Fg": _d("Logic", "Math.Fg"),
    "Ko": _d("AuditScience", "SciFound.Ko"),
    "Nt": _d("AuditScience", "SciFound.Nt"),
    "Us": _d("AuditScience", "SciFound.Us"),
    "Wo": _d("AuditScience", "SciFound.Wo"),
    # metaphilosophy
    "Mq": _d("AuditScience", "SciMain.Mq"),
    "Py": _d("Reasons", "APriori.Py"),
    "Ia": ("thesis", "A thesis about evidence in philosophy; restrictionists deny it."),
    "Vv": ("empirical", "Experimental studies test it; replications disagree."),
    # teletransportation and mind uploading
    "Tu": ("thesis", "A stipulation of the case; some say continuity needs its ordinary cause."),
    "Tv": ("thesis", "Whether one survives teletransportation."),
    "Ue": ("thesis", "Whether one survives uploading that destroys the brain."),
    "Ug": ("thesis", "Whether one survives slow uploading."),
    "Uk": ("thesis", "Machine consciousness for brain emulations."),
    # the hard problem and zombies
    "Sz": ("thesis", "A thesis about what physics says."),
    "Xh": ("thesis", "The explanatory gap; type-A physicalists deny it."),
    "Mm": ("thesis", "Russellian monism."),
    "Qm": ("thesis", "A contested thesis about the explanation of our judgments about consciousness."),
    "Qj": ("normative", "A statement about what gives reason to believe."),
    # ontological arguments
    "Go": _d("Theology", "Theism.Go"),
    "Gz": _d("Theology", "Theism.Gz"),
    "Gg": _d("AuditTheology", "TheoAnselm.Gg"),
    "Eo": _d("AuditTheology", "TheoAnselm.Eo"),
    "Xi": _d("AuditTheology", "TheoAnselm.Xi"),
    "Mb": _d("Theology", "Theism.Mb"),
    # moral argument
    "Bm": _d("AuditTheology", "TheoGod.Bm"),
    # necessary connection
    "Na": ("thesis", "Causal necessitation; regularity theorists deny it."),
    "Kk": ("thesis", "A thesis about knowledge of causal necessity."),
    "Id": ("thesis", "A thesis about our concept of causation."),
    "Io": ("thesis", "A thesis about what we perceive in causation."),
    # interlevel metaphysics
    "Vs": ("thesis", "A thesis about supervenience."),
    "Vd": _d("Experience", "Levels.Vd"),
    "Vz": ("thesis", "A thesis about realization."),
    "Vn": ("thesis", "A thesis about grounding."),
    "Nz": ("thesis", "A thesis about which properties are functional."),
    "Ms": _d("Experience", "Levels.Ms"),
    # which beings are conscious
    "Hf": _d("AuditMind", "MindAudit.Hf"),
    "Nw": _d("AuditMind", "MindAudit.Nw"),
    "Ke": _d("AuditMind", "MindAudit.Ke"),
    "Bu": _d("AuditMind", "MindAudit.Bu"),
    "Bx": ("thesis", "A thesis about how many neurons consciousness needs."),
    "Vp": _d("AuditMind", "MindAudit.Vp"),
    "Aa": _d("AuditMind", "MindAudit.Aa"),
    # practical reason
    "Hm": ("normative", "Instrumentalism about reasons."),
    "Am": _d("Reasons", "Instrumentalism.Am"),
    "Ku": ("normative", "Constitutivism about practical reason."),
    "Kv": ("normative", "A thesis about reasons to be moral."),
    "Wi": ("thesis", "The practical wisdom account of practical reason."),
    "Qp": ("normative", "The guidance demand on practical reason."),
    "Qx": ("thesis", "The phenomenal concept strategy."),
    # free speech
    "Zh": ("normative", "A principle about when the government may limit liberty."),
    "Za": ("normative", "A statement about what the law may ban."),
    "Zb": ("thesis", "Whether hate speech harms mixes evidence about its effects with a view of what harm is."),
    "Zc": ("empirical", "Whether true views win out in open debate is a question for history and social science."),
    "Zg": ("empirical", "How officials would use a hate speech law is a question for history and law."),
    "Ze": ("normative", "A statement about what it is morally permissible for private platforms to do."),
    "Zf": ("empirical", "Where public debate happens is observed."),
    # assisted dying
    "Ya": ("normative", "A statement about what the law may forbid."),
    "Yb": ("empirical", "Whether safeguards keep vulnerable people from dying under pressure is observed where such a law is in force."),
    "Yf": ("normative", "A principle about when ending a life is wrong."),
    "Yu": ("empirical", "Whether any suffering is beyond the reach of palliative care is a question for medicine."),
    "Ye": ("normative", "A thesis about the moral weight of killing and letting die."),
    # drug laws
    "Qa": ("normative", "A statement about what the law may punish."),
    "Qh": ("empirical", "Whom drug use harms, and how much, is a question for public health and criminology."),
    "Qe": ("thesis", "Whether addiction takes away choice mixes brain science with a view of what a free choice is."),
    "Qf": ("empirical", "Whether punishing drug use does more harm than good is a question for criminology and public health."),
    "Qg": ("normative", "A statement about what the law may punish."),
    # immigration
    "Ja": ("normative", "A statement about what a country may do."),
    "Jb": ("normative", "A statement about human rights."),
    "Jg": ("normative", "A statement about desert."),
    "Jd": ("normative", "A statement about the rights of a people."),
    "Je": ("normative", "A statement about whose interests a country ought to weigh more."),
    "Jf": ("empirical", "Whether immigration makes the lowest-paid citizens worse off is a question for economics."),
}

DEF = ("definitional", "")
PREMISE = ("premise", "")
PROVEN = ("proven", "")

AXIOM_KIND = {
    # free will
    "LEEWAY": PREMISE, "SOURCE": PREMISE, "RESP": PREMISE, "PAP": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "NEEDSRC": ("proven", "Follows from the Lean definitions of its atoms."), "KEEPPAST": PREMISE, "KEEPLAWS": PREMISE,
    "CONSEQ": PROVEN, "NOULTIMACY": PROVEN, "SOURCEULT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "REASONSRESP": ("consistent", "Lean shows the premise is consistent with determinism, both keep premises and no leeway; it does not show the premise is true."),
    "SOURCERR": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "LUCK": PROVEN, "GUARANTEE": PREMISE,
    "NATURAL": PREMISE, "DETERM": PREMISE,
    # mind
    "QUALIA": PREMISE, "GAP": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "MENTCAUSE": PREMISE, "CLOSURE": PREMISE,
    "NOIDENTITY": PREMISE, "EXCLUSION": PROVEN, "PRODUCTION": PREMISE,
    "GENUINEOVER": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "NOOVER": PREMISE, "BRIDGE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "PHYSAGENT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "MINDNAT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "NATONLY": PREMISE,
    # metaethics
    "COGNIT": PREMISE, "INTERNAL": PREMISE, "BELIEFNOMOTIVE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "MORALKNOW": PREMISE, "KNOWREQ": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "OPENQ": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # theology
    "THEISM": PREMISE, "EVIL": PREMISE,
    "BESTCREATION": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "ALLFEASIBLE": PREMISE, "BETTERNOEVIL": PREMISE, "NOEVILIFBEST": PROVEN,
    "INFEASIBLEFREE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "GODNONNAT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NATEVIL": PREMISE,
    "NATURALISEVIL": ("proven", "Natural evil is a kind of evil by the meaning of the term."),
    "GRATUITOUSISEVIL": ("proven", "Gratuitous evil is a kind of evil by the meaning of the term; the Lean definition of Gratuitous also needs evil in the actual world."),
    "NATFREE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NOANGELS": PREMISE, "GRATUITOUS": PREMISE, "INSCRUTABLE": PREMISE,
    "NOSEEUM": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "NOGRATUITOUS": PROVEN, "HIDDEN": PREMISE, "LOVENOHIDING": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # epistemology
    "EXTKNOW": PREMISE, "KCLOSURE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NOBIV": PREMISE,
    "EPISTREAL": PREMISE, "PARITY": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "EPNONNAT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # time and fatalism
    "BIVALENCE": PREMISE, "TRUTHFIX": PROVEN, "PASTTRUTH": PREMISE,
    "ETERNAL": PREMISE, "ETERNALBIV": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "OMNISCIENT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "FOREFIX": PROVEN, "PASTBELIEF": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "FIXNOLEEWAY": PROVEN,
    "INTIME": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # personal identity
    "PSYCH": PREMISE, "FISSION": PREMISE, "BRANCH": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "ONEONE": ("proven", "Identity is transitive: one person cannot be identical to two distinct people."),
    "FISSIONGOOD": PREMISE, "IDMATTERS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "ANIMAL": PREMISE,
    "ANIMALBIO": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "SOUL": PREMISE, "SOULNOTPSY": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "SOULNONPHYS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "ONEKIND": ("proven", "Animals are material organisms and souls are immaterial by definition."),
    "ONEORIGINAL": PREMISE, "SHAREDSTAGES": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "BRAIN": PREMISE,
    "BRAINPSY": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "ANIMALBRAIN": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "SOULBRAIN": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # mathematics
    "MATHKNOW": PREMISE,
    "FACTIVE": ("proven", "Knowledge is factive."),
    "SEMUNIF": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "CAUSALK": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "INDISP": PREMISE,
    "INDISPEXIST": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "REALISM": PREMISE,
    "ABSNAT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # punishment
    "PUNISH": PREMISE, "GROUNDS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "RETDESERT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "DESERTREQ": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "SCAPEGOAT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NORETLIMIT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NOSCAPEGOAT": PREMISE,
    "NOMEANS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "HARSHER": PREMISE, "CONTROLDESERT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "CONTROLP": PREMISE,
    # ethics
    "ACTCONS": PREMISE, "DEMAND": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NODEMAND": PREMISE,
    "FOOTBRIDGE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NOPUSH": PREMISE, "CONSTRAINTS": PREMISE,
    "CONSTRFB": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "CONSTRNOTAC": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "PUNCONS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # death
    "DEATHBAD": PREMISE, "HARMNEEDSSUBJ": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NOSOULENDS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "NOSUBJECT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "SYMMETRY": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NOPRENATAL": PREMISE,
    "SOULSURVIVE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NOSOUL": PREMISE, "MORELIFE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "TEDIUM": PREMISE,
    # laws
    "SUMMARYLAWS": PREMISE, "SUMMARYCHOICE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "GOVERNING": PREMISE,
    "RIVALS": ("proven", "To govern is by meaning more than to summarize, so the two views are contraries."),
    "GOVKEEP": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # moral luck
    "CPBLAME": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "BLAMEDIFF": PREMISE, "SAMECONTROL": PREMISE,
    "CPSOURCE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # science
    "SUCCESS": PREMISE, "NMA": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "IBE": PREMISE, "PASTFALSE": PREMISE,
    "NMASTRUCT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "STRUCTURECONTENT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "REASONTOBELIEVE": PREMISE, "PMIREASON": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "PMI": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # language
    "EXTERNALISM": PREMISE, "PRIVACCESS": PREMISE, "EXAPRIORI": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "WATERCONDITIONAL": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "APRIORIWATER": ("proven", "Frame.K validates transmission (theorem `closure`); Wright and Davies deny transmission, which needs a semantics without closure."), "NOAPWATER": PREMISE, "SEMANTICNOBIV": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # justice
    "MERIT": PREMISE, "BASES": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "LOTTERY": PREMISE,
    "INCOMEDESERT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "PATTERNED": PREMISE, "LIBERTY": PREMISE,
    "LIBERTYUPSETS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NOINTERFERE": PREMISE, "VEILSTRUCTURE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "STRUCTUREPATTERN": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "VEIL": PREMISE,
    # politics
    "AUTONOMY": PREMISE, "AUTHORITY": PREMISE, "AUTONOMYNOAUTH": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "CONSENT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NOCONSENT": PREMISE, "AUTONOMYSOURCE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # action
    "FORREASONS": PREMISE, "REASONCAUSES": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "REASONSMENTAL": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "CAUSALANALYSIS": PREMISE, "DEVIANT": PREMISE,
    "DEVIANTNOSUFF": ("proven", "A deviant chain is by definition a case of being caused by a reason without acting for it."),
    "AKRASIA": PREMISE, "WANTMOST": PREMISE, "JUDGEWANT": PREMISE,
    "NOAKRASIAPRINC": ("proven", "Davidson's derivation: P1 and P2 chain to 'when free, we do what we judge better'; pure logic."),
    "JUDGEMOTIV": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # composition
    "COMPOSITES": PREMISE, "RESTRICTED": PREMISE, "VAGUECOMP": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "NOVAGUE": PREMISE,
    "ANIMALCOMP": ("proven", "An animal is a many-celled organism, so it has proper parts."),
    # vagueness
    "GENBIV": PREMISE,
    "BIVSHARP": ("proven", "Follows from the Lean definitions of its atoms."),
    "INSTANCECUTOFF": ("proven", "A true instance makes the existential true: the Lean truth model's meaning postulate for 'some number is the cutoff'."),
    "NOCUTOFF": PREMISE, "TOLERANCE": PREMISE, "HEAPS": PREMISE,
    "GENBIVFUT": ("proven", "An instance of a universal statement, since future contingents are meaningful statements."),
    "GAPSHARP": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "HIGHERORDER": PREMISE,
    # aesthetics
    "BETTERTASTE": PREMISE, "BETTERFACT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "FAULTLESS": PREMISE,
    "BETTERFAULT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "FAULTNOFACT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "AESTHNONNAT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # fine-tuning
    "FINETUNED": PREMISE, "EXPLAIN": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NOMULTIVERSE": PREMISE,
    "DESIGNGOD": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # truth
    "LIARMEANS": PREMISE, "TSCHEMA": PREMISE,
    "LIAR": ("proven", "The classical liar derivation; only dialetheists, who reject classical logic, deny it."),
    "EXPRESSIVE": PREMISE,
    "REVENGE": ("proven", "The strengthened-liar derivation. Lean shows more: expressiveness alone is inconsistent with self-reference (Tarski's undefinability, theorem Truth.no_Rv)."),
    # causation
    "DIFFMAKING": PREMISE,
    "NOCOMPETE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "PREEMPTION": PREMISE,
    "PREEMPTFAIL": ("proven", "Pe says some causes make no difference, which contradicts Cf by meaning."),
    "SIMPLEDEP": PREMISE,
    "SIMPLEISDIFF": ("proven", "Simple counterfactual dependence is the case of difference-making with no other fact kept the same."),
    "TRANSFER": PREMISE, "PROCESSNOTDIFF": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # population
    "PERSONAFFECT": PREMISE, "NONIDENTITY": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "WRONGCHOICE": PREMISE,
    "AXIOLOGYTRADEOFF": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "NOOTHER": PREMISE, "NOREPUGNANT": PREMISE, "IMPERSONAL": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # persistence
    "CHANGE": PREMISE, "TEMPINTR": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "PRESENTNOTETERNAL": ("proven", "Presentism says only the present exists; eternalism says the future exists too."),
    "ENDURANCE": PREMISE, "OCCUPANCY": PREMISE, "GENUINECHANGE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "PARTSCHANGE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # machine minds
    "FUNCTIONALISM": PREMISE, "FUNCAI": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "CHINESEROOM": PREMISE,
    "ZOMBIEPOSS": PREMISE, "AQNOTFN": ("proven", "Follows from the Lean definitions of its atoms."), "ZOMBIE": PROVEN,
    "PHYSICALISM": PREMISE,
    # euthyphro
    "DCT": PREMISE, "COMMANDARBITRARY": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NOTARBITRARY": PREMISE,
    "DCTGOD": ("proven", "Obligations constituted by God's commands need a God who commands."),
    "DCTKNOW": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "ATHEISTKNOW": PREMISE, "KCNOATHEIST": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # libet
    "RPPRECEDES": PREMISE, "RPINITIATES": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "CONSCIOUSWILL": PREMISE,
    "SOURCEWILL": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "VETONEURO": PREMISE,
    "WILLCAUSE": ("proven", "Follows from the Lean definitions of its atoms."),
    # Lucas-Penrose
    "KNOWOWNGODEL": PREMISE,
    "SYSTEMNOGODEL": ("proven", "Follows from the Lean definitions of its atoms."),
    "CONSISTENTREASON": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "FUNCCOMP": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "UNDECIDABLEIFSYS": ("proven", "Follows from the Lean definitions of its atoms."),
    "NOIGNORABIMUS": PREMISE,
    # veil
    "MAXIMIN": PREMISE, "VEILMAX": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "CONSJUST": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "WELFARIST": PREMISE, "MAXIMINCOND": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "EQUIPROB": PREMISE,
    # hedonism
    "HEDONISM": PREMISE, "MACHINE": PREMISE, "MACHINEHD": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "EXPNODEATHHARM": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # reference
    "DESCRIPT": PREMISE, "MODALARG": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "MODALINTUIT": PREMISE,
    "CAUSALREF": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "CAUSALEXT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "CAUSALMEANING": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "INFORMATIVE": PREMISE, "MEANINGNOINFO": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # modality
    "POSSWORLDS": PREMISE, "ERSATZFAIL": PREMISE, "CONCRETEWORLDS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "MRMULTIVERSE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "WORLDBOUND": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "COUNTERPARTNOTSELF": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "DERE": PREMISE,
    # induction
    "INDUCTIONJ": PREMISE, "NEEDSNONCIRC": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NOINDJUST": PREMISE,
    "CORROBORATION": PREMISE, "PREFERNEEDSIND": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "IBEIND": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # McTaggart
    "TIMEREAL": PREMISE, "NEEDSA": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "ACONTRA": PREMISE,
    "MCTAGGART": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "NOINCOMPAT": PROVEN,
    "BETERNAL": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "APRESENT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "RELIEFPAST": PREMISE, "THANKGOODNESS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # Molinism
    "MIDDLEKNOW": PREMISE,
    "MKCCF": ("proven", "Middle knowledge is knowledge of counterfactuals of freedom, and knowledge is factive."),
    "TRANSWORLD": PREMISE, "TWCCF": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "TWDNOGOOD": PROVEN, "GOODFEASIBLE": PREMISE, "CCFINFEAS": PROVEN, "GROUNDING": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "NOGROUNDS": PREMISE, "HARDCCF": PREMISE, "HARDCCFFIX": PROVEN,
    # analysis of knowledge
    "FALLIBLE": PREMISE, "GETTIERCASE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "BARNCASE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "ANTILUCK": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "JTB": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NOFALSELEMMA": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "ANALYSABLE": PREMISE, "KMENTAL": PREMISE,
    "NOCONJANALYSIS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "INFALLSKEP": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # epistemic justification
    "ACCESSJ": PREMISE, "RELIABILISM": PREMISE,
    "RIVALJ": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "NEWDEMON": PREMISE, "DEMONREL": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "CLAIRVOYANT": PREMISE, "CLAIRVOYREL": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "KIDSJUST": PREMISE, "ACCESSKIDS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "RELNOREASON": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "RELINDUCT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # structure of justification
    "KNEEDSJ": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "REGRESS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "HASREASON": PREMISE, "ONLYBELIEFS": PREMISE,
    "NOBASIC": ("proven", "Follows from the Lean definitions of its atoms."),
    "ISOLATION": PREMISE, "FINITEMIND": PREMISE,
    # knowledge sentences
    "LOWBANK": PREMISE, "HIGHBANK": PREMISE,
    "BANKSHIFT": ("proven", "The cases fix evidence, belief and truth; only stakes or context differ."),
    "PURISM": PREMISE, "DISAGREE": PREMISE, "CXNODISAGREE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NOASSESSREL": PREMISE,
    "CXANSWER": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "INVARIANTANSWER": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "DISQUOTATION": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # a priori knowledge and concepts
    "MATHAP": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "EMPIRICISM": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "REVISABLE": PREMISE,
    "MATHSYNTHETIC": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "APDISTINCTION": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "ANALYTICFIXED": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "APUNREV": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "CONCEPTLEARN": PREMISE, "LEARNNATIVE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "CONCEPTEMP": PREMISE,
    # belief and credence
    "LOCKEAN": PREMISE, "CONJCLOSE": PREMISE, "CONSISTENT": PREMISE,
    "LOTTERYPARADOX": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "BELIEFFIRST": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NOPROBBELIEF": PREMISE,
    "THRESHOLDBASIC": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "BELIEFROUTE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # rational disagreement
    "REASONABLEDIS": PREMISE, "PERMLUCK": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NOLUCK": PREMISE, "EQUALWEIGHT": PREMISE,
    "METADISAGREE": PREMISE, "SELFUNDERMINE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "PERMSTEAD": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # Sleeping Beauty
    "NOEVIDENCE": PREMISE, "NOCHANGE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "CENTERED": PREMISE, "MONDAYHALF": PREMISE,
    "THIRDER": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # trolley cases and double effect
    "SWITCH": PREMISE, "TROLLEYPROBLEM": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "DOUBLEEFFECT": PREMISE, "LOOPCASE": PREMISE,
    "LOOPMEANS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "DDEINTENT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NOINTENT": PREMISE, "SELFCOST": PREMISE,
    "NOSACRIFICE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "DDENOTAC": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "DOINGALLOWING": PREMISE, "DDASWITCH": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # virtue ethics
    "VIRTUERIGHT": PREMISE, "VIRTUERIVAL": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "DEONTOLOGY": PREMISE, "DEONCONSTR": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "GUIDANCE": PREMISE, "NOGUIDE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "SELFIMPROVE": PREMISE, "VIRTUENOTSELF": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "CONSTRMIN": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "PARADOX": PREMISE,
    # eating animals
    "SUFFERCOUNTS": PREMISE, "HUMANSTATUS": PREMISE, "MARGINALCASES": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "FACTORYFARMS": PREMISE, "NONECESSITY": PREMISE, "NEEDLESSHARM": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "OMNIVORE": PREMISE,
    "MAKESDIFF": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NODIFF": PREMISE, "FLOANIMALS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "VEGANBRIDGE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "LACTOOVO": PREMISE,
    # abortion
    "PERMISSIBLE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "FUTURELIKEOURS": PREMISE, "FLOFETUS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "KILLWRONG": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "PERSONVIEW": PREMISE, "PERSONFETUS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "PERSONINFANT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "NOINFANTICIDE": PREMISE, "VIOLINIST": PREMISE, "BODYRIGHTS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "PEOPLESEEDS": PREMISE, "KILLWRONGMOST": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "GOODSAMARITAN": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "KILLWRONGCASES": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # human genetic engineering
    "THERAPY": PREMISE, "NOLINE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NOPRINCIPLEDLINE": PREMISE, "BENEFICENCE": PREMISE,
    "BENEFICENCEENH": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "BENEFICENCEWC": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "GIFTEDNESS": PREMISE,
    "GIFTNOENHANCE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "AUTHORSHIP": PREMISE, "AUTHORNOENH": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "EDUCATIONPARITY": PREMISE, "PARITYENH": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # environmental ethics
    "LASTMAN": PREMISE, "LASTMANVALUE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "ANTHROPOCENTRISM": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "SENTIENCE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "LANDETHIC": PREMISE, "HOLISMSACRIFICE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NOECOFASCISM": PREMISE,
    # moral principles
    "HOLISM": PREMISE, "HOLISMPART": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "GENERALISM": PREMISE, "SUPERVENIENCE": PREMISE,
    "LEARNABLE": PREMISE, "PATTERNS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "VIRTUEUNCODIFIABLE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # ought implies can
    "OIC": PREMISE, "GUIDEOUGHT": PREMISE, "GUIDEOIC": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "SELFDISABLED": PREMISE,
    "SELFDISABLEDOIC": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "WRONGDOING": PREMISE, "OICLEEWAY": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "DILEMMAS": PREMISE,
    "AGGLOMERATION": PREMISE,
    "OICDILEMMA": ("proven", "Logic: combining the two oughts gives an ought to do what cannot be done."),
    # normative concepts
    "SOMEBASIC": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "BUCKPASSING": PREMISE, "OUGHTREASON": PREMISE, "REASONEXPLAIN": PREMISE,
    "WRONGKIND": PREMISE, "WKRFIT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "FITACTS": PREMISE, "CONSPRIORITY": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # meaning of life
    "MEANINGFUL": PREMISE, "SISYPHUS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NOTSISYPHUS": PREMISE, "NOOBJVALUE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "COSMICNEED": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "COSMIC": PREMISE, "GODNEED": PREMISE, "MEANINGGOD": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "GODVALUE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NOGODVALUE": PREMISE,
    # well-being
    "THREEVIEWS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "STRANGER": PREMISE, "DESIRESTRANGER": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "RESONANCE": PREMISE,
    "LISTALIEN": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # capital punishment
    "CAPITAL": PREMISE, "DESERVEDEATH": PREMISE, "DEATHDESERT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "DESERTBASIC": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "WRONGFULEXEC": PREMISE, "IRREVERSIBLE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "DETERRENT": PREMISE, "DETERCAP": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "CONSEQPUNISH": PREMISE,
    # communitarianism
    "PRIORITYRIGHT": PREMISE, "UNENCUMBERED": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "CONSTITUTIVE": PREMISE,
    "COMMONASSET": PREMISE, "ASSETCOMMUNITY": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # self-ownership
    "SELFOWNERSHIP": PREMISE, "TAXLABOUR": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "REDISTRIBUTE": PREMISE,
    "OWNNOTCOMMON": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "LOTTERYASSET": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # capitalism and socialism
    "CALCULATION": PREMISE, "PREFERACHIEVABLE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "EXPLOITATION": PREMISE,
    "EXPLOITSOCIALISM": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "EXPLOITOWN": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "CONSENTINGADULTS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "CAMPINGTRIP": PREMISE, "DESIRABLEPREFER": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # legal positivism
    "POSITIVISM": PREMISE, "PRINCIPLES": PREMISE, "PRINCIPLESNOTSOCIAL": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "RADBRUCH": PREMISE, "LEXINIUSTA": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "UNJUSTLAWS": PREMISE,
    "THEORYDISAGREE": PREMISE, "DISAGREENOTSOCIAL": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "AUTHORITYSOURCES": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "LAWAUTHORITY": PREMISE,
    # gender
    "GENDERREAL": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "SEXGENDER": PREMISE, "TRANSWOMEN": PREMISE, "CIRCULARITY": PREMISE,
    "SOCIALSHARED": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "COMMONALITY": PREMISE,
    # gender categories
    "AMELIORATE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "KEEPMEANING": PREMISE, "HIERARCHY": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "HIERARCHYSHARED": ("proven", "The hierarchy analysis names one social position for all women."),
    "HIERARCHYEND": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "LIVEDCATEGORIES": PREMISE, "INCLUSION": PREMISE,
    "HIERARCHYEXCLUDES": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # race
    "BIOESSENCE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "SOCIALESSENCE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NOESSENCE": PREMISE, "CLUSTERS": PREMISE,
    "CLUSTERRACE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "RACIALIZED": PREMISE,
    # race categories
    "CARRIESESSENCE": PREMISE, "FALSEBELIEF": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "CONSERVE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NOREVISION": PREMISE,
    "DROPFALSE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "TRACKINJUSTICE": PREMISE, "TRACKKEEP": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # ideal and non-ideal theory
    "IDEALFIRST": PREMISE, "COMPARATIVE": PREMISE, "NEEDIDEAL": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "IDEOLOGY": PREMISE,
    "COMPLIANCE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "OICFEASIBLE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # properties and universals
    "ONEOVERMANY": PREMISE, "PROPKINDS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "INSTRELATION": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "INSTREGRESS": PREMISE,
    "TROPELIKENESS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "CLASSLIKENESS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "RESEMBLANCEREGRESS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "COEXTENSION": PREMISE, "CLASSPOSSIBLE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "ACTUALISM": PREMISE,
    # transcendent and immanent universals
    "UNIVERSALS": PREMISE, "UNINSTANTIATED": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "NOWHERE": ("proven", "A universal with no instances has nowhere to be located."),
    "IMMANENTLOCATION": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NOMULTILOCATION": PREMISE, "ABSTRACTNONNATURAL": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "SELFPREDICATION": PREMISE, "THIRDMAN": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # principle of sufficient reason
    "PSR": PREMISE, "CONTINGENCY": PREMISE, "NECESSITATION": PREMISE, "MODALCOLLAPSE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "COSMOLOGICAL": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NONECESSARYBEING": PREMISE, "CHANCE": PREMISE, "CHANCEBRUTE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # quantum mechanics
    "COMPLETE": PREMISE, "LINEAR": PREMISE, "DETERMINATE": PREMISE,
    "MEASUREMENTPROBLEM": ("proven", "Follows from the linear mathematics of quantum states, not from a disputed metaphysics. Lean proves it in a toy model (natural-number amplitudes) where Wq is the eigenstate-eigenvalue rule."),
    "INCOMPLETE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "FOLIATION": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NOFRAME": PREMISE, "PSIONTIC": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "PREPINDEP": PREMISE,
    "REALSTATES": PREMISE, "COLLAPSECHANCE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "PROBRULE": PREMISE, "BRANCHPROBABILITY": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # spacetime
    "ABSOLUTEROTATION": PREMISE, "BUCKET": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "SHIFTDISTINCT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "SHIFTNOREASON": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "HOLE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "GRDETERMINISM": PREMISE,
    # time travel
    "TIMETRAVEL": PREMISE, "CANKILL": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "CANNOTKILL": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NOBOTH": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "NOPASTTOVISIT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # statue and lump
    "STATUELUMP": PREMISE, "STATUECOMPOSITE": ("proven", "A statue and a lump of clay have proper parts."),
    "MODALDIFFERENCE": PREMISE, "MODALINDISCERNIBLE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NOCOINCIDENCE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "OVERLAPPINGWORMS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # metaontology
    "JOINTS": PREMISE, "VARIANCE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "EASY": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "EASYCOMPOSITES": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "UNOBSERVABLE": PREMISE, "VERIFICATION": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # transcendental idealism
    "ANTINOMYTHESIS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "ANTINOMYANTITHESIS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "GEOMETRY": PREMISE,
    "GEOMETRYIDEAL": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "GEOMETRYAPRIORI": ("proven", "A priori knowledge of geometry is some a priori knowledge."),
    "ONLYFORMS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "KNOWINTUITION": PREMISE, "HUMILITY": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "AFFECTION": PREMISE,
    "AFFECTKNOW": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # continuum hypothesis
    "SETPLURALISM": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "PLURALINDETERMINATE": ("proven", "Follows from the Lean definitions of its atoms."), "SHARPCONCEPT": PREMISE,
    "SHARPUNIVERSE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "UNIVERSEDETERMINATE": ("proven", "In a single universe of sets every statement about its sets is true or false."),
    "PLATONISMUNIVERSE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # perceptual experience
    "HALLUCINATION": PREMISE, "COMMONFACTOR": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NAIVEREALISM": PREMISE,
    "NAIVEDISJUNCTION": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "PHENOMENALPRINCIPLE": PREMISE, "FROMHALLUCINATION": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "NOSENSEDATA": PREMISE,
    "NAIVENOSENSEDATA": ("proven", "Naive realism says the perceived objects themselves are what we are directly conscious of."),
    "TRANSPARENCY": PREMISE, "TRANSPARENTCONTENT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "INVERTEDSPECTRUM": PREMISE,
    "INVERTEDQUALIA": ("proven", "Experiences that represent the same things yet differ in character do not have character fixed by content."),
    "INVERTEDNEEDSQ": ("definitional", "FLAG for expert review: Lean (Experience.lean: Qualia) proves it only when 'could' ranges over actual experiences; with separate possible worlds, a possible inversion does not make phenomenal consciousness actual."),
    # grounds of intentionality
    "PHENOMENALNEEDSQ": ("proven", "What fixes content must exist."),
    "INTENTIONALITY": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "SWAMPMAN": PREMISE, "TELEOHISTORY": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "SHAREDCONTENT": PREMISE,
    "ROLEHOLISM": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "CONTENTDETERMINATE": PREMISE, "INTERPRETINDETERMINACY": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "UNCONSCIOUSCONTENT": PREMISE, "PHENOMENALUNCONSCIOUS": PREMISE,
    "PRIMITIVENONNATURAL": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # propositional attitudes
    "BELIEFSEXIST": PREMISE, "FOLKFALSE": PREMISE, "ELIMINATION": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "BELIEFNATURE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "CHESSPROGRAM": PREMISE,
    "CHESSREPRESENT": ("proven", "A belief stored in no representation is not a stored representation."),
    "PARALYSIS": PREMISE, "PARALYSISDISPOSITION": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "SLEEPBELIEF": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # propositions
    "QUANTIFIEDBELIEF": PREMISE, "PROPOSITIONSEXIST": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "PROPOSITIONKINDS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "HYPERINTENSIONAL": PREMISE,
    "COARSEWORLDS": ("proven", "Every necessary truth holds in every world, so as sets of worlds all necessary truths are one set."),
    "UNITY": PREMISE, "STRUCTUREUNITY": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "LEARNABILITY": PREMISE, "SIMPLEUNLEARNABLE": ("proven", "Follows from the Lean definitions of its atoms."),
    "ACTSNOTTRUE": PREMISE,
    "ACTTRUTH": ("proven", "Propositions are true or false, so if they are act types, some act types are."),
    # semantic content
    "SEMANTICVIEWS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "CONTEXTSHIFT": PREMISE, "SHIFTCONTENT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "INSTABILITY": PREMISE,
    "COMMUNICATION": PREMISE, "MINIMALKNOWS": PREMISE,
    # theories of truth
    "TRUTHTHEORIES": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "CORRESPONDNEGATIVE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NONEGATIVEFACTS": PREMISE,
    "DEFLATIONTRANSPARENT": ("proven", "Follows from the Lean definitions of its atoms."), "TRUTHCONDITIONS": PREMISE, "DEFLATIONMEANING": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "EPISTEMICKNOWABLE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "KNOWABILITY": ("proven", "Fitch's proof, valid in standard epistemic modal logic; a candidate for a Lean proof."),
    "UNKNOWNTRUTHS": PREMISE,
    # meaning and rule-following
    "MEANINGFIXED": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NORMATIVITY": PREMISE, "NORMDISPOSITION": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "INTERPRETREGRESS": PREMISE, "ISOLATEDRULES": PREMISE, "COMMUNITYISOLATED": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "FINITESTATE": PREMISE, "PRIMITIVEFINITE": ("proven", "Follows from the Lean definitions of its atoms."),
    # saying and showing
    "PICTURE": PREMISE, "FORMUNSAYABLE": PREMISE, "FORMSENSELESS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "SELFAPPLICATION": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "SENSELESSEMPTY": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "INSIGHT": PREMISE,
    # extended mind
    "OTTO": PREMISE, "FUNCTIONALPARITY": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "COUPLED": PREMISE, "COUPLINGCONSTITUTES": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "NONDERIVED": PREMISE, "NOTEBOOKDERIVED": PREMISE, "MARKOFCOGNITIVE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # other minds
    "ORGANIZATIONALINVARIANCE": PREMISE,
    "FUNCTIONALORGANIZATION": ("proven", "If mental states are functional roles, functional duplicates share them."),
    "BRAINSIMULATION": PREMISE,
    "ORGANIZEDCOMPUTER": ("proven", "An instance of organizational invariance."),
    "BIOLOGICALVIEW": PREMISE, "IIT": PREMISE, "DIGITALINTEGRATION": PREMISE,
    "IITCOMPUTER": ("proven", "An instance of integrated information theory."),
    "FISHPAIN": PREMISE, "ANALOGY": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "CORTEX": PREMISE, "CORTEXFISH": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # aesthetic experience
    "AESTHETICKINDS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "TRAGEDY": PREMISE,
    "TRAGEDYPLEASURE": ("proven", "A pleasure is pleasant."),
    "LITERATURE": PREMISE,
    "LITERATUREPERCEPTION": ("proven", "Perceptual attention includes perception."),
    "NOSPECIALSTATE": PREMISE, "SPECIALSTATE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # Newcomb's problem
    "DOMINANCE": PREMISE, "DOMINANCETWOBOX": ("proven", "Follows from the Lean definitions of its atoms."), "EVIDENTIALTHEORY": PREMISE,
    "RELIABLEPREDICTOR": PREMISE,
    "EVIDENTIALONEBOX": ("proven", "A calculation from the payoffs and the reliability of the predictor."),
    "RICHERCHOICE": PREMISE, "RICHERONEBOX": ("proven", "Follows from the Lean definitions of its atoms."),
    # units of selection
    "SOMEUNIT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "REPLICATORS": PREMISE, "ORGANISMSNOTCOPIED": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "GENECONTEXT": PREMISE,
    "NOGENESELECTION": PREMISE,
    "BOOKKEEPING": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "OUTLAWGENES": PREMISE, "OUTLAWSELECTION": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # values in science
    "ACCEPTANCE": PREMISE, "ALLRISKY": PREMISE, "PURERESEARCH": PREMISE, "INDUCTIVERISK": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "PUREFREE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "EVERYSOME": ("proven", "What holds of every acceptance holds of some."),
    "TOXICOLOGY": PREMISE, "TOXICLADEN": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "VALUEFREEIDEAL": PREMISE,
    # panpsychism
    "NOEMERGENCE": PREMISE, "PANPSYCHISMARGUMENT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "MICROCOMBINATION": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "COMBINATIONPROBLEM": PREMISE,
    # idealism
    "VEILOFIDEAS": PREMISE, "MINDINDEPENDENCE": PREMISE, "VEILSKEPTIC": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "UNPERCEIVED": PREMISE,
    "PERCEIVEDBYGOD": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NOPERCEIVER": PREMISE, "PERCEIVERISGOD": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # pragmatic arguments for theism
    "NOEVIDENCEEITHERWAY": PREMISE, "WAGERVALUE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "VALUERATIONAL": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "MANYGODS": PREMISE,
    "WILLTOBELIEVE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "EVIDENTIALISM": PREMISE,
    "EVIDENCEONLY": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # responses to external-world skepticism
    "KNOWNEEDSNOTBIV": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "ABDUCTIONNEEDSIBE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "ACCESSNOPROCESS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "JUSTIFIEDNOTBIV": PREMISE, "TWOROUTES": ("proven", "Either it rests on them or it does not."),
    "NOTRANSMISSION": PREMISE, "THREESOURCES": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "UNDERDETERMINATION": PREMISE,
    "BESTEXPLANATION": PREMISE,
    "NOPROCESSALONE": PREMISE,
    "EVIDENCENOTRUST": ("premise", "Follows from evidentialism only if trust counts as a belief (lean/Reasons.lean: Evidentialism shows the step given that premise); entitlement views say this trust is acceptance, not belief."),
    # classical and non-classical logic
    "LEM": PREMISE, "EXPLOSION": PREMISE,
    "LIARCONTRADICTION": ("proven", "The liar derivation; a candidate for a Lean proof."),
    "NOTRIVIALITY": ("proven", "Explosion with a true contradiction makes every statement true."),
    "SORITESLEM": ("proven", "The classical sorites derivation; a candidate for a Lean proof."),
    "EXCEPTIONALISM": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "REVISABLELOGIC": ("proven", "Laws of logic are statements, so universal revisability covers them."),
    # foundations of mathematics
    "FORMALISMNOTRUTH": ("proven", "Literal truth is truth at face value, which needs something the statement is about; statements about nothing are not literally true."),
    "LOGICISM": PREMISE, "LOGICINFINITY": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "LOGICNOEXISTENCE": PREMISE,
    "FORMALISM": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "LOGICNOTGAME": ("premise", "Needs that what follows from laws of logic is literally true (lean/Logic.lean: Math proves the step given that); a formalist about logic itself denies it."),
    "INTUITIONISM": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "INTUITIONISTLEM": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "SETFOUNDATION": PREMISE, "WHICHSETS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "STRUCTURALISM": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "LOGICNOTSTRUCT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "NOFACT": PREMISE,
    # metaphilosophy
    "PHILAPRIORI": ("proven", "What holds of some philosophical knowledge holds of some knowledge."),
    "NATMETHOD": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "METHODNATURALISM": PREMISE, "NATURALEMPIRICAL": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "INTUITIONEVIDENCE": PREMISE,
    "INTUITIONAPRIORI": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "VARIATION": PREMISE, "VARIATIONDEFEATS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # teletransportation and mind uploading
    "REPLICACONTINUOUS": PREMISE,
    "TELEPSYCH": ("proven", "An instance of the psychological criterion."),
    "DUPLICATION": PREMISE, "ANIMALTELE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "UPLOADCONSCIOUS": PREMISE, "UPLOADPSYCH": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "UPLOADTELE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "GRADUAL": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "SAMEEND": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "ANIMALUPLOAD": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "EMULATIONDIGITAL": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # the hard problem and zombies
    "PHENOMENALCONCEPTS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "MASTERARGUMENT": PREMISE,
    "STRUCTURE": PREMISE, "GAPARGUMENT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "CONCEIVEPOSSIBLE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "NOINTRINSICNATURES": PREMISE,
    "METAPROBLEM": PREMISE, "DEBUNKING": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NOREASONNOQ": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # ontological arguments
    "GREATESTIDEA": PREMISE, "REALPREDICATE": PREMISE, "ANSELM": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "ISLANDPARODY": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "NOISLAND": PREMISE, "POSSIBLEGREAT": PREMISE,
    "MODALONTOLOGICAL": ("proven", "Valid in S5 if maximal greatness includes existing necessarily; a candidate for a Lean proof."),
    "POSSIBLENOGREAT": PREMISE,
    "GREATISGOD": ("proven", "Maximal greatness includes omnipotence, omniscience and perfect goodness."),
    "MODALSYMMETRY": ("proven", "Valid in S5 if maximal greatness includes existing necessarily."),
    # moral argument
    "MORALFACTS": PREMISE, "MORALGROUND": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NOBRUTEMORALS": PREMISE,
    # necessary connection
    "CAUSALNECESSITY": PREMISE, "KNOWABLENECESSITY": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "KNOWNEEDSIDEA": ("proven", "Knowing that something holds needs a concept of it."),
    "COPYPRINCIPLE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NOIMPRESSION": PREMISE, "NECESSITYGOVERNS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "NECESSITYINDUCTION": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # interlevel metaphysics
    "IDENTITYMIND": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "ONERELATION": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "SUPERVENIENCEWEAK": PREMISE, "MULTIPLEREALIZATION": PREMISE,
    "IDENTITYREDUCES": ("premise", "Holds only if realization runs between levels by definition (lean/Experience.lean: Levels proves it given that); a disjunctive lower-level property is a counterexample otherwise."),
    "REALIZATIONROLES": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NONFUNCTIONAL": PREMISE, "GROUNDINGIDLE": PREMISE,
    # which beings are conscious
    "PROGRAMDIGITAL": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "CORTEXEXCLUDES": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "HIGHERORDERTHOUGHT": PREMISE, "HOTEXCLUDES": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "NEWBORNS": PREMISE, "CATS": PREMISE,
    "SMALLBRAINS": PREMISE, "SMALLNOTCONSCIOUS": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "INSECTS": PREMISE, "PLANTS": PREMISE, "NERVOUSSYSTEM": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "AISPEECH": PREMISE, "AIINDICATORS": PREMISE,
    # practical reason
    "GUIDINGTHEORY": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "INSTRUMENTALISM": PREMISE, "AMORALIST": PREMISE,
    "NOCATEGORICAL": ("proven", "Follows from instrumentalism by the meaning of 'every'."),
    "CONSTITUTIVISM": PREMISE, "CONSTITUTIVECATEGORICAL": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "SHMAGENCY": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "KANTGUIDE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "PRACTICALWISDOM": PREMISE, "WISDOMCATEGORICAL": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "UNCODIFIABLE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "PROCEDURENEEDED": PREMISE,
    # free speech
    "BANHATE": PREMISE, "HATEHARMS": PREMISE, "OFFENCEONLY": PREMISE, "HARMPRINCIPLE": PREMISE,
    "HARMONLY": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "MARKETPLACE": PREMISE,
    "MOREHATE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "MISUSE": PREMISE,
    "MISUSEBAN": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "PLATFORMRULES": PREMISE, "PUBLICSQUARE": PREMISE,
    "SQUARERULE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # assisted dying
    "LEGALDYING": PREMISE, "OWNLIFE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "PRESSURE": PREMISE,
    "PRESSUREBAN": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "SANCTITY": PREMISE,
    "SANCTITYLAW": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "MERCY": PREMISE,
    "MERCYLAW": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "EQUIVALENCE": PREMISE,
    "ACTIVEPASSIVE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "EQUIVALENCEDDA": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # drug laws
    "PUNISHUSE": PREMISE, "DRUGLIBERTY": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "ADDICTION": PREMISE, "MAINLYUSER": PREMISE,
    "ADDICTIONBAN": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "PROHIBITIONCOSTS": PREMISE,
    "COSTSLAW": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "ALCOHOLLEGAL": PREMISE,
    "ALCOHOLPARITY": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "OWNBODY": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    # immigration
    "RIGHTTOEXCLUDE": PREMISE, "MOVEWITHIN": PREMISE, "CANTILEVER": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "BIRTHLUCK": PREMISE, "BIRTHRIGHT": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "SELFDETERMINATION": PREMISE,
    "SELFDETEXCLUDE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."), "CITIZENSFIRST": PREMISE, "WAGES": PREMISE,
    "WAGEBRIDGE": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
    "OWNLABOUR": ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open."),
}

# Everyday debates (lean/AuditCivic.lean): every bridge is independent there.
OPEN = ("independent", "Lean builds a model where it holds and one where it fails: the definitions leave it open.")
ATOM_STATUS.update({
    # war and pacifism
    "Wp": ("normative", "A statement that war is sometimes permissible."),
    "Ki": ("normative", "A statement about when killing in self-defence is permissible."),
    "Wv": ("empirical", "Whether every war kills civilians is a question for history."),
    "Ls": ("empirical", "Whether peaceful means always remain is a question about real conflicts."),
    "Vh": ("normative", "A statement that rescue by war is sometimes permissible."),
    "Xb": ("normative", "A statement that deliberately killing civilians is sometimes permissible."),
    # giving to the distant poor
    "Qk": ("normative", "A verdict on a case: the drowning child."),
    "Yw": ("empirical", "Whether the best aid charities save lives cheaply is a question for trials and economics."),
    "Yn": ("normative", "A statement that distance makes no moral difference."),
    "Yg": ("normative", "A statement of a duty to give."),
    "Yh": ("empirical", "Whether global rules cause poverty is a question for economics and history."),
    "Ym": ("normative", "A statement about where to give."),
    # guns and self-defence
    "Ur": ("normative", "A statement of a right to own a gun."),
    "Uh": ("empirical", "Whether armed citizens deter tyranny is a question for history and politics."),
    "Uy": ("empirical", "Whether more guns bring more deaths is a question for criminology and public health."),
    "Ui": ("normative", "A statement that a ban on guns is permissible."),
    "Uf": ("normative", "A statement that licensing guns is permissible."),
    # affirmative action
    "Va": ("normative", "A statement that weighing race in admissions or hiring is sometimes permissible."),
    "Vq": ("normative", "A statement about desert."),
    "Vw": ("empirical", "Whether past injustice still holds groups back is a question for history and social science."),
    "Vk": ("thesis", "A thesis about what equal opportunity is."),
    "Vb": ("empirical", "Whether weighing race helps those it favours is a question for social science (the mismatch debate)."),
    "Vm": ("empirical", "Whether diversity benefits everyone in a group is a question for social science."),
    # minimum wage
    "Mf": ("normative", "A statement of what the government ought to do about the minimum wage."),
    "Yy": ("normative", "A statement of what people who work ought to have."),
    "Ll": ("empirical", "Whether a living-wage minimum would lift many families out of poverty is a question for economics."),
    "Jo": ("empirical", "Whether a living-wage minimum would cost many jobs is a question for economics."),
    # wealth tax
    "Wu": ("normative", "A statement of what the government ought to tax."),
    "Xv": ("empirical", "Whether great wealth buys political power is a question for political science."),
    "Zv": ("empirical", "Whether the part of wealth that the very rich own keeps growing is a question for economics."),
    "Zr": ("empirical", "Whether a wealth tax would raise little money is a question for economics."),
    "Zn": ("normative", "A statement that taxed money ought not be taxed again."),
    "Xf": ("empirical", "Whether great wealth comes mostly from taxed income is a question for economics."),
    # universal basic income
    "Uo": ("normative", "A statement of what the government ought to pay."),
    "Yr": ("normative", "A statement of what everyone ought to have."),
    "Al": ("empirical", "Whether machines will leave many people unable to earn a living is a question for economics."),
    "Jt": ("empirical", "Whether a basic income would lead many people to stop working is a question for economics."),
    "Eb": ("normative", "A statement of a duty to contribute."),
    "Kz": ("empirical", "Whether a country could afford a basic income is a question for economics."),
    # free trade and protection
    "Zz": ("normative", "A statement of what a country ought to do about foreign competition."),
    "Jy": ("empirical", "Whether imports cost many workers their jobs for good is a question for economics."),
    "En": ("empirical", "Whether new industries need protection to grow strong is a question for economics and history."),
    "Oz": ("empirical", "Whether free trade makes each country that takes part richer is a question for economics."),
    "Zj": ("normative", "A statement of a right to buy from abroad."),
})
AXIOM_KIND.update({
    # war and pacifism
    "WARPERMISSIBLE": PREMISE, "SELFDEFENCE": PREMISE, "DOMESTICANALOGY": OPEN, "CIVILIANS": PREMISE,
    "NOCOLLATERAL": OPEN, "LASTRESORT": OPEN, "PEACEFULMEANS": PREMISE, "RESCUEWAR": OPEN,
    "NONINTERVENTION": PREMISE, "NONCOMBATANT": PREMISE, "LESSEREVIL": OPEN, "WARMEANS": OPEN,
    # giving to the distant poor
    "POND": PREMISE, "AIDWORKS": PREMISE, "IMPARTIAL": PREMISE, "NODISTANCE": OPEN, "CHARITY": PREMISE,
    "ITERATE": OPEN, "HARMPOOR": PREMISE, "RECTIFY": OPEN, "EFFECTIVE": OPEN, "PERSONALCAUSE": PREMISE,
    # guns and self-defence
    "MEANSRIGHT": OPEN, "TYRANNY": PREMISE, "TYRANNYRIGHT": OPEN, "MOREGUNS": PREMISE, "SAFETYBAN": OPEN,
    "RIGHTBARSBAN": OPEN, "MONOPOLY": PREMISE, "LICENSING": PREMISE, "NOLICENCE": OPEN,
    # affirmative action
    "COLOURBLIND": PREMISE, "BESTQUALIFIED": PREMISE, "MERITBAR": OPEN, "QUALBASES": OPEN, "PASTWRONGS": PREMISE,
    "COMPENSATE": OPEN, "EQUALCHANCES": PREMISE, "RACEHELPS": PREMISE, "LEVELFIELD": OPEN, "DIVERSITY": PREMISE,
    "DIVERSEPERMIT": OPEN, "RACECATEGORIES": OPEN,
    # minimum wage
    "LIVINGWAGE": PREMISE, "DECENTPAY": PREMISE, "LIFTPOVERTY": PREMISE, "DECENTPAYLAW": OPEN,
    "JOBLOSS": PREMISE, "JOBLOSSBAR": OPEN, "OWNWAGE": OPEN,
    # wealth tax
    "WEALTHTAX": PREMISE, "WEALTHPOWER": PREMISE, "POWERTAX": OPEN, "GROWINGSHARE": PREMISE,
    "GROWINGTAX": OPEN, "FLIGHT": PREMISE, "FLIGHTBAR": OPEN, "NODOUBLETAX": PREMISE,
    "TAXEDBEFORE": PREMISE, "DOUBLETAXBAR": OPEN, "OWNWEALTH": OPEN,
    # universal basic income
    "UNIVERSALINCOME": PREMISE, "REALFREEDOM": PREMISE, "FREEDOMINCOME": OPEN, "AUTOMATION": PREMISE,
    "AUTOMATIONINCOME": OPEN, "STOPWORK": PREMISE, "STOPWORKBAR": OPEN, "RECIPROCITY": PREMISE,
    "RECIPROCITYBAR": OPEN, "COST": PREMISE, "COSTBAR": OPEN,
    # free trade and protection
    "PROTECTION": PREMISE, "TRADEJOBS": PREMISE, "JOBSBRIDGE": OPEN, "INFANTINDUSTRY": PREMISE,
    "INFANTBRIDGE": OPEN, "TRADEGAINS": PREMISE, "GAINSBRIDGE": OPEN, "FREEEXCHANGE": PREMISE,
    "EXCHANGEBRIDGE": OPEN,
})

# Policy debates with disputed facts (lean/AuditPolicy.lean): each fact is its own empirical atom,
# tied to the values only by an if-claim, and every if-claim is independent there.
ATOM_STATUS.update({
    # universal healthcare
    "Ld": ("normative", "A statement of a duty of the government to pay for a decent minimum of healthcare for everyone."),
    "Ly": ("normative", "A statement of a right to healthcare."),
    "Oe": ("normative", "A statement about what justice needs: fair equality of opportunity."),
    "Yz": ("empirical", "Whether government-paid systems give as good health at a lower cost is a question for health economics."),
    "Wx": ("empirical", "Whether government-paid systems make patients wait longer and give less access to new drugs is a question for health economics."),
    # climate policy
    "Zk": ("normative", "A statement of a duty to cut emissions quickly at a large cost now."),
    "Yl": ("normative", "A statement that later harms count as much as harms now: no pure time discount."),
    "Zo": ("empirical", "How great the harm of slow cuts will be, against the cost of quick cuts, is a question for climate science and economics."),
    "Yd": ("empirical", "Whether people in 2100 will be much richer is a question for economic forecasts."),
    "Zw": ("normative", "A statement about who ought to pay: ability to pay."),
    "Yt": ("normative", "A statement of a duty of rich countries to pay most of the cost."),
    "Zs": ("normative", "A statement about who ought to pay: polluter pays."),
    "Ei": ("empirical", "Which countries caused most past emissions is a question for the historical record."),
    # surveillance and privacy
    "Jj": ("normative", "A statement that collecting everyone's records is permissible."),
    "Jz": ("normative", "A statement of a right to privacy."),
    "Jp": ("empirical", "Whether collecting everyone's records prevents many attacks is a question for the record of such programmes."),
    "Ju": ("normative", "A statement about whether being recorded is a loss in itself."),
    "Xq": ("empirical", "Whether such records will be misused is a question for history and for how governments behave."),
    # policing and prisons
    "Qt": ("normative", "A statement about what the main aim of prison ought to be."),
    "Vc": ("empirical", "Which kind of prison prevents more crime is a question for criminology."),
    "At": ("normative", "A statement that governments ought to move money from the police to social services."),
    "Eu": ("empirical", "Whether social services prevent more violent crime than the same money given to the police is a question for criminology."),
    "My": ("empirical", "Whether more police lead to less violent crime is a question for criminology."),
    # inheritance tax
    "Zt": ("normative", "A statement of what the government ought to tax."),
    "Yi": ("empirical", "Whether large inheritances widen the differences in wealth between families is a question for economics."),
    "Zx": ("empirical", "Whether a high tax on large inheritances would make the rich save and invest much less is a question for economics."),
    "Xs": ("normative", "A statement that taxed wealth ought not be taxed again at death."),
    "Xx": ("empirical", "Whether most of the wealth passed on in large inheritances was already taxed as income is a question for economics."),
    # billionaires and desert
    "Az": ("normative", "A statement of what some people deserve."),
    "Zl": ("empirical", "How most billion-dollar fortunes were gained is a question for economics."),
    "Le": ("empirical", "How much of a billionaire's wealth comes from luck is a question for economics."),
    "Lz": ("normative", "A statement of what no one deserves."),
    "Ej": ("normative", "A statement of what people deserve reward for."),
    # rent control and housing
    "Qn": ("normative", "A statement of what the government ought to do about rents."),
    "Yo": ("normative", "A statement of a right to a home."),
    "Yv": ("empirical", "Whether rent control lets many tenants remain in their homes is a question for economics."),
    "Zp": ("empirical", "Whether rent control leads landlords to offer less housing for rent is a question for economics."),
    "Qu": ("empirical", "Whether rents are high mainly because land-use rules stop building is a question for economics."),
    # automation and jobs
    "Jq": ("normative", "A statement of what the government ought to do about machines that replace workers."),
    "Wj": ("normative", "A statement of what everyone able to work ought to have."),
    "Jv": ("normative", "A statement of what workers who lose their jobs to machines are owed."),
    "Jl": ("empirical", "How much workers who lose their jobs to machines lose, and for how long, is a question for economics."),
    "Wy": ("empirical", "Whether machines that replace workers make a country richer as a whole is a question for economics."),
    "Kn": ("normative", "A statement that there is no right to keep a job."),
})
AXIOM_KIND.update({
    # universal healthcare
    "PUBLICHEALTH": PREMISE, "HEALTHRIGHT": PREMISE, "RIGHTTAXES": OPEN, "FAIROPPORTUNITY": PREMISE,
    "OPPORTUNITYCARE": OPEN, "TAXCARE": OPEN, "PUBLICCHEAPER": PREMISE, "CHEAPERDUTY": OPEN,
    "PUBLICWAITS": PREMISE, "WAITSDUTY": OPEN,
    # climate policy
    "CUTBY2050": PREMISE, "NODISCOUNT": PREMISE, "GREATHARM": PREMISE, "FUTUREDUTY": OPEN,
    "RICHERLATER": PREMISE, "ABILITYTOPAY": PREMISE, "RICHERPAY": OPEN, "EACHOWN": PREMISE,
    "POLLUTERPAYS": PREMISE, "PASTEMISSIONS": PREMISE, "POLLUTERRICH": OPEN, "ABILITYRICH": OPEN,
    # surveillance and privacy
    "BULKRECORDS": PREMISE, "PRIVACYRIGHT": PREMISE, "PRIVACYBARS": OPEN, "PREVENTSATTACKS": PREMISE,
    "PREVENTPERMITS": OPEN, "NOTHINGTOHIDE": PREMISE, "HIDENORIGHT": OPEN, "MISUSERECORDS": PREMISE,
    "MISUSEWRONG": OPEN,
    # policing and prisons
    "REHABILITATE": PREMISE, "RETRIBUTION": PREMISE, "RETRIBUTIONAIM": OPEN, "HARSHWORKS": PREMISE,
    "DETERAIM": OPEN, "DEFUND": PREMISE, "SERVICESPREVENT": PREMISE, "SERVICESMOVE": OPEN,
    "MOREPOLICE": PREMISE, "POLICEKEEP": OPEN,
    # inheritance tax
    "INHERITANCETAX": PREMISE, "DYNASTICWEALTH": PREMISE, "OPPORTUNITYTAX": OPEN, "BEQUESTFREE": OPEN,
    "LESSSAVING": PREMISE, "SAVINGBAR": OPEN, "NODEATHTAX": PREMISE, "TAXEDINLIFE": PREMISE,
    "DEATHTAXBAR": OPEN,
    # billionaires and desert
    "BILLIONDESERVED": PREMISE, "BUILTFORTUNES": PREMISE, "EARNEDFORTUNE": OPEN, "LUCKYFORTUNES": PREMISE,
    "LUCKUNDESERVED": PREMISE, "LUCKBAR": OPEN, "EFFORTDESERT": PREMISE, "EFFORTBAR": OPEN,
    # rent control and housing
    "RENTCONTROL": PREMISE, "HOUSINGRIGHT": PREMISE, "TENANTSREMAIN": PREMISE, "SECUREHOME": OPEN,
    "LESSHOUSING": PREMISE, "HOUSINGBAR": OPEN, "LETTINGFREE": OPEN, "TOOFEWHOMES": PREMISE,
    "BUILDINSTEAD": OPEN,
    # automation and jobs
    "SLOWMACHINES": PREMISE, "RIGHTTOWORK": PREMISE, "WORKSLOW": OPEN, "DISPLACEDOWED": PREMISE,
    "LASTINGLOSS": PREMISE, "OWEDSLOW": OPEN, "MACHINEGAINS": PREMISE, "GAINSNOSLOW": OPEN,
    "NOJOBRIGHT": PREMISE, "JOBRIGHTBAR": OPEN,
})

# Price gouging, experts or voters, compulsory voting, nationalism and globalism
# (lean/AuditPolity.lean): each fact is its own empirical atom, tied to the values only by an
# if-claim, and every if-claim is independent there.
ATOM_STATUS.update({
    # price gouging
    "Xd": ("normative", "A statement that the government ought to ban price gouging."),
    "Xu": ("normative", "A statement that raising the prices of necessities far in an emergency is wrong."),
    "Yq": ("empirical", "Whether a ban on price gouging leads to worse shortages is a question for economics."),
    "Ek": ("empirical", "Whether high prices in an emergency bring in more necessities or mostly move them to those who can pay most is a question for economics."),
    "Lh": ("normative", "A statement about who ought to get necessities in an emergency."),
    "Zi": ("normative", "A statement comparing the wrong of selling at a high price with the wrong of not selling."),
    # experts or voters
    "Me": ("normative", "A statement about who ought to have the final choice on political questions."),
    "Ky": ("normative", "A statement of a right: the competence principle."),
    "Jx": ("empirical", "How much voters know, and whether it is enough to judge policies by their own aims, is a question for political science."),
    "Np": ("empirical", "Whether those who know most would choose better policies than all citizens voting equally is a question for political science and economics."),
    "Op": ("normative", "A statement about what gives a way of sharing political power its value."),
    "Oy": ("normative", "A statement about what treating citizens as equals needs."),
    "Qo": ("empirical", "Whom a test of political knowledge would favour, and how they would choose, is a question for political science."),
    # compulsory voting
    "Be": ("normative", "A statement that fining citizens who do not vote is permissible."),
    "Wl": ("normative", "A statement of a moral duty to vote."),
    "Yj": ("empirical", "Whether compulsory voting changes policies in favour of poor citizens is a question for political science."),
    "Xy": ("empirical", "Whether those who vote only when fined know less about politics is a question for political science."),
    # nationalism and globalism
    "Zm": ("normative", "A statement that each country ought to keep the final say over its laws."),
    "Zq": ("empirical", "Whether people help and trust one another mainly when they share a national identity is a question for social science."),
    "Zu": ("empirical", "Whether some great dangers can be overcome only by a supranational body is a question for international politics."),
    "Zy": ("normative", "A statement that every person has equal moral worth: moral cosmopolitanism."),
    "Eaa": ("normative", "A statement about the rights of a people."),
})
AXIOM_KIND.update({
    # price gouging
    "GOUGINGBAN": PREMISE, "GOUGINGWRONG": PREMISE, "WRONGBAN": OPEN, "SHORTAGES": PREMISE,
    "SHORTAGEBAR": OPEN, "FEWMORE": PREMISE, "NEEDFIRST": PREMISE, "NEEDBAN": OPEN,
    "FREEPRICE": OPEN, "NONWORSE": PREMISE, "NONWORSEBAR": OPEN,
    # experts or voters
    "EPISTOCRACY": PREMISE, "COMPETENCE": PREMISE, "IGNORANCE": PREMISE, "COMPETENCERULE": OPEN,
    "BETTERPOLICY": PREMISE, "RESULTSONLY": PREMISE, "RESULTSRULE": OPEN, "EQUALSAY": PREMISE,
    "EQUALSAYBAR": OPEN, "DEMOGRAPHIC": PREMISE, "DEMOGRAPHICBAR": OPEN,
    # compulsory voting
    "COMPULSORYVOTING": PREMISE, "DUTYTOVOTE": PREMISE, "ENFORCEDUTY": OPEN, "TURNOUTPOLICY": PREMISE,
    "EQUALTURNOUT": OPEN, "NOHARMVOTE": OPEN, "KNOWLESS": PREMISE, "COMPETENCEBAR": OPEN,
    # nationalism and globalism
    "SOVEREIGNTY": PREMISE, "SELFGOVERNMENT": PREMISE, "SELFRULE": OPEN, "SOLIDARITY": PREMISE, "SOLIDARITYRULE": OPEN,
    "GLOBALDANGERS": PREMISE, "GLOBALRULE": OPEN, "ATTACHMENTDUTY": OPEN, "EQUALWORTH": PREMISE,
    "EQUALWORTHBAR": OPEN,
})

# Civil disobedience, political violence and protest, term and age limits, reparations
# (lean/AuditCivil.lean): each fact is its own empirical atom, tied to the values only by an
# if-claim, and every if-claim is independent there.
ATOM_STATUS.update({
    # civil disobedience
    "Qw": ("normative", "A statement that breaking a law in protest is sometimes morally permissible."),
    "Ff": ("normative", "A statement of a moral duty to obey every law of a democracy."),
    "If": ("normative", "A statement that a seriously unjust law gives no duty to obey it."),
    "Jm": ("empirical", "Whether lawbreaking in protest ended injustices sooner than lawful means alone would have is a question for history and political science."),
    "No": ("empirical", "Whether lawbreaking in protest spreads disrespect for the law is a question for social science."),
    "Oh": ("normative", "A statement that secret or evasive lawbreaking is sometimes morally permissible."),
    # political violence and protest
    "Or": ("normative", "A statement that violence against people in protest is sometimes morally permissible."),
    "Ql": ("normative", "A statement that damaging what others own in protest is sometimes morally permissible."),
    "Qz": ("empirical", "Whether violent protest turns public opinion against its cause is a question for political science."),
    "Um": ("empirical", "Whether violent protest has won changes that peaceful protest had not is a question for history and political science."),
    # term and age limits
    "Vu": ("normative", "A statement that the law ought to limit the terms of a president or prime minister."),
    "Vy": ("normative", "A statement that the law ought to set an upper age limit for a president or prime minister."),
    "Xz": ("empirical", "Whether leaders with no term limit use their power to stay in office is a question for political science."),
    "Yx": ("empirical", "Whether most people over seventy-five decline enough with age to lead a government less well is a question for psychology and political science."),
    "Baa": ("empirical", "Whether term limits make government worse is a question for political science."),
    "Bab": ("normative", "A statement about who ought to judge whether a candidate is fit to lead."),
    # reparations
    "Bac": ("normative", "A statement that reparations are owed for slavery and colonial rule."),
    "Bad": ("normative", "A statement that a government owes repair for its country's past wrongs."),
    "Bae": ("normative", "A statement that no person owes repair for a wrong done before they were born."),
    "Baf": ("empirical", "Whether much of the wealth of rich countries comes from slavery or colonial rule is a question for economic history."),
    "Bag": ("empirical", "Whether help by present need would repair any lasting harm as well as reparations is a question for economics and social science."),
})
AXIOM_KIND.update({
    # civil disobedience
    "DISOBEDIENCE": PREMISE, "DUTYTOOBEY": OPEN, "OBEYBAR": OPEN, "OBEYAUTHORITY": OPEN,
    "UNJUSTLAW": PREMISE, "UNJUSTBREAK": OPEN, "PROTESTWORKS": PREMISE, "WORKSPERMIT": OPEN,
    "LAWLESSNESS": PREMISE, "LAWLESSBAR": OPEN, "FIDELITYTOLAW": PREMISE, "UNJUSTCOVERT": OPEN,
    # political violence and protest
    "PROTESTVIOLENCE": PREMISE, "PROPERTYDAMAGE": PREMISE, "PROPERTYVIOLENCE": OPEN,
    "DEFENCEPROTEST": OPEN, "EQUALNOVIOLENCE": OPEN, "BACKLASH": PREMISE, "BACKLASHBAR": OPEN,
    "CONCESSIONS": PREMISE, "WINSPERMIT": OPEN,
    # term and age limits
    "TERMLIMITS": PREMISE, "AGELIMIT": PREMISE, "ENTRENCH": PREMISE, "ENTRENCHLIMIT": OPEN,
    "AGEDECLINE": PREMISE, "DECLINELIMIT": OPEN, "LEADEREXPERIENCE": PREMISE, "EXPERIENCEBAR": OPEN,
    "VOTERSJUDGE": PREMISE, "VOTERSTERMBAR": OPEN, "VOTERSAGEBAR": OPEN,
    # reparations
    "REPARATIONS": PREMISE, "LASTINGREPAIR": OPEN, "STATEDEBT": PREMISE, "STATEDEBTREPAIR": OPEN,
    "NOINHERITEDGUILT": PREMISE, "TAXPAYERSBAR": OPEN, "ENRICHED": PREMISE, "ENRICHEDREPAY": OPEN,
    "NEEDINSTEAD": PREMISE, "NEEDBAR": OPEN,
})
# School choice, theology in public life, social media and children, marriage and family policy,
# cancel culture (lean/AuditSociety.lean): each fact is its own empirical atom, tied to the values
# only by an if-claim, and every if-claim is independent there.
ATOM_STATUS.update({
    # shared
    "Vj": ("normative", "A statement of a right of parents."),
    "He": ("normative", "A statement of what the government ought to favour: state neutrality."),
    # school choice and elite schools
    "Nu": ("normative", "A statement that the government ought to give parents school vouchers."),
    "Jh": ("empirical", "Whether pupils who use vouchers learn more is a question for the economics of education."),
    "Jr": ("empirical", "Whether vouchers sort pupils between private and public schools is a question for the economics of education."),
    "Oq": ("normative", "A statement that allowing private and selective schools is permissible."),
    "Ou": ("empirical", "Whether private and selective schools give better chances than equal ability gets elsewhere is a question for social science."),
    # theology in public life
    "Qq": ("normative", "A statement that supporting laws for theological reasons alone is permissible."),
    "Qy": ("normative", "A statement of what reasons laws ought to rest on: public reason."),
    "Tn": ("normative", "A statement that a demand wrongs believers: the integrity objection."),
    "Vx": ("normative", "A statement that an established church is permissible."),
    "Xw": ("normative", "A statement that the government ought to fund faith schools."),
    # social media and children
    "Yk": ("normative", "A statement that the government ought to set an age limit for social media."),
    "Zd": ("empirical", "Whether social media is one of the main causes of the rise in teenage anxiety and depression is a question for psychology."),
    "Caa": ("normative", "A statement of a duty of the government to protect children."),
    "Cab": ("empirical", "Whether parents alone can keep their children off social media without cutting them off from friends is a question for social science."),
    "Cac": ("empirical", "Whether an age limit can be enforced without checking every user's age is a question for technology."),
    "Cad": ("normative", "A statement of a right of children."),
    # marriage and family policy
    "Cae": ("normative", "A statement that the government ought to give married couples advantages."),
    "Caf": ("empirical", "Whether marriage itself, and not only who marries, keeps parents together is a question for social science."),
    "Cag": ("empirical", "Whether tax and benefit advantages change who marries is a question for economics."),
    "Cah": ("normative", "A statement that the government ought to pay a universal child benefit."),
    "Cai": ("normative", "A statement of who ought to carry the cost of raising children."),
    # cancel culture and accountability
    "Cak": ("normative", "A statement that pressing for someone to be fired for lawful views is sometimes permissible."),
    "Cal": ("normative", "A statement of a freedom: freedom of association."),
    "Cam": ("empirical", "Whether fear of losing one's job or friends keeps many people silent is a question for social science."),
    "Can": ("normative", "A statement that the law ought to protect workers' lawful political views."),
    "Cao": ("normative", "A statement that no job ought to depend on lawful political views."),
})
AXIOM_KIND.update({
    # school choice and elite schools
    "VOUCHERS": PREMISE, "PARENTSRIGHT": PREMISE, "CHOICEVOUCHER": OPEN, "VOUCHERGAINS": PREMISE,
    "GAINSVOUCHER": OPEN, "SORTING": PREMISE, "SORTINGBAR": OPEN, "PRIVATESCHOOLS": PREMISE,
    "ELITEEDGE": PREMISE, "EDGEBAR": OPEN, "PARENTSELITE": OPEN,
    # theology in public life
    "THEOLOGYLAWS": PREMISE, "PUBLICREASON": PREMISE, "PUBLICBAR": OPEN, "INTEGRITY": PREMISE,
    "INTEGRITYLAW": OPEN, "NEUTRALITY": PREMISE, "ESTABLISHMENT": PREMISE, "NEUTRALBAR": OPEN,
    "FAITHSCHOOLS": PREMISE, "PARENTSFAITH": OPEN, "NEUTRALSCHOOLS": OPEN,
    # social media and children
    "ACCOUNTAGE": PREMISE, "MEDIAHARM": PREMISE, "CHILDPROTECT": PREMISE, "PROTECTLIMIT": OPEN,
    "PARENTSCAN": PREMISE, "PARENTSBAR": OPEN, "AGECHECKS": PREMISE, "AGECHECKBAR": OPEN,
    "CHILDVOICE": PREMISE, "VOICEBAR": OPEN,
    # marriage and family policy
    "MARRIAGEPREMIUM": PREMISE, "MARRIAGECAUSE": PREMISE, "MARRIAGEBRIDGE": OPEN,
    "NEUTRALMARRIAGE": OPEN, "SMALLEFFECT": PREMISE, "SMALLBAR": OPEN, "CHILDBENEFIT": PREMISE,
    "SHAREDCOST": PREMISE, "SHAREDBRIDGE": OPEN, "RECIPROCITYCHILD": OPEN,
    # cancel culture and accountability
    "PRESSFIRING": PREMISE, "HARMPRESS": OPEN, "ASSOCIATION": PREMISE, "ASSOCIATIONPRESS": OPEN,
    "SELFCENSOR": PREMISE, "CHILLBAR": OPEN, "JOBPROTECT": PREMISE, "ASSOCIATIONBAR": OPEN,
    "LIVELIHOOD": OPEN, "LIVELIHOODLAW": OPEN,
})


def all_axioms():
    """Every axiom by id: joint clusters plus hub axioms."""
    found = {a.id: a for c in joint.CLUSTERS for a in c.AXIOMS}
    found.setdefault(hub.NATONLY.id, hub.NATONLY)
    return found


def lean_defines(file, name):
    """True if the Lean file has `def name`, directly or inside its namespace."""
    path = HERE / file
    if not path.exists():
        return False
    text = path.read_text()
    if re.search(rf"\bdef {re.escape(name)}\b", text):
        return True
    if "." not in name:
        return False
    space, base = name.rsplit(".", 1)
    block = re.search(rf"namespace {re.escape(space)}\n(.*?)\nend {re.escape(space)}", text, re.S)
    return bool(block and re.search(rf"\bdef {re.escape(base)}\b", block.group(1)))


def atom_problems():
    problems = [f"atom {a} has no status" for a in ATOMS if a not in ATOM_STATUS]
    problems += [f"status for unknown atom {a}" for a in ATOM_STATUS if a not in ATOMS]
    for atom, (status, detail) in ATOM_STATUS.items():
        if status not in {"defined", "posit", "normative", "empirical", "thesis"}:
            problems.append(f"atom {atom}: unknown status {status}")
        elif status == "defined" and not lean_defines(*detail.split(": ")):
            problems.append(f"atom {atom}: no Lean definition {detail}")
    return problems


def axiom_problems():
    axioms = all_axioms()
    problems = [f"axiom {i} has no kind" for i in axioms if i not in AXIOM_KIND]
    problems += [f"kind for unknown axiom {i}" for i in AXIOM_KIND if i not in axioms]
    for i, (kind, _) in AXIOM_KIND.items():
        if i not in axioms:
            continue
        if kind not in {"proven", "consistent", "independent", "definitional", "premise"}:
            problems.append(f"axiom {i}: unknown kind {kind}")
        elif (kind in ("proven", "consistent", "independent")) != bool(axioms[i].proof):
            problems.append(f"axiom {i}: kind {kind} does not match its proof field")
    return problems


def problems():
    """Missing or extra entries, proof mismatches, and broken Lean pointers."""
    return atom_problems() + axiom_problems()


def report():
    print(f"ATOMS ({len(ATOM_STATUS)})")
    for status, n in Counter(s for s, _ in ATOM_STATUS.values()).most_common():
        print(f"  {status:12} {n}")
    print("\nDEFINED ATOMS")
    for atom, (status, detail) in ATOM_STATUS.items():
        if status == "defined":
            print(f"  {atom:3} {detail}")
    print(f"\nAXIOMS ({len(AXIOM_KIND)})")
    for kind, n in Counter(k for k, _ in AXIOM_KIND.values()).most_common():
        print(f"  {kind:12} {n}")
    print("\nDEFINITIONAL AXIOMS (candidates for Lean proofs)")
    for i, (kind, note) in AXIOM_KIND.items():
        if kind == "definitional":
            print(f"  {i:18} {note}")
    found = problems()
    print(f"\nPROBLEMS ({len(found)})")
    for p in found:
        print(f"  {p}")


if __name__ == "__main__":
    report()
