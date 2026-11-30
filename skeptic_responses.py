"""Responses to external-world skepticism: which route, if any, gives us
justification to believe we are not brains in vats?

The skeptic says that no route supplies it: justification cannot rest on
our perceptual beliefs (they presuppose it), and no independent source
gives it either: our evidence does not favour it, no process justifies
without evidence, and practical reasons cannot justify belief. Each
response drops one step: dogmatism (perceptual beliefs can support it),
the abductive response (the real world is the best explanation),
epistemic externalism (a reliable process suffices) and the pragmatic
response (practical reasons suffice). The contextualist and semantic externalist responses live in
contextualism.py and language.py.

Imports EVIDENTIALISM (atom Ee) from wager. Links: knowing ordinary
facts needs justification to believe we are not brains in vats (atom
Kw, epistemology's EXTKNOW); the abductive response needs inference to
the best explanation (atom Ie, science's IBE); access internalism rules
out justification by a process alone (atom Ji, justification's ACCESSJ).
Run: uv run skeptic_responses.py
"""
import wager
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster


ATOMS = atoms("Jn", "Xk", "Xj", "Xe", "Xr", "Xt", "Ee", "Kw", "Ie", "Ji")

AXIOMS = [
    Axiom("JUSTIFIEDNOTBIV", "We are justified in believing that we are not brains in vats.",
          "Jn", lambda w: w["Jn"],
          sources="Moore 1939; Pryor 2000"),
    Axiom("TWOROUTES", "Such justification rests on our perceptual beliefs about ordinary objects, "
          "or it does not.", "Jn → Xk ∨ Xj", lambda w: not w["Jn"] or w["Xk"] or w["Xj"],
          proof="lean/Reasons.lean: Skeptic.TWOROUTES"),
    Axiom("NOTRANSMISSION", "It cannot rest on our perceptual beliefs: they are justified only if "
          "we already have it, so an argument from them to it begs the question.", "¬Xk",
          lambda w: not w["Xk"],
          sources="Wright 1985; Wright 2002; Pryor 2004 (who denies it)"),
    Axiom("THREESOURCES", "Such justification comes from our experiences alone, from a reliable "
          "process alone, or from practical reasons.", "Xj → Xe ∨ Xr ∨ Xt",
          lambda w: not w["Xj"] or w["Xe"] or w["Xr"] or w["Xt"],
          proof="lean/AuditEpistemology.lean: AEKnow.THREESOURCES"),
    Axiom("UNDERDETERMINATION", "Our experiences alone do not favour the hypothesis that we are not "
          "brains in vats: they would be just the same if we were.", "¬Xe",
          lambda w: not w["Xe"],
          sources="Descartes 1641; Brueckner 1994"),
    Axiom("BESTEXPLANATION", "The real world explains our experiences better than the brain-in-vat "
          "hypothesis does, so our experiences alone favour the hypothesis that we are not brains "
          "in vats.",
          "Xe", lambda w: w["Xe"],
          sources="Russell 1912, ch. 2; Vogel 1990; BonJour 2003"),
    Axiom("NOPROCESSALONE", "No process alone can justify our belief that we are not brains in "
          "vats without evidence that favours it: justification must be available to reflection.",
          "¬Xr", lambda w: not w["Xr"],
          sources="BonJour 1985; Stroud 1994"),
    wager.EVIDENTIALISM,
    Axiom("EVIDENCENOTRUST", "If practical reasons never make a belief rational, they do not "
          "make it rational to trust that we are not brains in vats.", "Ee → ¬Xt",
          lambda w: not w["Ee"] or not w["Xt"]),
    Axiom("KNOWNEEDSNOTBIV", "If we know ordinary facts about the external world, we are justified "
          "in believing that we are not brains in vats.", "Kw → Jn",
          lambda w: not w["Kw"] or w["Jn"],
          sources="Wright 1985; Pryor 2000",
          proof="lean/AuditEpistemology.lean: AEKnow.KNOWNEEDSNOTBIV"),
    Axiom("ABDUCTIONNEEDSIBE", "Our experiences alone favour the hypothesis that we are not brains "
          "in vats only if we may rely on inference to the best explanation.", "Xe → Ie",
          lambda w: not w["Xe"] or w["Ie"],
          sources="Vogel 1990",
          proof="lean/AuditEpistemology.lean: AEKnow.ABDUCTIONNEEDSIBE"),
    Axiom("ACCESSNOPROCESS", "If whether a belief is justified depends only on what the subject can "
          "know by reflection, no process alone can justify our belief that we are not brains in "
          "vats.", "Ji → ¬Xr", lambda w: not w["Ji"] or not w["Xr"],
          sources="BonJour 1985",
          proof="lean/AuditEpistemology.lean: AEKnow.ACCESSNOPROCESS"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "JUSTIFIEDNOTBIV": "external-world skepticism",
    "TWOROUTES": "justification from no route at all",
    "NOTRANSMISSION": "dogmatism: experience justifies ordinary beliefs at once, and they support "
                      "the belief that we are not brains in vats (Pryor 2000; Pryor 2004)",
    "THREESOURCES": "another source: reflection alone justifies the belief that we are not "
                    "brains in vats",
    "UNDERDETERMINATION": "abductive response: the real world is the best explanation of our "
                          "experiences (Vogel 1990; BonJour 2003)",
    "BESTEXPLANATION": "the real world is no better an explanation than the vat",
    "NOPROCESSALONE": "epistemic externalism: a reliable process justifies without evidence "
                      "(Goldman 1979; Sosa 1999)",
    "EVIDENTIALISM": "pragmatic response: practical reasons make trust in the world rational "
                     "(Rinard 2018; cf. Wright 2004; Hume 1739)",
    "EVIDENCENOTRUST": "practical reasons that make trust rational, though not belief",
    "KNOWNEEDSNOTBIV": "knowledge of ordinary facts without justification against the vat",
    "ABDUCTIONNEEDSIBE": "evidence against the vat without inference to the best explanation",
    "ACCESSNOPROCESS": "access internalism that lets a process alone justify",
}.items()}
NAME = namer(LABELS)
# Named views: responses that grant experience alone does not favour the real world.
CORES = {frozenset(k): v for k, v in [
    ({"BESTEXPLANATION", "JUSTIFIEDNOTBIV"}, "external-world skepticism (Unger 1975; see Stroud 1984)"),
    ({"BESTEXPLANATION", "NOTRANSMISSION"}, "dogmatism (Pryor 2000; Pryor 2004)"),
    ({"BESTEXPLANATION", "NOPROCESSALONE"}, "epistemic externalism (Goldman 1979; Sosa 1999)"),
    ({"BESTEXPLANATION", "EVIDENCENOTRUST"}, "entitlement to trust (Wright 2004)"),
    ({"BESTEXPLANATION", "EVIDENTIALISM"}, "pragmatism about belief (Rinard 2017; Rinard 2018)"),
    ({"BESTEXPLANATION", "THREESOURCES"}, "a priori justification against the vat (Putnam 1981; White 2006)"),
]}

# Entitlement is a warrant to trust, not a justified belief (Wright 2004): its holders reject
# JUSTIFIEDNOTBIV although keeping it is consistent.
REJECTS = {frozenset({"BESTEXPLANATION", "EVIDENCENOTRUST"}): frozenset({"JUSTIFIEDNOTBIV"})}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
