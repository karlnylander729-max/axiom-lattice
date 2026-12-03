"""Philosophy of action cluster: reasons as causes, deviant causal chains and
weakness of will.

Shares atom C (mental causation) with mind and INTERNAL (atom M) with
metaethics. Run: uv run action.py
"""
import metaethics
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

INTERNAL = next(x for x in metaethics.AXIOMS if x.id == "INTERNAL")

ATOMS = atoms("Ra", "Rc", "C", "Sx", "Dv", "Ak", "Wn", "Jw", "M")

AXIOMS = [
    Axiom("FORREASONS", "We sometimes act for reasons.", "Ra", lambda w: w["Ra"]),
    Axiom("REASONCAUSES", "Acting for a reason needs the reason to cause the act.",
          "Ra → Rc", lambda w: not w["Ra"] or w["Rc"],
          proof="lean/AuditEthics.lean: EthAction.REASONCAUSES"),
    Axiom("REASONSMENTAL", "Reasons that cause acts are mental states causing behaviour.",
          "Rc → C", lambda w: not w["Rc"] or w["C"],
          proof="lean/AuditEthics.lean: EthAction.REASONSMENTAL"),
    Axiom("CAUSALANALYSIS", "Acting for a reason just is being caused by it.", "Sx",
          lambda w: w["Sx"]),
    Axiom("DEVIANT", "Deviant causal chains happen (e.g. a climber so unnerved by a desire "
                     "that he lets go).", "Dv",
          lambda w: w["Dv"],
          sources="Davidson 1973"),
    Axiom("DEVIANTNOSUFF", "So being caused by a reason does not suffice.", "Dv → ¬Sx",
          lambda w: not w["Dv"] or not w["Sx"],
          proof="lean/Reasons.lean: Deviant.DEVIANTNOSUFF"),
    Axiom("AKRASIA", "Weakness of will happens.", "Ak", lambda w: w["Ak"]),
    Axiom("WANTMOST", "When free, we always do what we most desire.", "Wn",
          lambda w: w["Wn"],
          sources="Davidson 1970 (P1)"),
    Axiom("JUDGEWANT", "Judging an act better means desiring it more.", "Jw",
          lambda w: w["Jw"],
          sources="Davidson 1970 (P2)"),
    Axiom("NOAKRASIAPRINC", "If free agents never do what they desire less, and judging better is desiring more, there is no weakness of will.", "Wn ∧ Jw → ¬Ak",
          lambda w: not (w["Wn"] and w["Jw"]) or not w["Ak"],
          proof="lean/Reasons.lean: Akrasia.NOAKRASIAPRINC"),
    Axiom("JUDGEMOTIV", "If judging better means desiring more, moral judgments motivate.",
          "Jw → M", lambda w: not w["Jw"] or w["M"],
          proof="lean/AuditEthics.lean: EthMeta.JUDGEMOTIV"),
    INTERNAL,
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "FORREASONS": "we never act for reasons",
    "REASONCAUSES": "non-causal reasons explanation (Anscombe, Sehon, Dancy)",
    "REASONSMENTAL": "reasons are not mental states (Dancy)",
    "CAUSALANALYSIS": "being caused by a reason is not enough to act for it",
    "DEVIANT": "no real deviant chains",
    "DEVIANTNOSUFF": "deviant chains are not reason-caused in the relevant sense",
    "AKRASIA": "no weakness of will (Socrates, Hare)",
    "WANTMOST": "we can act against our strongest desire (Holton 2009)",
    "JUDGEWANT": "judgment and desire can come apart (Watson 1977; Mele 1987)",
    "NOAKRASIAPRINC": "akrasia despite P1 and P2: prima facie vs unconditional judgments (Davidson 1970)",
    "JUDGEMOTIV": "judgment-desire connection without moral motivation",
    "INTERNAL": "moral judgments do not necessarily motivate (motivational externalism or defeasible internalism)",
}.items()}
NAME = namer(LABELS)
# Named views, keyed by the axioms they drop; a position joins the views it holds.
CORES = {frozenset(k): v for k, v in [
    ({"CAUSALANALYSIS"}, "the causal theory of acting for reasons (Davidson 1963; Davidson 1973)"),
    ({"AKRASIA"}, "weakness of will is impossible (Plato c. 380 BC; Hare 1963)"),
    ({"NOAKRASIAPRINC"}, "akrasia despite P1 and P2: prima facie vs unconditional judgments (Davidson 1970)"),
    ({"JUDGEWANT"}, "judgment and desire can come apart (Watson 1977; Mele 1987)"),
    ({"WANTMOST"}, "we can act against our strongest desire (Holton 2009)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
