"""Theology in public life cluster: whether citizens and lawmakers may support laws for theological
reasons alone (public reason and the integrity objection), whether a country may have an
established church, and whether the government ought to fund faith schools (state neutrality and
the parents' right).

All its claims are values: whether faith schools get better results only because of whom they
admit, and whether they divide children, are in the reasons, not claims. «Permissible» and
«wrong» are moral words: the question is what is right, not what the law of some country now says.
The claims speak of theology, faith and beliefs about God, never of the existence of God: a
theological reason is one that rests on such a belief, whether or not the belief is true.

Imports PARENTSRIGHT (atom Vj) from school choice (social media and children shares it).
NEUTRALITY (atom He) lives here; marriage and family policy imports it.
Run: uv run public_theology.py
"""
import school_choice
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

PARENTSRIGHT = next(a for a in school_choice.AXIOMS if a.id == "PARENTSRIGHT")

ATOMS = atoms("Qq", "Qy", "Tn", "He", "Vx", "Xw", "Vj")

AXIOMS = [
    Axiom("THEOLOGYLAWS", "It is permissible for citizens and lawmakers to support a law that binds "
          "everyone for theological reasons alone.", "Qq", lambda w: w["Qq"],
          sources="Wolterstorff 1997; Eberle 2002; criticized by Audi 2000"),
    Axiom("PUBLICREASON", "Laws that bind everyone ought to be supported only by reasons that every "
          "reasonable citizen can accept, whatever their beliefs about God (public reason).", "Qy",
          lambda w: w["Qy"],
          sources="Audi 2000; cf. Rawls 1997; criticized by Wolterstorff 1997"),
    Axiom("PUBLICBAR", "If laws that bind everyone ought to be supported only by reasons that every "
          "reasonable citizen can accept, it is wrong for citizens and lawmakers to support such a "
          "law for theological reasons alone: some reasonable citizens do not accept them.",
          "Qy → ¬Qq", lambda w: not w["Qy"] or not w["Qq"],
          sources="Audi 2000",
          proof="lean/AuditSociety.lean: Faith.PUBLICBAR"),
    Axiom("INTEGRITY", "Asking citizens to support laws only for reasons that others can accept "
          "wrongs those whose most basic reasons are theological reasons: it asks them to leave out "
          "of public life the beliefs by which they live.", "Tn", lambda w: w["Tn"],
          sources="Wolterstorff 1997; criticized by Audi 2000"),
    Axiom("INTEGRITYLAW", "If asking citizens to support laws only for reasons that others can accept "
          "wrongs those whose most basic reasons are theological reasons, it is permissible for "
          "citizens and lawmakers to support a law that binds everyone for theological reasons "
          "alone.", "Tn → Qq", lambda w: not w["Tn"] or w["Qq"],
          sources="Wolterstorff 1997",
          proof="lean/AuditSociety.lean: Faith.INTEGRITYLAW"),
    Axiom("NEUTRALITY", "The government ought to favour none of the views of the good life that its "
          "citizens hold, including their beliefs about God, over the others (state neutrality).",
          "He", lambda w: w["He"],
          sources="Rawls 1993; criticized by Raz 1986"),
    Axiom("ESTABLISHMENT", "It is permissible for a country to have an established church.", "Vx",
          lambda w: w["Vx"],
          sources="cf. Modood 1994"),
    Axiom("NEUTRALBAR", "If the government ought to favour none of the views of the good life that "
          "its citizens hold, including their beliefs about God, it is wrong for a country to have "
          "an established church: the law then favours one faith.", "He → ¬Vx",
          lambda w: not w["He"] or not w["Vx"],
          proof="lean/AuditSociety.lean: Faith.NEUTRALBAR"),
    Axiom("FAITHSCHOOLS", "The government ought to fund faith schools on the same terms as public "
          "schools.", "Xw", lambda w: w["Xw"]),
    PARENTSRIGHT,
    Axiom("PARENTSFAITH", "If parents have a right to choose how their own children are brought up "
          "and taught, including in the parents' own beliefs, the government ought to fund faith "
          "schools on the same terms as public schools: otherwise only parents who can pay fees can "
          "have their children taught in their faith.", "Vj → Xw",
          lambda w: not w["Vj"] or w["Xw"],
          proof="lean/AuditSociety.lean: Faith.PARENTSFAITH"),
    Axiom("NEUTRALSCHOOLS", "If the government ought to favour none of the views of the good life "
          "that its citizens hold, including their beliefs about God, it need not fund faith "
          "schools: public money would then pay for teaching a faith's beliefs as true.",
          "He → ¬Xw", lambda w: not w["He"] or not w["Xw"],
          proof="lean/AuditSociety.lean: Faith.NEUTRALSCHOOLS"),
]

# One name per dropped claim; a position joins the names of the claims it drops.
LABELS = {frozenset({k}): v for k, v in {
    "THEOLOGYLAWS": "it is wrong to support a law that binds everyone for theological reasons alone",
    "PUBLICREASON": "laws need not rest on reasons that every reasonable citizen can accept",
    "PUBLICBAR": "some theological reasons are ones that every reasonable citizen can accept",
    "INTEGRITY": "asking for reasons that others can accept does not wrong believers",
    "INTEGRITYLAW": "the burden on believers does not make laws on theological grounds alone permissible",
    "NEUTRALITY": "the government may favour some views of the good life over others",
    "ESTABLISHMENT": "it is wrong for a country to have an established church",
    "NEUTRALBAR": "an established church is consistent with state neutrality",
    "FAITHSCHOOLS": "the government need not fund faith schools on the same terms as public schools",
    "PARENTSRIGHT": "parents have no right to choose how their children are brought up and taught, the parents' own beliefs and values included, even within limits that protect the children from serious harm",
    "PARENTSFAITH": "a parents' right to choose does not call for funding faith schools on the same terms as public schools",
    "NEUTRALSCHOOLS": "funding the schools of every faith alike is neutral",
}.items()}
NAME = namer(LABELS)
# Recognised views, keyed by the claims they drop. The debate has two halves that share no claim:
# laws (public reason) and institutions (neutrality, an established church, faith schools). A name
# joins one view of each. The parents' answers are SIDE cores.
# Round 4: Habermas 2006 lets citizens argue from faith and puts the translation proviso on
# officials only. THEOLOGYLAWS joins citizens and lawmakers, so no view here matches him; the
# «wrongs believers» view has no source (the split is logged in ENCODING_REVIEW.md). Modood 1994
# rejects strict neutrality and defends a moderate, plural establishment: cf. on «no duty of
# neutrality», not on the view that calls an established church consistent with neutrality.
CORES = {frozenset(k): v for k, v in [
    ({"THEOLOGYLAWS", "INTEGRITY"}, "public reason: laws that bind everyone need reasons that every "
                                    "reasonable citizen can accept (Audi 2000; cf. Rawls 1997)"),
    ({"THEOLOGYLAWS", "INTEGRITYLAW"}, "public reason, though it wrongs believers who live "
                                       "by theological reasons"),
    ({"PUBLICREASON"}, "theological reasons may ground laws: laws need not rest on reasons that "
                       "every reasonable citizen can accept (Wolterstorff 1997; Eberle 2002)"),
    ({"PUBLICBAR"}, "theological reasons can be public reasons: some are ones that every reasonable "
                    "citizen can accept"),
    ({"NEUTRALITY"}, "no duty of neutrality: the government may favour a faith, with an established "
                     "church and funded faith schools (cf. Modood 1994)"),
    ({"NEUTRALBAR", "NEUTRALSCHOOLS"}, "neutrality with a public place for faith: an established "
                                       "church and the schools of every faith funded alike are "
                                       "consistent with neutrality"),
    ({"ESTABLISHMENT", "NEUTRALSCHOOLS"}, "even-handed neutrality: no established church, and the "
                                          "schools of every faith funded alike"),
    ({"ESTABLISHMENT", "FAITHSCHOOLS"}, "secular neutrality: no established church, and no duty to "
                                        "fund faith schools on the same terms as public schools"),
    ({"NEUTRALBAR", "FAITHSCHOOLS"}, "an established church consistent with neutrality, but no duty "
                                     "to fund faith schools on the same terms as public schools"),
]}
SIDE = {frozenset(k): v for k, v in [
    ({"PARENTSFAITH"}, "parents may choose faith schools, but public money need not follow on the "
                       "same terms"),
    ({"PARENTSRIGHT"}, "parents have no right to choose how their children are brought up and taught, the parents' own beliefs and values included, "
                         "even within limits that protect the children from serious harm"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
