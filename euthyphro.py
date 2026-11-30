"""Euthyphro cluster: divine command theory.

Shares atom Y (God) with theology. Run: uv run euthyphro.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Dc", "Ar", "Y", "Ka", "Kc")

AXIOMS = [
    Axiom("DCT", "Moral obligations are constituted by God's commands.", "Dc", lambda w: w["Dc"]),
    Axiom("COMMANDARBITRARY", "If commands make acts right, morality is arbitrary.", "Dc → Ar",
          lambda w: not w["Dc"] or w["Ar"],
          proof="lean/AuditEthics.lean: EthGod.COMMANDARBITRARY"),
    Axiom("NOTARBITRARY", "Morality is not arbitrary.", "¬Ar", lambda w: not w["Ar"]),
    Axiom("DCTGOD", "Divine command theory needs God to exist.", "Dc → Y",
          lambda w: not w["Dc"] or w["Y"],
          proof="lean/Theology.lean: Theism.DCTGOD"),
    Axiom("DCTKNOW", "On divine command theory, moral knowledge needs knowing God's "
          "commands.", "Dc → Kc", lambda w: not w["Dc"] or w["Kc"],
          proof="lean/AuditEthics.lean: EthGod.DCTKNOW"),
    Axiom("ATHEISTKNOW", "Atheists have moral knowledge.", "Ka", lambda w: w["Ka"]),
    Axiom("KCNOATHEIST", "If moral knowledge needs knowing God's commands, atheists lack "
          "it.", "Kc → ¬Ka", lambda w: not w["Kc"] or not w["Ka"],
          proof="lean/AuditEthics.lean: EthGod.KCNOATHEIST"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "DCT": "morality is independent of God's commands (Plato c. 399 BC; Wielenberg 2014)",
    "COMMANDARBITRARY": "modified divine command theory: obligations from a good God's commands (R. M. Adams 1973; R. M. Adams 1999)",
    "NOTARBITRARY": "morality is arbitrary (voluntarism: Ockham c. 1320)",
    "DCTGOD": "divine command theory without God",
    "DCTKNOW": "metaphysics, not epistemology: we know morality without knowing its source (R. M. Adams 1999)",
    "ATHEISTKNOW": "atheists lack moral knowledge",
    "KCNOATHEIST": "atheists know God's commands without knowing they are God's",
}.items()}
NAME = namer(LABELS)
# Claims no position of this debate drops: each links to the debate where it can bite.
LINKS = {"DCTGOD": ("theology", "No view in this debate rejects it. It matters only if God does not exist.")}
# Named views, keyed by the axioms they drop; a position joins the views it holds.
CORES = {frozenset(k): v for k, v in [
    ({"COMMANDARBITRARY", "DCTKNOW"}, "modified divine command theory (R. M. Adams 1973; R. M. Adams 1999)"),
    ({"NOTARBITRARY", "DCTKNOW"}, "voluntarism, with moral knowledge that does not need knowing its source (Ockham c. 1320; see R. M. Adams 1999)"),
    ({"NOTARBITRARY"}, "morality is arbitrary (voluntarism: Ockham c. 1320)"),
    ({"DCTKNOW"}, "metaphysics, not epistemology: we know morality without knowing its source (R. M. Adams 1999)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
