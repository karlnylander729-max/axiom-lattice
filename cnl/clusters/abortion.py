"""Atlas English for the abortion cluster."""
from cnl.lexicon import N, A, V2, V3, V1modal, add

N("fetus", "fetuses"); N("abortion"); N("pregnancy", "pregnancies"); N("rape")
N("sex with contraception"); N("sex with failed contraception")
N("infant"); N("woman", "women"); N("animal")
N("future like ours", "futures like ours")
N("right to life", "rights to life")
N("right to use the body of another person", "rights to use the body of another person")
A("first-trimester"); A("seriously wrong"); A("healthy"); A("newborn")
A("self-conscious"); A("voluntary")
V1modal("can", "cannot", "reason")
V2("kill"); V2("end"); V2(("come", "came", "come"), "from"); V2("include"); V2("carry")
V3("deprive", "of")
add("have a right to use the body of", "V2", 'v2 haveV "a right to use the body of"')

_KF = "every first-trimester fetus is such that killing that fetus is seriously wrong"
_NOTKF = "every first-trimester fetus is such that killing that fetus is not seriously wrong"
_BP = "every first-trimester abortion is permissible"
_BY = "most first-trimester abortions are permissible"
_CASE = ("first-trimester abortion that ends some pregnancy that is such that either that "
         "pregnancy comes from some rape or that pregnancy comes from some sex with failed "
         "contraception")
_BF = f"every {_CASE} is permissible"
_PQ = "only self-conscious beings that can reason have some right to life"
_BO = "no right to life includes some right to use the body of another person"
_NOTRN = ("no first-trimester fetus that comes from some voluntary sex with contraception has a "
          "right to use the body of the woman that carries that fetus")
_FL = ("every being is such that if killing that being deprives that being of some future like "
       "ours, then killing that being is seriously wrong")
_AB = "we are human animals"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "PERMISSIBLE": _s(_BP),
    "FUTURELIKEOURS": _s(_FL),
    "FLOFETUS": f"If {_AB} and {_FL}, then {_KF}.",
    "KILLWRONG": f"If {_KF}, then not {_BP}.",
    "KILLWRONGCASES": f"If {_KF}, then no {_CASE} is permissible.",
    "PERSONVIEW": _s(_PQ),
    "PERSONFETUS": f"If {_PQ}, then {_NOTKF}.",
    "PERSONINFANT": f"If {_PQ}, then every healthy newborn infant is such that killing that "
                    "infant is not seriously wrong.",
    "NOINFANTICIDE": "Every healthy newborn infant is such that killing that infant is "
                     "seriously wrong.",
    "VIOLINIST": _s(_BO),
    "BODYRIGHTS": f"If {_BO} and {_NOTRN}, then {_BF}.",
    "KILLWRONGMOST": f"If {_KF}, then most first-trimester abortions are not permissible.",
    "GOODSAMARITAN": f"If {_BO} and {_NOTRN}, then {_BY}.",
    "PEOPLESEEDS": _s(_NOTRN),
}

ARGUMENTS = {
    "PERMISSIBLE": [_s(_BP), "Some first-trimester abortion exists.", f"so, {_BY} and {_BF}."],
    "FLOFETUS": [
        f"If {_AB}, then every first-trimester fetus is such that killing that fetus deprives "
        "that fetus of some future like ours.",
        "Every first-trimester fetus is a being.",
        f"so, if {_AB} and {_FL}, then {_KF}.",
    ],
    "PERSONFETUS": [
        "No first-trimester fetus is self-conscious.",
        "No first-trimester fetus can reason.",
        "Every being is such that if killing that being is seriously wrong, then that being "
        "has some right to life.",
        "Every first-trimester fetus is a being.",
        f"so, if {_PQ}, then {_NOTKF}.",
    ],
}

HIDDEN = {
    "FETUSEXISTS": "Some first-trimester fetus exists.",
    "INFANTEXISTS": "Some healthy newborn infant exists.",
    "HARDCASEEXISTS": f"Some {_CASE} exists.",
}

NOTES = {
    "PERMISSIBLE": "The claim is the first conjunct ('permissible in every case, whatever the "
                   "reason' = every first-trimester abortion). The 'and so' parts (most cases; "
                   "rape or failed contraception) go to ARGUMENTS. 'Most' needs a premise the "
                   "original leaves out: some first-trimester abortion exists.",
    "FUTURELIKEOURS": "'when it deprives' becomes a conditional inside 'every being is such "
                      "that'. 'killing that being' is an act type; it is the same term as "
                      "'killing that fetus' (same shape), so FLOFETUS can use it.",
    "FLOFETUS": "Claim = the 'so' conclusion; 'if depriving us of that future is seriously "
                "wrong' is read as FUTURELIKEOURS (the atom layer's Fl). The reasons go to "
                "ARGUMENTS; 'one of us at an early stage' becomes 'is a being' plus 'killing "
                "that fetus deprives that fetus of some future like ours'. The atom layer uses "
                "Fl for both the general principle and 'depriving us is wrong'.",
    "KILLWRONGCASES": "'impermissible even when ...' becomes 'no ... is permissible'. 'from "
                      "sex with contraception that failed' becomes 'from some sex with failed "
                      "contraception'.",
    "PERSONVIEW": "'have a right to life' becomes 'have some right to life'. The label "
                  "'personhood view' is dropped. 'can reason' is one lexical predicate (an "
                  "ability), not the possibility operator.",
    "PERSONFETUS": "The 'since' reason goes to ARGUMENTS. The argument needs an unstated "
                   "bridge: killing a being is seriously wrong only if that being has a right "
                   "to life. 'cannot now reason' loses 'now' (no tense on abilities).",
    "PERSONINFANT": "Read as a universal over healthy newborn infants.",
    "VIOLINIST": "Rights are objects: 'a right to life does not include ...' becomes 'no right "
                 "to life includes some right to use the body of another person'.",
    "BODYRIGHTS": "'If so' is replaced by the VIOLINIST sentence. 'even if the fetus has a "
                  "right to life' is concessive and is dropped (it adds no truth condition). "
                  "'unless the woman gave it a right to use her body' is read as the "
                  "PEOPLESEEDS sentence, as the atom layer does (atom Rn). That narrows it: "
                  "the original condition is per case (also rape cases), the sentence used is "
                  "about fetuses from voluntary sex with contraception.",
    "GOODSAMARITAN": "The reason 'no one must give that much to save another' is dropped; "
                     "it does not connect to the conclusion without further premises.",
    "PEOPLESEEDS": "'give the fetus a right' becomes 'the fetus has a right' (the act of "
                   "giving is dropped). The label 'people-seeds' is dropped. 'the woman' "
                   "becomes 'the woman that carries that fetus'.",
    "FETUSEXISTS": "Hidden: PERSONFETUS says of every first-trimester fetus that killing it is "
                   "not seriously wrong; FLOFETUS says the opposite. They conflict only if "
                   "some such fetus exists. The atom layer (Kf vs ¬Kf) assumes it.",
    "INFANTEXISTS": "Hidden: PERSONINFANT and NOINFANTICIDE conflict only if some healthy "
                    "newborn infant exists.",
    "HARDCASEEXISTS": "Hidden: 'every such abortion is permissible' (BODYRIGHTS) and 'no such "
                      "abortion is permissible' (KILLWRONGCASES) conflict only if some "
                      "abortion after rape or failed contraception exists.",
    "NEWCONFLICTS": "Checked by hand with ANIMAL as 'We are human animals.' (the check skips "
                    "conflicts that use ANIMAL: identity has no file yet). All 7 atom conflicts "
                    "are reproduced. New in FOL: BODYRIGHTS or GOODSAMARITAN with VIOLINIST, "
                    "KILLWRONGCASES or KILLWRONGMOST, PERSONVIEW, PERSONFETUS and the "
                    "FLOFETUS chain, without PEOPLESEEDS. Kf and its negation together say no "
                    "first-trimester fetus exists; then the PEOPLESEEDS sentence is true "
                    "vacuously. Real given the words, but it shows a missing link: an abortion "
                    "ends a pregnancy of some fetus.",
}
