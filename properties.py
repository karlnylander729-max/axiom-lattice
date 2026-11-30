"""Properties cluster: the one over many. Are properties universals,
tropes or classes, or do none exist? Encodes the instantiation regress,
the resemblance regress and the coextension problem for classes.

Shares atom Lr (modal realism) with modality: classes of possible
instances need merely possible things. Shares atom Ua (universals) with
forms. Run: uv run properties.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Px", "Ua", "To", "Cy", "Ir", "Rm", "Hk", "Lr")

AXIOMS = [
    Axiom("ONEOVERMANY", "Distinct things are sometimes alike, e.g. two balls are both red, and "
          "this likeness needs explaining by something they have: properties exist.", "Px",
          lambda w: w["Px"],
          sources="Armstrong 1978; Armstrong 1989"),
    Axiom("PROPKINDS", "If properties exist, they are universals, tropes or classes.",
          "Px → Ua ∨ To ∨ Cy", lambda w: not w["Px"] or w["Ua"] or w["To"] or w["Cy"],
          sources="Armstrong 1989; Lewis 1983",
          proof="lean/AuditMetaphysics.lean: MetaAudit.PROPKINDS"),
    Axiom("INSTRELATION", "A universal is distinct from the things that have it, so having one is "
          "standing in a relation of instantiation to it.", "Ua → Ir",
          lambda w: not w["Ua"] or w["Ir"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.INSTRELATION"),
    Axiom("INSTREGRESS", "Having a property cannot be standing in a relation to it: instantiation "
          "would itself be a universal, which needs a further relation to connect it to its "
          "relata, and so on without end (a vicious regress).", "¬Ir",
          lambda w: not w["Ir"],
          sources="Bradley 1893; Vallicella 2002"),
    Axiom("TROPELIKENESS", "If tropes exist and universals do not, the likeness of two red tropes "
          "is primitive resemblance.", "To ∧ ¬Ua → Rm",
          lambda w: not (w["To"] and not w["Ua"]) or w["Rm"],
          sources="Williams 1953; Campbell 1990",
          proof="lean/AuditMetaphysics.lean: MetaAudit.TROPELIKENESS"),
    Axiom("CLASSLIKENESS", "If properties are classes and universals do not exist, what makes a "
          "class a property, and not a random collection, is the primitive resemblance of its "
          "members (resemblance nominalism).", "Cy ∧ ¬Ua → Rm",
          lambda w: not (w["Cy"] and not w["Ua"]) or w["Rm"],
          sources="Rodriguez-Pereyra 2002",
          proof="lean/AuditMetaphysics.lean: MetaAudit.CLASSLIKENESS"),
    Axiom("RESEMBLANCEREGRESS", "Primitive resemblance is itself one relation that many pairs of "
          "things share, so it is a universal after all.", "Rm → Ua",
          lambda w: not w["Rm"] or w["Ua"],
          sources="Russell 1912, ch. 9",
          proof="lean/AuditMetaphysics.lean: MetaAudit.RESEMBLANCEREGRESS"),
    Axiom("COEXTENSION", "Some distinct properties have exactly the same actual instances: having "
          "a heart and having a kidney.", "Hk", lambda w: w["Hk"],
          sources="Quine 1951 (the example); Lewis 1986"),
    Axiom("CLASSPOSSIBLE", "If properties are classes and distinct properties can have the same "
          "actual instances, the classes must also contain merely possible things, so modal "
          "realism is true.", "Cy ∧ Hk → Lr",
          lambda w: not (w["Cy"] and w["Hk"]) or w["Lr"],
          sources="Lewis 1986, sec. 1.5",
          proof="lean/AuditMetaphysics.lean: MetaAudit.CLASSPOSSIBLE"),
    Axiom("ACTUALISM", "Only actual things exist: there are no merely possible things, so modal "
          "realism is false.", "¬Lr", lambda w: not w["Lr"],
          sources="R. M. Adams 1974; Plantinga 1976"),
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"ONEOVERMANY"}): "ostrich nominalism: likeness needs no explaining, and properties "
                                "do not exist (Quine 1948; Devitt 1980)",
    frozenset({"PROPKINDS"}): "properties of some other kind",
    frozenset({"INSTRELATION"}): "realism about universals, bound to things without a relation "
                                 "(states of affairs: Armstrong 1997)",
    frozenset({"INSTREGRESS"}): "realism about universals, with a relation of instantiation: the "
                                "regress is harmless",
    frozenset({"TROPELIKENESS"}): "trope theory: the likeness of tropes is not primitive "
                                  "resemblance",
    frozenset({"RESEMBLANCEREGRESS"}): "trope theory: primitive resemblance is no universal "
                                       "(Williams 1953; Campbell 1990)",
    frozenset({"CLASSLIKENESS", "ACTUALISM"}): "class nominalism: properties are classes of "
                                               "actual and possible things, and some classes are "
                                               "natural without resemblance (Lewis 1983; Lewis "
                                               "1986)",
    frozenset({"CLASSLIKENESS", "COEXTENSION"}): "class nominalism over actual things: no two "
                                                 "properties have the same actual instances",
    frozenset({"CLASSLIKENESS", "CLASSPOSSIBLE"}): "class nominalism over actual things: classes "
                                                   "need not separate properties with the same "
                                                   "actual instances",
    # Resemblance nominalism keeps CLASSLIKENESS, denies that resemblance is a universal and
    # uses possible things for coextensive properties: a variant of trope theory's drop
    # (REJECTS below), since {RESEMBLANCEREGRESS} alone is already consistent.
    frozenset({"RESEMBLANCEREGRESS", "ACTUALISM"}): "resemblance nominalism: properties are classes "
                                                    "of resembling actual and possible things, and "
                                                    "resemblance is no universal (Rodriguez-Pereyra "
                                                    "2002)",
}
NAME = namer(LABELS)
# Claims the holders of a named view reject although keeping them is consistent; a key that
# holds its extras is a variant core (export.variant_drops).
REJECTS = {frozenset(k): frozenset(v) for k, v in [
    ({"RESEMBLANCEREGRESS", "ACTUALISM"}, {"ACTUALISM"}),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
