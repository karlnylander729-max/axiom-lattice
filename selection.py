"""Units of natural selection cluster: genes, organisms, or several levels?
Encodes the replicator argument for genes, the bookkeeping argument from
context-dependent gene effects for organisms, outlaw genes (meiotic drive),
and the organism view's denial that selection ever acts on genes.

"Some" and "all": Gj and Ok say that some selection acts on genes or on
organisms. The gene's-eye view (selection acts only on genes) is Gj with
¬Ok; the organism view is Ok with ¬Gj (NOGENESELECTION); multilevel
selection keeps both Gj (outlaw genes) and Ok (bookkeeping).

No shared atoms. Run: uv run selection.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Gj", "Ok", "Ru", "Gh", "Ox")

AXIOMS = [
    Axiom("SOMEUNIT", "Some natural selection acts on genes or on whole organisms.", "Gj ∨ Ok",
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
    Axiom("BOOKKEEPING", "If a gene's effect depends on the other genes it is combined with, its "
          "own fitness is only an average over those genes, a way of keeping the books, and some "
          "natural selection acts on whole organisms.", "Gh → Ok",
          lambda w: not w["Gh"] or w["Ok"],
          sources="Sober & Lewontin 1982",
          proof="lean/AuditScience.lean: SciSelection.BOOKKEEPING"),
    Axiom("NOGENESELECTION", "Natural selection never acts on genes.", "¬Gj",
          lambda w: not w["Gj"],
          sources="Gould 1984; Mayr 1997"),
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
    frozenset({"BOOKKEEPING"}): "genes: context-dependent effects are still effects of genes",
    frozenset({"GENECONTEXT"}): "genes: gene effects do not depend on context",
    frozenset({"REPLICATORS"}): "units of selection need not be copied, only interact with the "
                                "environment",
    frozenset({"ORGANISMSNOTCOPIED"}): "organisms are passed on faithfully enough",
    frozenset({"SOMEUNIT", "BOOKKEEPING"}): "neither genes nor organisms are units of selection",
    frozenset({"SOMEUNIT", "GENECONTEXT"}): "neither genes nor organisms are units of selection, "
                                            "and gene effects do not depend on context",
}
MODIFIERS = {
    "NOGENESELECTION": "some selection acts on genes",
    "OUTLAWGENES": "no gene spreads against its carriers",
    "OUTLAWSELECTION": "outlaw genes are favoured among chromosomes, not as genes",
}
NAME = namer(LABELS, MODIFIERS)
# Named views, keyed by the axioms they drop: the gene's-eye view (only genes), then
# organisms (never genes), then several levels (genes in some cases, organisms in others).
# Hull 1980 is "see" on multilevel selection: interactors can be genes, organisms or groups.
# Sterelny & Kitcher 1988 are genic pluralists (gene and organism books both correct), not
# holders of "only genes", so they are not cited on the gene's-eye view. Gj and Ok use one
# sense of "acts on" (dictionary.NOTES): Hull's replicator/interactor split is not encoded.
CORES = {frozenset(k): v for k, v in [
    ({"BOOKKEEPING", "NOGENESELECTION"}, "the gene's-eye view: selection acts only on genes, and "
                                         "context-dependent effects are still effects of genes "
                                         "(Williams 1966; Dawkins 1982)"),
    ({"GENECONTEXT", "NOGENESELECTION"}, "the gene's-eye view: gene effects do not depend on "
                                         "context"),
    ({"OUTLAWSELECTION", "REPLICATORS"}, "the organism view: selection acts on organisms, never "
                                         "on genes (Mayr 1997; Gould 1984)"),
    ({"NOGENESELECTION", "REPLICATORS"}, "multilevel selection: selection acts on genes, on "
                                         "organisms and on groups (Sober & Wilson 1998; Okasha "
                                         "2006; see Hull 1980)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
