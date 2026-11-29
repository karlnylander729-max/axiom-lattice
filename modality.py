"""Modality cluster: Lewis's modal realism vs ersatzism.

Shares NOMULTIVERSE (atom Mv, a physical multiverse of universes with varied
constants) with fine-tuning: MRMULTIVERSE says that concrete possible worlds would be
one; Lewis denies it (his worlds are not a physical multiverse). Run: uv run modality.py
"""
import finetuning
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

NOMULTIVERSE = next(a for a in finetuning.AXIOMS if a.id == "NOMULTIVERSE")

ATOMS = atoms("Pw", "Ef", "Lr", "Mv", "Wb", "Hu")

AXIOMS = [
    Axiom("POSSWORLDS", "Talk of possible worlds is indispensable to modal theorizing.",
          "Pw", lambda w: w["Pw"]),
    Axiom("ERSATZFAIL", "Abstract (ersatz) worlds cannot do the work.", "Ef",
          lambda w: w["Ef"],
          sources="Lewis 1986"),
    Axiom("CONCRETEWORLDS", "So possible worlds are concrete universes.", "Pw ∧ Ef → Lr",
          lambda w: not (w["Pw"] and w["Ef"]) or w["Lr"],
          sources="Lewis 1986",
          proof="lean/AuditMetaphysics.lean: MetaAudit.CONCRETEWORLDS"),
    Axiom("MRMULTIVERSE", "If modal realism is true, a physical multiverse exists: many universes in "
          "which the physical constants differ.", "Lr → Mv",
          lambda w: not w["Lr"] or w["Mv"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.MRMULTIVERSE"),
    NOMULTIVERSE,
    Axiom("WORLDBOUND", "If worlds are concrete, individuals are world-bound and have "
          "counterparts.", "Lr → Wb", lambda w: not w["Lr"] or w["Wb"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.WORLDBOUND"),
    Axiom("COUNTERPARTNOTSELF", "Counterpart statements are not about the individual itself.",
          "Wb → ¬Hu", lambda w: not w["Wb"] or not w["Hu"],
          sources="Kripke 1980",
          proof="lean/AuditMetaphysics.lean: MetaAudit.COUNTERPARTNOTSELF"),
    Axiom("DERE", "'Humphrey could have won' is about Humphrey himself.", "Hu",
          lambda w: w["Hu"]),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "POSSWORLDS": "modal primitivism (Forbes 1989)",
    "ERSATZFAIL": "ersatzism (Plantinga 1974; R. M. Adams 1974)",
    "CONCRETEWORLDS": "world-talk without concrete worlds (modal fictionalism: Rosen 1990)",
    "MRMULTIVERSE": "modal realism without a physical multiverse (Lewis)",
    "NOMULTIVERSE": "modal realism read as a physical multiverse",
    "WORLDBOUND": "modal realism with trans-world individuals",
    "COUNTERPARTNOTSELF": "counterpart statements are about the individual itself (Lewis)",
    "DERE": "de re modality is not about the individual",
}.items()}
NAME = namer(LABELS)

# Familiar forms of modal realism (the rival theories are LABELS-named).
CORES = {frozenset(k): v for k, v in [
    ({"COUNTERPARTNOTSELF", "MRMULTIVERSE"}, "modal realism with counterparts (Lewis 1986)"),
    ({"MRMULTIVERSE", "WORLDBOUND"}, "modal realism with overlap (McDaniel 2004)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
