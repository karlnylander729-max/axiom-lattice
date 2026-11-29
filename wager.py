"""Pragmatic arguments for theism: the wager and the will to believe,
against evidentialism and the many-gods objection.

These arguments conclude that believing in God is rational, not that God
exists, so they do not touch atom Y. Skeptic_responses imports
EVIDENTIALISM: the pragmatic answer to the external-world skeptic drops
the same principle. Run: uv run wager.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Es", "Wa", "Bg", "Ee")

EVIDENTIALISM = Axiom("EVIDENTIALISM", "Practical reasons for a belief never make it rational "
                      "in any way, epistemic or practical.", "Ee", lambda w: w["Ee"],
                      sources="Clifford 1877; Kelly 2002")

AXIOMS = [
    Axiom("NOEVIDENCEEITHERWAY", "Our evidence leaves it open whether God exists.", "Es",
          lambda w: w["Es"],
          sources="Pascal 1670 (Pensées, the wager); James 1896"),
    Axiom("WAGERVALUE", "If so, believing in God has the larger expected value: an infinite gain "
          "if God exists, a finite loss if not.", "Es → Wa",
          lambda w: not w["Es"] or w["Wa"],
          sources="Pascal 1670",
          proof="lean/AuditTheology.lean: TheoWager.WAGERVALUE"),
    Axiom("VALUERATIONAL", "If believing has the larger expected value, believing is rational "
          "(practically), so practical reasons can make a belief rational.",
          "Wa → Bg ∧ ¬Ee", lambda w: not w["Wa"] or (w["Bg"] and not w["Ee"]),
          sources="Pascal 1670",
          proof="lean/AuditTheology.lean: TheoWager.VALUERATIONAL"),
    Axiom("MANYGODS", "Many incompatible possible gods each promise infinite gain to their own "
          "believers, so believing in God has no larger expected value than not believing.",
          "¬Wa", lambda w: not w["Wa"],
          sources="Diderot 1746; Mackie 1982, ch. 11"),
    Axiom("WILLTOBELIEVE", "If evidence leaves open a live, forced and momentous question, such as "
          "whether God exists, believing is rational.", "Es → Bg",
          lambda w: not w["Es"] or w["Bg"],
          sources="James 1896",
          proof="lean/AuditTheology.lean: TheoWager.WILLTOBELIEVE"),
    EVIDENTIALISM,
    Axiom("EVIDENCEONLY", "If practical reasons never make a belief rational and evidence leaves "
          "it open whether God exists, believing in God is not rational in either way.",
          "Ee ∧ Es → ¬Bg", lambda w: not (w["Ee"] and w["Es"]) or not w["Bg"],
          sources="denied by reformed epistemology (cf. Plantinga 1983)",
          proof="lean/AuditTheology.lean: TheoWager.EVIDENCEONLY"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "NOEVIDENCEEITHERWAY": "evidence answers whether God exists, so pragmatic arguments are idle",
    "WAGERVALUE": "the wager fails: infinite gain does not give belief the larger value",
    "VALUERATIONAL": "larger expected value does not make a belief rational",
    "MANYGODS": "the many-gods objection fails: believing in God has the larger expected value (Pascal 1670)",
    "WILLTOBELIEVE": "no right to believe beyond the evidence (Clifford 1877)",
    "EVIDENTIALISM": "pragmatic belief: practical reasons can make believing in God rational "
                     "(Pascal 1670; James 1896)",
    "EVIDENCEONLY": "belief in God can be rational on grounds that are neither evidence nor "
                    "practical reasons (properly basic belief: cf. Plantinga 1983)",
}.items()}
NAME = namer(LABELS)

# Familiar views, in textbook order: the wager, the will to believe, evidentialism,
# reformed epistemology, then the many-gods objection.
CORES = {frozenset(k): v for k, v in [
    ({"EVIDENTIALISM", "MANYGODS"}, "the wager argument succeeds (Pascal 1670)"),
    ({"EVIDENTIALISM", "WAGERVALUE"}, "the will to believe (James 1896)"),
    ({"WILLTOBELIEVE"}, "evidentialism (Clifford 1877)"),
    ({"MANYGODS", "VALUERATIONAL", "WILLTOBELIEVE"}, "evidentialism (Clifford 1877)"),
    ({"EVIDENCEONLY"}, "reformed epistemology (Plantinga 1983)"),
    ({"EVIDENCEONLY", "MANYGODS", "VALUERATIONAL"}, "reformed epistemology (Plantinga 1983)"),
    ({"WAGERVALUE"}, "the many-gods objection succeeds (Diderot 1746; Mackie 1982)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
