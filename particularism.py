"""Moral principles cluster: generalism, particularism and the holism of
reasons.

Shares atom Vr with virtue ethics. Run: uv run particularism.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Hz", "Gn", "Sv", "Ln", "Vr")

AXIOMS = [
    Axiom("HOLISM", "A feature that is a reason in one case can be no reason, or a reason the "
          "other way, in another (holism of reasons).", "Hz", lambda w: w["Hz"],
          sources="Dancy 1993; Dancy 2004"),
    Axiom("HOLISMPART", "If reasons are holistic, no principles a finite mind can learn fix "
          "when a feature is a reason, so the moral facts do not follow from such principles.",
          "Hz → ¬Gn", lambda w: not w["Hz"] or not w["Gn"],
          sources="cf. Dancy 2004, for whom holism supports particularism but does not entail it",
          proof="lean/AuditEthics.lean: EthCore.HOLISMPART"),
    Axiom("GENERALISM", "The moral facts follow from true moral principles that a finite mind "
          "can learn.", "Gn", lambda w: w["Gn"],
          sources="McKeever & Ridge 2006"),
    Axiom("SUPERVENIENCE", "Moral properties supervene on natural properties.", "Sv",
          lambda w: w["Sv"]),
    Axiom("LEARNABLE", "We can learn moral concepts and apply them to new cases.", "Ln",
          lambda w: w["Ln"]),
    Axiom("PATTERNS", "If the moral supervenes on the natural and we can learn to apply moral "
          "concepts to new cases, a learnable pattern ties natural to moral properties, and "
          "that pattern is a principle.", "Sv ∧ Ln → Gn",
          lambda w: not (w["Sv"] and w["Ln"]) or w["Gn"],
          sources="Jackson, Pettit & Smith 2000",
          proof="lean/AuditEthics.lean: EthCore.PATTERNS"),
    Axiom("VIRTUEUNCODIFIABLE", "If right acts are what a virtuous agent would do, the virtuous "
          "agent's perception of cases cannot be written down as principles.", "Vr → ¬Gn",
          lambda w: not w["Vr"] or not w["Gn"],
          sources="McDowell 1979",
          proof="lean/AuditEthics.lean: EthCore.VIRTUEUNCODIFIABLE"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "HOLISM": "atomism: reasons keep their force in every case (Ross 1930)",
    "HOLISMPART": "holism inside principles (default principles: McKeever & Ridge 2006)",
    "GENERALISM": "particularism (Dancy 2004)",
    "SUPERVENIENCE": "the moral does not supervene on the natural",
    "LEARNABLE": "moral concepts cannot be learned",
    "PATTERNS": "the pattern is shapeless and no principle (McDowell 1981)",
    "VIRTUEUNCODIFIABLE": "codifiable virtue",
}.items()}
NAME = namer(LABELS)
# Claims no position of this debate drops: each links to the debate where it can bite.
LINKS = {"VIRTUEUNCODIFIABLE": ("virtue", "No view in this debate rejects it. It matters only if virtue ethics is true.")}
# Named views, keyed by the axioms they drop; a position joins the views it holds.
CORES = {frozenset(k): v for k, v in [
    ({"GENERALISM"}, "particularism (Dancy 2004)"),
    ({"PATTERNS"}, "the shapelessness thesis (McDowell 1981)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
