"""Metaethics cluster. Shares NATONLY (atom Z) with mind and theology, and
MORALFACTS (atom T) with the moral argument.

Run: uv run metaethics.py
"""
from hub import NATONLY
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("B", "M", "T", "E", "Z")

# The direct realist claim; the moral argument imports it from here.
MORALFACTS = Axiom("MORALFACTS", "Some moral facts hold independently of human attitudes: some "
                   "acts are wrong whatever anyone believes or desires.", "T", lambda w: w["T"],
                   sources="Shafer-Landau 2003; Enoch 2011; Parfit 2011; R. M. Adams 1999; Evans 2013")

AXIOMS = [
    Axiom("COGNIT", "Moral judgments are beliefs (cognitivism).", "B", lambda w: w["B"]),
    Axiom("INTERNAL", "Moral judgments necessarily motivate: no one can sincerely make one and "
          "feel no pull to act on it (strict internalism).", "M",
          lambda w: w["M"]),
    Axiom("BELIEFNOMOTIVE", 'If moral judgments are beliefs, they do not necessarily motivate.', "B → ¬M",
          lambda w: not w["B"] or not w["M"],
          proof="lean/AuditEthics.lean: EthMeta.BELIEFNOMOTIVE"),
    Axiom("MORALKNOW", "We know some moral truths.", "E", lambda w: w["E"]),
    Axiom("KNOWREQ", "Moral knowledge needs moral judgments to be beliefs and some moral facts "
          "to hold independently of human attitudes.", "E → B ∧ T",
          lambda w: not w["E"] or (w["B"] and w["T"]),
          proof="lean/AuditEthics.lean: EthMeta.KNOWREQ"),
    MORALFACTS,
    Axiom("OPENQ", 'If moral facts hold independently of human attitudes, non-natural facts exist.',
          "T → Z", lambda w: not w["T"] or w["Z"],
          proof="lean/AuditEthics.lean: EthMeta.OPENQ"),
    NATONLY,
]

# Every position, keyed by exactly the axioms it drops. Names go only where
# they fit the whole position. INTERNAL is the strict claim: its drop covers
# externalism and defeasible internalism (motivation can fail in an irrational agent).
LABELS = {
    frozenset({"INTERNAL", "OPENQ"}): "naturalist realism, externalist or defeasible internalist (Cornell: Boyd 1988; Brink 1989)",
    frozenset({"KNOWREQ", "BELIEFNOMOTIVE", "MORALFACTS"}): "constructivism, beliefs alone can motivate (Korsgaard 1996)",
    # Relativism (Harman 1975) has the same drops: moral judgments are beliefs, some true only
    # relative to agreements or attitudes, with no attitude-independent moral facts.
    frozenset({"KNOWREQ", "INTERNAL", "MORALFACTS"}): "constructivism or relativism, externalist or "
                                                     "defeasible internalist (see Harman 1975)",
    frozenset({"NATONLY", "INTERNAL"}): "non-naturalist realism, externalist or defeasible internalist (Shafer-Landau 2003)",
    frozenset({"NATONLY", "BELIEFNOMOTIVE"}): "non-naturalist realism, beliefs alone can motivate",
    frozenset({"MORALKNOW", "INTERNAL", "MORALFACTS"}): "error theory, externalist or defeasible internalist (Olson 2014; cf. Mackie 1977)",
    # Mackie 1977 holds that moral judgments purport to be objectively prescriptive (that is the
    # error); on motivation he is a Humean, so he is cited (cf.) on the version above, not here.
    frozenset({"MORALKNOW", "BELIEFNOMOTIVE", "MORALFACTS"}): "error theory, beliefs alone can motivate",
    frozenset({"COGNIT", "MORALKNOW", "MORALFACTS"}): "non-cognitivism (Ayer 1936; Stevenson 1944)",
    # Quasi-realism earns the realist sentence "some acts are wrong whatever anyone thinks"
    # on expressivist grounds, so it keeps MORALFACTS and denies that such facts are non-natural.
    frozenset({"COGNIT", "KNOWREQ", "OPENQ"}): "quasi-realism: expressivism that earns the talk of "
                                               "moral facts and knowledge (Blackburn 1993; Gibbard 2003)",
    # Parts for the positions with no holder (named by what they drop, not as views): the
    # naturalist realist with strictly motivating beliefs, and four non-cognitivist variants.
    frozenset({"COGNIT"}): "moral judgments are not beliefs",
    frozenset({"BELIEFNOMOTIVE"}): "beliefs alone can motivate",
}
MODIFIERS = {
    "MORALKNOW": "no moral knowledge",
    "KNOWREQ": "moral knowledge without moral beliefs or without attitude-independent facts",
    "OPENQ": "attitude-independent moral facts are natural facts",
    "NATONLY": "non-natural facts exist",
    "MORALFACTS": "no attitude-independent moral facts",
}
NAME = namer(LABELS, MODIFIERS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
