"""Abortion cluster: the future-like-ours argument, the personhood view and
the violinist. The violinist argument concludes that abortion is permissible
after rape or failed contraception (atom Bf) and, with the Good Samaritan
point, in most cases (atom By), not that it is permissible in every case, whatever the
reason (atom Bp).

Shares ANIMAL (atom Ab) with personal identity, and atom Fl with eating
animals. Run: uv run abortion.py
"""
import identity
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ANIMAL = next(a for a in identity.AXIOMS if a.id == "ANIMAL")

ATOMS = atoms("Bp", "Fl", "Ab", "Kf", "Pq", "Iw", "Bo", "Rn", "Bf", "By")

AXIOMS = [
    Axiom("PERMISSIBLE", "Abortion in the first trimester is permissible in every case, whatever "
          "the reason, and so it is permissible in most cases and when the pregnancy comes from "
          "rape or from sex with contraception that failed.",
          "Bp ∧ By ∧ Bf", lambda w: w["Bp"] and w["By"] and w["Bf"],
          proof="lean/AuditEthics.lean: EthLives.PERMISSIBLE"),
    Axiom("FUTURELIKEOURS", "Killing a being is seriously wrong when it deprives the being of a "
          "future like ours.", "Fl", lambda w: w["Fl"],
          sources="Marquis 1989"),
    Axiom("FLOFETUS", "If we are human animals, a fetus in the first trimester is one of us at "
          "an early stage, with a future like ours; so if depriving us of that future is "
          "seriously wrong, killing it is.", "Fl ∧ Ab → Kf",
          lambda w: not (w["Fl"] and w["Ab"]) or w["Kf"],
          sources="Marquis 1989; cf. McMahan 2002",
          proof="lean/AuditEthics.lean: EthLives.FLOFETUS"),
    ANIMAL,
    Axiom("KILLWRONG", "If killing the fetus is seriously wrong, abortion in the first trimester "
          "is not permissible in every case, whatever the reason.",
          "Kf → ¬Bp", lambda w: not w["Kf"] or not w["Bp"],
          proof="lean/AuditEthics.lean: EthLives.KILLWRONG"),
    Axiom("KILLWRONGCASES", "If killing the fetus is seriously wrong, abortion is impermissible "
          "even when the pregnancy comes from rape or from sex with contraception that failed.",
          "Kf → ¬Bf", lambda w: not w["Kf"] or not w["Bf"],
          proof="lean/AuditEthics.lean: EthLives.KILLWRONGCASES"),
    Axiom("PERSONVIEW", "Only beings who are self-conscious and can reason have a right to life "
          "(personhood view).", "Pq", lambda w: w["Pq"],
          sources="Tooley 1972; Warren 1973"),
    Axiom("PERSONFETUS", "If only beings who are self-conscious and can reason have a right to "
          "life, killing a fetus in the first trimester is not seriously wrong, since such a fetus "
          "is not self-conscious and cannot now reason.", "Pq → ¬Kf",
          lambda w: not w["Pq"] or not w["Kf"],
          sources="Warren 1973",
          proof="lean/AuditEthics.lean: EthLives.PERSONFETUS"),
    Axiom("PERSONINFANT", 'If only beings who are self-conscious and can reason have a right to life, killing a healthy newborn infant is not seriously wrong.', "Pq → ¬Iw", lambda w: not w["Pq"] or not w["Iw"],
          sources="Tooley 1972",
          proof="lean/AuditEthics.lean: EthLives.PERSONINFANT"),
    Axiom("NOINFANTICIDE", "Killing a healthy newborn infant is seriously wrong.", "Iw",
          lambda w: w["Iw"]),
    Axiom("VIOLINIST", "A right to life does not include a right to use another person's body.", "Bo", lambda w: w["Bo"],
          sources="Thomson 1971"),
    Axiom("BODYRIGHTS", "If so, abortion after rape or failed contraception is permissible even "
          "if the fetus has a right to life, unless the woman gave it a right to use her body.",
          "Bo ∧ ¬Rn → Bf", lambda w: not (w["Bo"] and not w["Rn"]) or w["Bf"],
          sources="Thomson 1971; Boonin 2003 extends the argument beyond these cases",
          proof="lean/AuditEthics.lean: EthLives.BODYRIGHTS"),
    Axiom("KILLWRONGMOST", "If killing the fetus is seriously wrong, abortion in the first "
          "trimester is impermissible in most cases.", "Kf → ¬By",
          lambda w: not w["Kf"] or not w["By"],
          proof="lean/AuditEthics.lean: EthLives.KILLWRONGMOST"),
    Axiom("GOODSAMARITAN", "If a right to life does not include a right to use another person's "
          "body, and sex with contraception does not give the fetus such a right, abortion in the first "
          "trimester is permissible in most cases: no one must give that much to save another.",
          "Bo ∧ ¬Rn → By", lambda w: not (w["Bo"] and not w["Rn"]) or w["By"],
          sources="Thomson 1971",
          proof="lean/AuditEthics.lean: EthLives.GOODSAMARITAN"),
    Axiom("PEOPLESEEDS", "Voluntary sex with contraception does not give the fetus a "
          "right to use the woman's body (people-seeds).", "¬Rn", lambda w: not w["Rn"],
          sources="Thomson 1971"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "PERMISSIBLE": "abortion in the first trimester is not permissible in every case",
    "FUTURELIKEOURS": "the wrong of killing is not the loss of a future",
    "FLOFETUS": "killing the fetus is not seriously wrong even if we are human animals and losing a future like ours makes killing seriously wrong",
    "ANIMAL": "we are not human animals (embodied minds: McMahan 2002; constitution: Baker "
              "2000)",
    "KILLWRONG": "killing the fetus can be seriously wrong while abortion is permissible "
                 "in every case",
    "KILLWRONGCASES": "killing the fetus can be seriously wrong without making abortion "
                      "impermissible after rape or failed contraception",
    "PERSONVIEW": "a right to life without self-consciousness",
    "PERSONFETUS": "the fetus counts as a potential person",
    "PERSONINFANT": "killing newborns is wrong for reasons other than a right to life (Warren "
                    "1973, Postscript)",
    "NOINFANTICIDE": "killing newborns is not seriously wrong (Tooley 1972)",
    "VIOLINIST": "unplugging the violinist is wrong",
    "BODYRIGHTS": "pregnancy differs: abortion kills, unplugging lets die",
    "PEOPLESEEDS": "voluntary sex with contraception gives the fetus a right to her body "
                   "(responsibility objection)",
    "KILLWRONGMOST": "killing the fetus can be seriously wrong without making abortion "
                     "impermissible in most cases",
    "GOODSAMARITAN": "bodily rights reach rape and failed contraception, not most cases",
}.items()}
LABELS[frozenset({"KILLWRONG", "KILLWRONGCASES", "KILLWRONGMOST"})] = (
    "abortion is permissible in every case, whatever the reason, even if killing the fetus is "
    "seriously wrong (cf. Boonin 2003)")
LABELS[frozenset({"PERMISSIBLE", "KILLWRONGCASES", "KILLWRONGMOST"})] = (
    "abortion is permissible in most cases and after rape or failed contraception, even if "
    "killing the fetus is seriously wrong, though not in every case (Thomson 1971)")
LABELS[frozenset({"PERMISSIBLE", "KILLWRONGCASES", "GOODSAMARITAN"})] = (
    "abortion is permissible after rape or failed contraception, even if killing the fetus is "
    "seriously wrong, though not in most cases (see Thomson 1971)")
# The time-relative interest account (McMahan 2002) gives up ANIMAL (we are embodied minds,
# not organisms) and FUTURELIKEOURS (the loss of a future matters by the time-relative
# interest in it). No maximal position drops both, so they are variant positions of the two
# personhood positions that already drop FUTURELIKEOURS (REJECTS below); each combines views.
LABELS[frozenset({"ANIMAL", "FUTURELIKEOURS", "NOINFANTICIDE"})] = (
    "we are not human animals, the wrong of killing is not the loss of a future, killing newborns "
    "is not seriously wrong")
LABELS[frozenset({"ANIMAL", "FUTURELIKEOURS", "PERSONINFANT"})] = (
    "we are not human animals, the wrong of killing is not the loss of a future, killing newborns "
    "is wrong for reasons other than a right to life")
NAME = namer(LABELS)
# Recognised views, keyed by the axioms they drop; a position joins the cores it is made of.
CORES = {frozenset(k): v for k, v in [
    ({"PERMISSIBLE", "PERSONVIEW"}, "the future-like-ours argument against abortion (Marquis 1989)"),
    ({"BODYRIGHTS", "GOODSAMARITAN"}, "the killing versus letting die objection (Finnis 1973)"),
    ({"PEOPLESEEDS"}, "the responsibility objection to the violinist argument (Beckwith "
                      "2007; see Warren 1973)"),
    ({"PERMISSIBLE", "KILLWRONGCASES", "GOODSAMARITAN"}, "an exception for rape and failed "
                                                         "contraception, from bodily rights (see "
                                                         "Thomson 1971)"),
    # Thomson argues for most cases, not for every case; Boonin extends the argument to all
    # early abortions.
    ({"PERMISSIBLE", "KILLWRONGCASES", "KILLWRONGMOST", "PERSONVIEW"},
     "the bodily rights argument: even a right to life gives no right to use another's body, so "
     "abortion is permissible in most cases (Thomson 1971)"),
    ({"KILLWRONG", "KILLWRONGCASES", "KILLWRONGMOST", "PERSONVIEW"},
     "the bodily rights argument extended to all early abortions (Boonin 2003)"),
    ({"FUTURELIKEOURS", "NOINFANTICIDE"}, "the personhood view, which allows infanticide "
                                          "(Tooley 1972)"),
    ({"FUTURELIKEOURS", "PERSONINFANT"}, "the personhood view, with infanticide wrong for other "
                                         "reasons (Warren 1973)"),
    ({"PERMISSIBLE", "PERSONFETUS", "PERSONINFANT"}, "the substance view: the fetus has the root "
                                                     "ability to reason (Lee 1996; Beckwith 2007)"),
    ({"ANIMAL", "FUTURELIKEOURS"}, "the time-relative interest account (McMahan 2002)"),
    ({"NOINFANTICIDE"}, "after-birth abortion: killing newborns is not seriously wrong (Tooley "
                        "1972; Giubilini and Minerva 2013)"),
]}

REJECTS = {frozenset(k): frozenset({"ANIMAL"}) for k in [
    {"ANIMAL", "FUTURELIKEOURS", "NOINFANTICIDE"},
    {"ANIMAL", "FUTURELIKEOURS", "PERSONINFANT"},
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
