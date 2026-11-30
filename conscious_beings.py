"""Conscious beings cluster: which beings are conscious, beyond the cases in
other_minds.py (fish, digital computers)? Encodes newborns and cats
against the higher-order theory, insects against the small size of
their brains, plants
against the nervous-system view, and computer programs that exist now
against the indicators that theories of consciousness name.

Not encoded: adult humans (every view here keeps them; only illusionism,
QUALIA in mind.py, denies their phenomenal consciousness) and particles
(panpsychism.py). Future AI is atom Kd (some possible digital computer
is conscious) in other_minds.py.

Links: a conscious program that exists now is a conscious digital
computer (atom Kd, shared with other_minds and survival), and the cortex
view (other_minds' CORTEX, atom Ce) rules out conscious insects, plants
and programs.
Run: uv run conscious_beings.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster


ATOMS = atoms("Hf", "Nw", "Ke", "Bu", "Bx", "Vp", "Aa", "Kd", "Ce")

AXIOMS = [
    Axiom("HIGHERORDERTHOUGHT", "A mental state is conscious only if its subject has a thought "
          "about that very state.", "Hf", lambda w: w["Hf"],
          sources="Rosenthal 2005; cf. Carruthers 2000 (dispositional version)"),
    Axiom("HOTEXCLUDES", "If so, newborns and cats are not conscious: they have no thoughts about "
          "their own mental states.", "Hf → ¬Nw ∧ ¬Ke",
          lambda w: not w["Hf"] or (not w["Nw"] and not w["Ke"]),
          sources="Carruthers 1989; denied by Rosenthal 2005",
          proof="lean/AuditMind.lean: MindAudit.HOTEXCLUDES"),
    Axiom("NEWBORNS", 'Newborn human infants are conscious.', "Nw", lambda w: w["Nw"],
          sources="Lagercrantz & Changeux 2009"),
    Axiom("CATS", 'Cats are conscious.', "Ke", lambda w: w["Ke"],
          sources="Low et al. 2012 (Cambridge Declaration on Consciousness)"),
    Axiom("INSECTS", 'Insects are conscious.', "Bu", lambda w: w["Bu"],
          sources="Barron & Klein 2016"),
    Axiom("SMALLBRAINS", "Insect brains do not have enough neurons to support consciousness.",
          "Bx", lambda w: w["Bx"],
          sources="Adamo 2016"),
    Axiom("SMALLNOTCONSCIOUS", "If so, insects are not conscious.", "Bx → ¬Bu",
          lambda w: not w["Bx"] or not w["Bu"],
          proof="lean/AuditMind.lean: MindAudit.SMALLNOTCONSCIOUS"),
    Axiom("PLANTS", 'Plants are conscious.',
          "Vp", lambda w: w["Vp"],
          sources="Calvo 2017"),
    Axiom("NERVOUSSYSTEM", "Plants are not conscious: every being with good evidence of "
          "consciousness has a nervous system, and plants have none.", "¬Vp",
          lambda w: not w["Vp"],
          sources="Taiz et al. 2019",
          proof="lean/AuditMind.lean: MindAudit.NERVOUSSYSTEM"),
    Axiom("AISPEECH", 'Some computer programs that exist now, such as large language models, are conscious.', "Aa", lambda w: w["Aa"],
          sources="discussed in Chalmers 2023"),
    Axiom("AIINDICATORS", 'No computer program that exists now is conscious.', "¬Aa",
          lambda w: not w["Aa"],
          sources="Butlin et al. 2023; Chalmers 2023"),
    Axiom("PROGRAMDIGITAL", "Computer programs that exist now run on digital computers: if one "
          "is conscious, some possible digital computer is conscious by running the right "
          "program.", "Aa → Kd",
          lambda w: not w["Aa"] or w["Kd"],
          proof="lean/AuditMind.lean: MindAudit.PROGRAMDIGITAL"),
    Axiom("CORTEXEXCLUDES", "If only animals with a cortex like ours are conscious, insects, plants "
          "and computer programs are not: none has such a cortex.", "Ce → ¬Bu ∧ ¬Vp ∧ ¬Aa",
          lambda w: not w["Ce"] or (not w["Bu"] and not w["Vp"] and not w["Aa"]),
          sources="Key 2016",
          proof="lean/AuditMind.lean: MindAudit.CORTEXEXCLUDES"),
]

# Core views, keyed by the axioms they drop.
LABELS = {frozenset({k}): v for k, v in {
    "HIGHERORDERTHOUGHT": "first-order view: consciousness needs no thought about one's own "
                          "states, so newborns and cats are conscious",
    "HOTEXCLUDES": "higher-order thought that newborns and cats have (cf. Rosenthal 2005)",
    "SMALLBRAINS": "small brains suffice for consciousness (Barron & Klein 2016)",
    "SMALLNOTCONSCIOUS": "few neurons, yet consciousness",
    "INSECTS": "insects are not conscious",
    "PLANTS": "plants are not conscious",
    "NERVOUSSYSTEM": "plants are conscious, though they have no nervous system",
    "AISPEECH": "no computer program that exists now is conscious",
    "AIINDICATORS": "some computer programs that exist now are conscious",
    "PROGRAMDIGITAL": "a conscious program, though no digital computer could be conscious",
    "CORTEXEXCLUDES": "the cortex view, yet conscious beings without a cortex",
}.items()}
LABELS[frozenset({"NEWBORNS", "CATS"})] = ("higher-order theory: newborns and cats are not "
                                           "conscious (Carruthers 1989)")
NAME = namer(LABELS)
# Named views: the higher-order clash is the core question (newborns and cats).
CORES = {frozenset(k): v for k, v in [
    ({"HIGHERORDERTHOUGHT"}, "first-order theory of consciousness (Dretske 1995; Tye 1995; Block 2011)"),
    ({"HOTEXCLUDES"}, "higher-order thought theory (Rosenthal 2005)"),
    ({"NEWBORNS", "CATS"}, "higher-order theory: newborns and cats are not conscious (Carruthers 1989)"),
]}
# Side questions, one choice each: insects, plants, programs that exist now. Their answers are
# "also" lines under the core view, not parts of its name.
SIDE = {frozenset(k): v for k, v in [
    ({"SMALLBRAINS"}, "small brains suffice for consciousness (Barron & Klein 2016)"),
    ({"INSECTS"}, "insects are not conscious (Adamo 2016)"),
    ({"PLANTS"}, "plants are not conscious (Taiz et al. 2019)"),
    ({"NERVOUSSYSTEM"}, "plant consciousness (Calvo 2017)"),
    ({"AISPEECH"}, "no computer program that exists now is conscious (Butlin et al. 2023; Chalmers 2023)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
