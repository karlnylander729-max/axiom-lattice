"""Units of natural selection cluster: genes or organisms? Encodes the
replicator argument for genes, the bookkeeping argument from context-
dependent gene effects for organisms, and outlaw genes (meiotic drive).

No shared atoms. Run: uv run selection.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Gj", "Ok", "Ru", "Gh", "Ox")

AXIOMS = [
    Axiom("SOMEUNIT", "Natural selection acts on genes or on whole organisms.", "Gj ∨ Ok",
          lambda w: w["Gj"] or w["Ok"],
          proof="lean/AuditScience.lean: SciSelection.SOMEUNIT"),
    Axiom("REPLICATORS", "Only things passed on as exact copies over many generations can be "
          "units of selection.", "Ru", lambda w: w["Ru"],
          sources="Williams 1966; Dawkins 1976"),
    Axiom("ORGANISMSNOTCOPIED", "Organisms die, and sexual reproduction breaks up their genomes, "
          "so organisms are not passed on as copies and are not units of selection.", "Ru → ¬Ok",
          lambda w: not w["Ru"] or not w["Ok"],
          sources="Dawkins 1976",
          proof="lean/AuditScience.lean: SciSelection.ORGANISMSNOTCOPIED"),
    Axiom("GENECONTEXT", "A gene's effect on survival and reproduction depends on the other "
          "genes it is combined with, e.g. the sickle-cell gene helps carriers of one copy and "
          "harms carriers of two.", "Gh", lambda w: w["Gh"],
          sources="Sober & Lewontin 1982"),
    Axiom("BOOKKEEPING", "If so, a gene's own fitness is only an average over contexts, a way of "
          "keeping the books, not a cause; selection does not act on genes.", "Gh → ¬Gj",
          lambda w: not w["Gh"] or not w["Gj"],
          sources="Sober & Lewontin 1982; Gould 1984; Mayr 1997",
          proof="lean/AuditScience.lean: SciSelection.BOOKKEEPING"),
    Axiom("OUTLAWGENES", "Some genes spread while they lower the survival and reproduction of the "
          "organisms that carry them.", "Ox", lambda w: w["Ox"],
          sources="Burt & Trivers 2006"),
    Axiom("OUTLAWSELECTION", "If so, selection acts on those genes, against the organisms.",
          "Ox → Gj", lambda w: not w["Ox"] or w["Gj"],
          sources="Dawkins 1982",
          proof="lean/AuditScience.lean: SciSelection.OUTLAWSELECTION"),
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"BOOKKEEPING"}): "genes: context-dependent effects are still effects of genes "
                                "(Dawkins 1982; Sterelny & Kitcher 1988)",
    frozenset({"GENECONTEXT"}): "genes: gene effects do not depend on context",
    frozenset({"REPLICATORS"}): "organisms: units of selection need not be copied, only interact "
                                "with the environment (Hull 1980; Mayr 1997)",
    frozenset({"ORGANISMSNOTCOPIED"}): "organisms: organisms are passed on faithfully enough",
    frozenset({"SOMEUNIT"}): "neither: selection acts on groups or other levels",
}
MODIFIERS = {
    "OUTLAWGENES": "no gene spreads against its carriers",
    "OUTLAWSELECTION": "outlaw genes are favoured among chromosomes, not as genes",
}
NAME = namer(LABELS, MODIFIERS)
# Named views, keyed by the axioms they drop: the gene's-eye view, then organisms, then
# several levels. Multilevel selection is a variant core: its holders share the gene view's
# drop of BOOKKEEPING (outlaw genes are selected as genes) and also reject REPLICATORS.
CORES = {frozenset(k): v for k, v in [
    ({"BOOKKEEPING"}, LABELS[frozenset({"BOOKKEEPING"})]),
    ({"GENECONTEXT"}, LABELS[frozenset({"GENECONTEXT"})]),
    ({"OUTLAWSELECTION", "REPLICATORS"}, "organisms: units of selection need not be copied, only "
                                         "interact with the environment (Mayr 1997; see Hull 1980)"),
    ({"BOOKKEEPING", "REPLICATORS"}, "multilevel selection: selection acts on genes, on organisms "
                                     "and on groups (Sober & Wilson 1998; Okasha 2006)"),
]}
REJECTS = {frozenset({"BOOKKEEPING", "REPLICATORS"}): frozenset({"REPLICATORS"})}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
