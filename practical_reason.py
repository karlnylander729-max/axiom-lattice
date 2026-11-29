"""Practical reason cluster: Humean, Kantian or Aristotelian? Three accounts
of where the authority of practical reason comes from: desire
(instrumentalism), the nature of acting (constitutivism), or the good
human life as practical wisdom sees it. The Humean meets the amoralist,
who then has no reason to be moral; the Kantian meets the shmagency
objection; the Aristotelian meets the guidance objection, since practical
wisdom cannot be put into rules for the unwise.

Shares atom Ag with virtue.py (GUIDANCE, about theories of right acts):
a theory that guides the unwise gives practical reason a procedure
that any agent can follow. Moral motivation (the Humean theory of motivation) is
in metaethics.py; this cluster is about reasons, not motivation. Run: uv run practical_reason.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster


ATOMS = atoms("Hm", "Am", "Kv", "Ku", "Wi", "Qp", "Ag")

AXIOMS = [
    Axiom("INSTRUMENTALISM", "Every reason for acting depends on some desire of the agent.", "Hm",
          lambda w: w["Hm"],
          sources="Hume 1739, 2.3.3; Williams 1981"),
    Axiom("AMORALIST", "Some agents have no desire that being moral would serve.", "Am",
          lambda w: w["Am"],
          sources="Foot 1972"),
    Axiom("NOCATEGORICAL", "If every reason depends on desire and some agents have no desire that "
          "morality serves, not everyone has a reason to be moral.", "Hm ∧ Am → ¬Kv",
          lambda w: not (w["Hm"] and w["Am"]) or not w["Kv"],
          sources="Foot 1972; Williams 1981",
          proof="lean/Reasons.lean: Instrumentalism.NOCATEGORICAL"),
    Axiom("CONSTITUTIVISM", "The principles of practical reason get their authority from being "
          "constitutive of acting: anyone who acts at all is bound by them.", "Ku",
          lambda w: w["Ku"],
          sources="Korsgaard 2009; Velleman 2000"),
    Axiom("CONSTITUTIVECATEGORICAL", "If so, everyone has a reason to be moral, no matter what "
          "they desire, since the moral law is among those principles.", "Ku → Kv",
          lambda w: not w["Ku"] or w["Kv"],
          sources="Korsgaard 2009",
          proof="lean/AuditEthics.lean: EthCore.CONSTITUTIVECATEGORICAL"),
    Axiom("SHMAGENCY", 'Being constitutive of acting gives no reason to be moral: one can ask why one should act at all, rather than only do something like acting.', "Ku → ¬Kv", lambda w: not w["Ku"] or not w["Kv"],
          sources="Enoch 2006",
          proof="lean/AuditEthics.lean: EthCore.SHMAGENCY"),
    Axiom("KANTGUIDE", 'If the principles of practical reason are constitutive of acting, they form a procedure that any agent, wise or not, can follow.', "Ku → Qp", lambda w: not w["Ku"] or w["Qp"],
          sources="Korsgaard 1996; O'Neill 1989",
          proof="lean/AuditEthics.lean: EthCore.KANTGUIDE"),
    Axiom("PRACTICALWISDOM", "Practical reason is practical wisdom: the virtuous person's ability "
          "to see what a good human life calls for in each situation.", "Wi", lambda w: w["Wi"],
          sources="Aristotle, Nicomachean Ethics VI; McDowell 1979; Foot 2001"),
    Axiom("WISDOMCATEGORICAL", 'If practical reason is practical wisdom, everyone has a reason to be moral, no matter what they desire.', "Wi → Kv", lambda w: not w["Wi"] or w["Kv"],
          sources="McDowell 1995; Foot 2001",
          proof="lean/AuditEthics.lean: EthCore.WISDOMCATEGORICAL"),
    Axiom("UNCODIFIABLE", "If so, no rules can guide the unwise to what practical wisdom sees.",
          "Wi → ¬Qp", lambda w: not w["Wi"] or not w["Qp"],
          sources="McDowell 1979",
          proof="lean/AuditEthics.lean: EthCore.UNCODIFIABLE"),
    Axiom("PROCEDURENEEDED", "Practical reason gives a procedure that any agent, wise or not, can "
          "follow: otherwise it could not guide those who most need guidance.", "Qp",
          lambda w: w["Qp"],
          sources="cf. Louden 1984; reply: Hursthouse 1999"),
    Axiom("GUIDINGTHEORY", "If a true theory of right acts can guide the choices of agents who are "
          "not virtuous, practical reason gives a procedure that any agent, wise or not, can "
          "follow.", "Ag → Qp", lambda w: not w["Ag"] or w["Qp"],
          sources="cf. Louden 1984",
          proof="lean/AuditEthics.lean: EthCore.GUIDINGTHEORY"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "INSTRUMENTALISM": "some reasons do not depend on desire",
    "AMORALIST": "everyone has some desire that morality serves",
    "NOCATEGORICAL": "desire-based reasons for everyone to be moral",
    "CONSTITUTIVISM": "the nature of acting is not the source of practical reason",
    "CONSTITUTIVECATEGORICAL": "constitutive principles that leave morality out",
    "SHMAGENCY": "constitutivism: the nature of acting binds every agent to the moral law (Kant "
                 "1785; Korsgaard 2009)",
    "KANTGUIDE": "constitutive principles that need wisdom to apply",
    "PRACTICALWISDOM": "practical reason is not practical wisdom",
    "WISDOMCATEGORICAL": "practical wisdom that gives no reason to the unwise",
    "UNCODIFIABLE": "practical wisdom that rules can capture",
    "PROCEDURENEEDED": "practical wisdom: the wise see what the good life calls for, and no "
                "rule guides the unwise there (McDowell 1979; Foot 2001)",
    "GUIDINGTHEORY": "a guiding theory of right acts, but no procedure of practical reason",
}.items()}
LABELS[frozenset({"CONSTITUTIVISM", "PRACTICALWISDOM"})] = (
    "instrumentalism: every reason depends on desire, so the amoralist has no reason to be moral "
    "(Hume 1739; Williams 1981)")
NAME = namer(LABELS)
# Recognised views, keyed by the axioms they drop; a position joins the cores it is made of.
CORES = {frozenset(k): v for k, v in [
    ({"PRACTICALWISDOM", "SHMAGENCY"}, "constitutivism: the nature of acting binds every agent "
                                       "to the moral law (Kant 1785; Korsgaard 2009)"),
    ({"CONSTITUTIVISM", "PROCEDURENEEDED"}, "practical wisdom: the wise see what the good life "
                                            "calls for, and no rule guides the unwise there "
                                            "(McDowell 1979; Foot 2001)"),
    ({"INSTRUMENTALISM"}, "reasons externalism: some reasons do not depend on desire "
                          "(Nagel 1970; Parfit 2011)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
