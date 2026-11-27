"""Hard problem cluster: the explanatory gap, zombie conceivability, and the
step from conceivability to possibility.

If physical truths say only how things are structured and how that
structure changes, they do not a priori entail that anything is
conscious: there is an explanatory gap, and a zombie is ideally
conceivable. The two-dimensional argument takes this to possibility,
unless physical things have intrinsic natures that physics leaves out
(Russellian monism). Type-A physicalism denies the gap (no hard problem);
type-B physicalism accepts it but denies possibility; illusionism denies
consciousness, and the meta-problem supports it.

Type-B physicalism meets the master argument: if consciousness is
physical and a zombie conceivable, phenomenal concepts must explain the
gap, but no account of them both explains it and is physically
explained (atom Qx).

Imports QUALIA (atom Q) from mind, and ZOMBIE and PHYSICALISM (atoms Aq,
N) from machine_minds. Run: uv run hard_problem.py
"""
import machine_minds
import mind
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster


def _get(cluster, axiom_id):
    return next(a for a in cluster.AXIOMS if a.id == axiom_id)


ATOMS = atoms("Q", "Sz", "Xh", "Aq", "N", "Mm", "Qm", "Qj", "Qx")

AXIOMS = [
    _get(mind, "QUALIA"),
    Axiom("STRUCTURE", "Physical truths say only how things are structured and how that "
          "structure changes.", "Sz", lambda w: w["Sz"],
          sources="Russell 1927; Chalmers 2003"),
    Axiom("GAPARGUMENT", "Truths about structure and change never a priori entail that anything "
          "is conscious; so if consciousness exists, there is an explanatory gap, and a zombie is "
          "ideally conceivable.", "Q ∧ Sz → Xh",
          lambda w: not (w["Q"] and w["Sz"]) or w["Xh"],
          sources="Levine 1983; Chalmers 1995; Chalmers 2003",
          proof="lean/AuditMind.lean: MindAudit.GAPARGUMENT"),
    Axiom("CONCEIVEPOSSIBLE", "If a zombie is ideally conceivable, it is possible, unless physical "
          "things have intrinsic natures, left out by physics, on which consciousness rests "
          "(two-dimensional argument).", "Xh → Aq ∨ Mm",
          lambda w: not w["Xh"] or w["Aq"] or w["Mm"],
          sources="Chalmers 2002; Chalmers 2009",
          proof="lean/AuditMind.lean: MindAudit.CONCEIVEPOSSIBLE"),
    _get(machine_minds, "ZOMBIE"),
    _get(machine_minds, "PHYSICALISM"),
    Axiom("NOINTRINSICNATURES", "Consciousness does not rest on intrinsic natures of physical "
          "things that physics leaves out.", "¬Mm", lambda w: not w["Mm"]),
    Axiom("METAPROBLEM", "Our judgments that consciousness is hard to explain have a complete "
          "physical and functional explanation in which consciousness plays no part (the "
          "meta-problem has a solution; contested).", "Qm", lambda w: w["Qm"],
          sources="Chalmers 2018"),
    Axiom("DEBUNKING", "If so, those judgments give no reason to believe that consciousness "
          "exists.", "Qm → ¬Qj", lambda w: not w["Qm"] or not w["Qj"],
          sources="Frankish 2016; stated and resisted in Chalmers 2018",
          proof="lean/AuditMind.lean: MindAudit.DEBUNKING"),
    Axiom("NOREASONNOQ", "If our judgments give no reason to believe that consciousness exists, "
          "consciousness does not exist (contested).", "¬Qj → ¬Q",
          lambda w: w["Qj"] or not w["Q"],
          sources="Frankish 2016",
          proof="lean/AuditMind.lean: MindAudit.NOREASONNOQ"),
    Axiom("PHENOMENALCONCEPTS", "If consciousness exists and is physical, yet a zombie is ideally "
          "conceivable, phenomenal concepts explain the gap.", "Q ∧ ¬N ∧ Xh → Qx",
          lambda w: not (w["Q"] and not w["N"] and w["Xh"]) or w["Qx"],
          sources="Loar 1990; Papineau 2002",
          proof="lean/AuditMind.lean: MindAudit.PHENOMENALCONCEPTS"),
    Axiom("MASTERARGUMENT", "No account of phenomenal concepts both explains the gap and is itself "
          "physically explained.", "¬Qx", lambda w: not w["Qx"],
          sources="Chalmers 2007"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "QUALIA": "illusionism: no hard problem, only the problem of the illusion (Frankish 2016)",
    "STRUCTURE": "physical truths say more than structure and change",
    "GAPARGUMENT": "type-A physicalism: no explanatory gap, so zombies are inconceivable and there "
                   "is no hard problem (Dennett 1991; Lewis 1994)",
    "CONCEIVEPOSSIBLE": "type-B physicalism: a hard problem, and zombies conceivable but not "
                        "possible (Loar 1990; Hill & McLaughlin 1999; Papineau 2002)",
    "ZOMBIE": "zombies possible, yet consciousness physical",
    "PHYSICALISM": "dualism: a hard problem, and zombies are possible (Chalmers 1996)",
    "NOINTRINSICNATURES": "monism about intrinsic natures: consciousness rests on the intrinsic natures of "
                          "physical things (Russell 1927; Goff 2017)",
    "METAPROBLEM": "our judgments about consciousness have no complete functional explanation",
    "DEBUNKING": "a functional explanation of our judgments does not debunk them "
                 "(Chalmers 2018)",
    "NOREASONNOQ": "consciousness exists though our judgments give no reason to believe it",
    "PHENOMENALCONCEPTS": "the gap needs no explanation by phenomenal concepts",
    "MASTERARGUMENT": "phenomenal concept strategy: phenomenal concepts explain the gap in "
                      "physical terms (Loar 1990; Papineau 2002; Balog 2012)",
}.items()}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
