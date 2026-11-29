"""Virtue ethics cluster: virtue ethics, deontology and consequentialism as
rival accounts of right acts.

Shares ACTCONS and CONSTRNOTAC (atoms Ac, Ri) with normative ethics, and
atom Vr with moral principles. Run: uv run virtue.py
"""
import ethics
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ACTCONS = next(a for a in ethics.AXIOMS if a.id == "ACTCONS")
CONSTRNOTAC = next(a for a in ethics.AXIOMS if a.id == "CONSTRNOTAC")

ATOMS = atoms("Vr", "Dn", "Ac", "Ri", "Ag", "Ip", "Mz")

AXIOMS = [
    Axiom("VIRTUERIGHT", "An act is right if and only if a virtuous agent would "
          "characteristically do it in the circumstances.", "Vr", lambda w: w["Vr"],
          sources="Hursthouse 1991; Hursthouse 1999"),
    Axiom("VIRTUERIVAL", "Virtue ethics rivals both other accounts: rightness rests on the "
          "virtuous agent, not on consequences or rules.", "Vr → ¬Ac ∧ ¬Dn",
          lambda w: not w["Vr"] or (not w["Ac"] and not w["Dn"]),
          proof="lean/AuditEthics.lean: EthCore.VIRTUERIVAL"),
    Axiom("DEONTOLOGY", "Deontology is true.", "Dn", lambda w: w["Dn"],
          sources="Kant 1785; Ross 1930"),
    Axiom("DEONCONSTR", "Deontology includes agent-relative constraints against harming.",
          "Dn → Ri", lambda w: not w["Dn"] or w["Ri"],
          proof="lean/AuditEthics.lean: EthCore.DEONCONSTR"),
    CONSTRNOTAC,
    ACTCONS,
    Axiom("GUIDANCE", "A true theory of right acts can guide agents who are not yet virtuous.",
          "Ag", lambda w: w["Ag"],
          sources="cf. Louden 1984"),
    Axiom("NOGUIDE", "Virtue ethics cannot guide one who does not already know what a virtuous "
          "agent would do (guidance objection).", "Vr → ¬Ag",
          lambda w: not w["Vr"] or not w["Ag"],
          sources="cf. Louden 1984; reply: Hursthouse 1999",
          proof="lean/AuditEthics.lean: EthCore.NOGUIDE"),
    Axiom("SELFIMPROVE", "Some acts are right for one who is not virtuous that a virtuous agent "
          "would never do, such as trying to overcome one's own vices.", "Ip",
          lambda w: w["Ip"],
          sources="Johnson 2003"),
    Axiom("VIRTUENOTSELF", "Virtue ethics counts such acts as not right.", "Vr → ¬Ip",
          lambda w: not w["Vr"] or not w["Ip"],
          sources="Johnson 2003",
          proof="lean/AuditEthics.lean: EthCore.VIRTUENOTSELF"),
    Axiom("CONSTRMIN", "Agent-relative constraints make it wrong to violate a constraint even "
          "to prevent more violations of it by others.", "Ri → Mz",
          lambda w: not w["Ri"] or w["Mz"],
          proof="lean/AuditEthics.lean: EthCore.CONSTRMIN"),
    Axiom("PARADOX", 'It is never wrong to violate a constraint to prevent more violations of the same constraint by others.', "¬Mz",
          lambda w: not w["Mz"],
          sources="Scheffler 1982; Kagan 1989"),
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"VIRTUERIGHT", "DEONTOLOGY"}): "consequentialism (Sidgwick 1907)",
    frozenset({"VIRTUERIGHT", "ACTCONS"}): "deontology (Kant, Ross)",
    frozenset({"DEONTOLOGY", "ACTCONS"}): "virtue ethics (Hursthouse 1999; cf. Anscombe 1958)",
    frozenset({"VIRTUERIVAL"}): "virtue ethics combined with a rival account",
    frozenset({"DEONCONSTR"}): "deontology without constraints against harming",
    frozenset({"CONSTRNOTAC"}): "constraints inside consequentialism (consequentializing)",
}
MODIFIERS = {
    "VIRTUERIGHT": "no virtue criterion",
    "DEONTOLOGY": "no deontology",
    "ACTCONS": "non-consequentialist",
    "GUIDANCE": "right acts need not guide the non-virtuous",
    "NOGUIDE": "virtue rules guide (Hursthouse 1999)",
    "SELFIMPROVE": "self-improvement is not right as such",
    "VIRTUENOTSELF": "right acts are what a virtuous agent would advise",
    "CONSTRMIN": "constraints that allow minimizing violations",
    "PARADOX": "constraints are about what one does, not what happens (agent-relativity)",
}
NAME = namer(LABELS, MODIFIERS)
# Named views, keyed by the axioms they drop; a position joins the views it holds.
CORES = {frozenset(k): v for k, v in [
    ({"ACTCONS", "VIRTUERIGHT", "PARADOX"}, "deontology with agent-relative constraints (Nagel 1986; Kamm 2007)"),
    ({"VIRTUERIGHT", "CONSTRNOTAC", "PARADOX"}, "agent-relative consequentialism (Sen 1982; Portmore 2011)"),
    # Hursthouse's reply to the guidance objection; the self-improvement objection is Johnson 2003.
    ({"ACTCONS", "DEONTOLOGY", "NOGUIDE", "SELFIMPROVE"}, "virtue ethics: virtue rules guide acts "
                                                         "(Hursthouse 1991; Hursthouse 1999)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
