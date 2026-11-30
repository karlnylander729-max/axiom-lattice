"""Capitalism and socialism cluster: the calculation argument,
exploitation, freedom between consenting adults and the camping trip.

Shares atom Ow (self-ownership) with the self-ownership cluster: the
exploitation charge rests on self-ownership, which also supports the
freedom argument against socialism. Run: uv run capitalism.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Sl", "Ay", "Xp", "Ow", "Sd")

AXIOMS = [
    Axiom("CALCULATION", 'Socialism is not achievable on a large scale.', "¬Ay", lambda w: not w["Ay"],
          sources="Mises 1920; Hayek 1945"),
    Axiom("PREFERACHIEVABLE", "We ought to prefer socialism only if it is achievable on a large "
          "scale.", "Sl → Ay", lambda w: not w["Sl"] or w["Ay"],
          proof="lean/AuditSocial.lean: Justice.PREFERACHIEVABLE"),
    Axiom("EXPLOITATION", "Capitalism exploits workers: capitalists wrongly take part of "
          "the economic value that workers produce.", "Xp", lambda w: w["Xp"],
          sources="Marx 1867"),
    Axiom("EXPLOITSOCIALISM", "If capitalism exploits workers, we ought to prefer socialism.",
          "Xp → Sl", lambda w: not w["Xp"] or w["Sl"],
          proof="lean/AuditSocial.lean: Justice.EXPLOITSOCIALISM"),
    Axiom("EXPLOITOWN", "Taking part of what workers produce wrongs them only if they own their "
          "own labour, so the exploitation charge rests on self-ownership.", "Xp → Ow",
          lambda w: not w["Xp"] or w["Ow"],
          sources="Cohen 1995",
          proof="lean/AuditSocial.lean: Justice.EXPLOITOWN"),
    Axiom("CONSENTINGADULTS", "Self-owners may freely trade and hire one another, which "
          "socialism must forbid (capitalist acts between consenting adults); so if people own "
          "themselves, we ought not to prefer socialism (contested by left-libertarians).", "Ow → ¬Sl",
          lambda w: not w["Ow"] or not w["Sl"],
          sources="Nozick 1974",
          proof="lean/AuditSocial.lean: Justice.CONSENTINGADULTS"),
    Axiom("CAMPINGTRIP", "Socialist principles of equality and community are desirable: on a "
          "camping trip, people rightly share by them, not by market exchange.", "Sd",
          lambda w: w["Sd"],
          sources="Cohen 2009"),
    Axiom("DESIRABLEPREFER", "If socialist principles are desirable, we ought to prefer "
          "socialism.", "Sd → Sl", lambda w: not w["Sd"] or w["Sl"],
          proof="lean/AuditSocial.lean: Justice.DESIRABLEPREFER"),
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"CALCULATION"}): "market socialism: socialism with markets is achievable "
                                "(Lange 1936; Roemer 1994)",
    frozenset({"PREFERACHIEVABLE"}): "socialism as an ideal, even if it is not now achievable "
                                     "(cf. Cohen 2009)",
    frozenset({"EXPLOITATION", "CAMPINGTRIP"}): "capitalism: freely agreed wage labour is not "
                                                "exploitation, and socialist principles are not "
                                                "desirable for a whole society (Nozick 1974; "
                                                "Brennan 2014)",
    frozenset({"EXPLOITATION", "DESIRABLEPREFER"}): "capitalism: freely agreed wage labour is not "
                                                    "exploitation, and desirable principles do not "
                                                    "fix the choice of economy",
    frozenset({"EXPLOITSOCIALISM", "CAMPINGTRIP"}): "capitalism despite exploitation: socialist "
                                                    "principles are not desirable for a whole "
                                                    "society",
    frozenset({"EXPLOITSOCIALISM", "DESIRABLEPREFER"}): "capitalism despite exploitation and "
                                                        "desirable socialist principles: "
                                                        "socialism is not achievable",
}
MODIFIERS = {
    "EXPLOITOWN": "exploitation wrongs workers because the means of production are unequally "
                  "owned, not because of self-ownership (Roemer 1982; Roemer 1985)",
    "CONSENTINGADULTS": "self-ownership does not rule out socialism, given joint ownership "
                        "of the world (Cohen 1995)",
    "EXPLOITATION": "the case rests on equality and community, not on exploitation",
}
NAME = namer(LABELS, MODIFIERS)
# Recognised views, keyed by the axioms they drop; a position joins the cores it is made of.
CORES = {frozenset(k): v for k, v in [
    ({"CALCULATION"}, "market socialism: socialism with markets is achievable (Lange 1936; "
                      "Roemer 1994)"),
    ({"PREFERACHIEVABLE"}, "socialism as an ideal, even if it is not now achievable "
                           "(cf. Cohen 2009)"),
    ({"EXPLOITATION"}, "the community argument for socialism: the case rests on equality and "
                       "community, not on exploitation (Cohen 2009)"),
    ({"EXPLOITOWN"}, "the unequal-ownership account of exploitation: exploitation wrongs workers "
                     "because the means of production are unequally owned, not because of "
                     "self-ownership (Roemer 1982; Roemer 1985)"),
    ({"CONSENTINGADULTS"}, "joint ownership of the world: self-ownership does not rule out "
                           "socialism, given joint ownership of the world (Cohen 1995)"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
