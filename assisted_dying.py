"""Assisted dying cluster: autonomy and the harm principle, suffering that
care cannot relieve (mercy against palliative care), pressure on vulnerable
people despite safeguards, the sanctity of life, and killing versus letting
die.

Imports HARMPRINCIPLE (atom Zh) from free speech; drug laws share it too.
Shares atom Da (the doctrine of doing and allowing) with double effect:
EQUIVALENCEDDA bites only there (LINKS). The slippery slope enters as
PRESSURE: deaths that were not freely chosen. Run: uv run assisted_dying.py
"""
import free_speech
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

HARMPRINCIPLE = next(a for a in free_speech.AXIOMS if a.id == "HARMPRINCIPLE")

ATOMS = atoms("Ya", "Zh", "Yu", "Yb", "Yf", "Ye", "Da")

AXIOMS = [
    Axiom("LEGALDYING", "The law may not forbid assisted dying for adults of sound mind who are "
          "terminally ill and ask for it.", "¬Ya", lambda w: not w["Ya"],
          sources="Brock 1992; Dworkin et al. 1997"),
    HARMPRINCIPLE,
    Axiom("OWNLIFE", "If the government may limit liberty only to prevent harm to others, the "
          "law may not forbid assisted dying for adults of sound mind who are terminally ill and "
          "ask for it: their choice harms no one else.", "Zh → ¬Ya",
          lambda w: not w["Zh"] or not w["Ya"],
          sources="cf. Mill 1859; Brock 1992",
          proof="lean/AuditLiberty.lean: Dying.OWNLIFE"),
    Axiom("MERCY", "Some patients who are terminally ill suffer in ways that no care can relieve "
          "without ending their lives.", "Yu", lambda w: w["Yu"],
          sources="Brock 1992; Rachels 1986"),
    Axiom("MERCYLAW", "If some patients who are terminally ill suffer in ways that no care can "
          "relieve without ending their lives, the law may not forbid assisted dying.", "Yu → ¬Ya",
          lambda w: not w["Yu"] or not w["Ya"],
          sources="Rachels 1986; Brock 1992",
          proof="lean/AuditLiberty.lean: Dying.MERCYLAW"),
    Axiom("PRESSURE", "Even with safeguards, a law that allows assisted dying would lead some "
          "vulnerable people, such as the old, the disabled or the poor, to end their lives under "
          "pressure.", "Yb", lambda w: w["Yb"],
          sources="Kamisar 1958; Keown 2002; Gorsuch 2006"),
    Axiom("PRESSUREBAN", "If, even with safeguards, a law that allows assisted dying would lead some "
          "vulnerable people to end their lives under pressure, the law may forbid assisted dying.",
          "Yb → Ya",
          lambda w: not w["Yb"] or w["Ya"],
          sources="Keown 2002",
          proof="lean/AuditLiberty.lean: Dying.PRESSUREBAN"),
    Axiom("SANCTITY", "Intentionally ending an innocent person's life is always wrong, even when "
          "that person asks for it (the sanctity of life).", "Yf", lambda w: w["Yf"],
          sources="Keown 2002; Gorsuch 2006"),
    Axiom("SANCTITYLAW", "If intentionally ending an innocent person's life is always wrong, even "
          "when that person asks for it, the law may forbid assisted dying.", "Yf → Ya",
          lambda w: not w["Yf"] or w["Ya"],
          sources="Gorsuch 2006",
          proof="lean/AuditLiberty.lean: Dying.SANCTITYLAW"),
    Axiom("EQUIVALENCE", "Killing someone is not in itself morally worse than letting them die.",
          "Ye", lambda w: w["Ye"],
          sources="Rachels 1975"),
    Axiom("ACTIVEPASSIVE", "Letting a dying patient who asks to die do so, by stopping treatment, "
          "is permissible; so if killing is not in itself worse than letting die, intentionally "
          "ending an innocent person's life when that person asks for it is not always wrong.",
          "Ye → ¬Yf", lambda w: not w["Ye"] or not w["Yf"],
          sources="Rachels 1975",
          proof="lean/AuditLiberty.lean: Dying.ACTIVEPASSIVE"),
    Axiom("EQUIVALENCEDDA", "If killing someone is not in itself morally worse than letting them "
          "die, the duty not to kill one person does not outweigh the duty to save five others "
          "from death.", "Ye → ¬Da", lambda w: not w["Ye"] or not w["Da"],
          sources="cf. Rachels 1975",
          proof="lean/AuditLiberty.lean: Dying.EQUIVALENCEDDA"),
]

LINKS = {"EQUIVALENCEDDA": ("double_effect", "No view in this debate rejects it. It matters only "
                                               "beside the doctrine of doing and allowing.")}

# One name per dropped claim; a position joins the names of the claims it drops.
LABELS = {frozenset({k}): v for k, v in {
    "LEGALDYING": "the law may forbid assisted dying",
    "HARMPRINCIPLE": "harm to others is not the only ground for limiting liberty",
    "OWNLIFE": "a law that allows assisted dying harms others, so the harm principle does not protect it",
    "MERCY": "palliative care can relieve the suffering of the terminally ill without ending their lives",
    "MERCYLAW": "even suffering that no care can relieve does not oblige the law to allow assisted dying",
    "PRESSURE": "safeguards can keep vulnerable people from dying under pressure",
    "PRESSUREBAN": "the risk to vulnerable people does not justify a ban",
    "SANCTITY": "ending a life at its owner's request is not always wrong",
    "SANCTITYLAW": "even if ending such a life is wrong, the law may not forbid it",
    "EQUIVALENCE": "killing is in itself worse than letting die",
    "ACTIVEPASSIVE": "stopping treatment differs from killing in what is intended",
    "EQUIVALENCEDDA": "killing and letting die are alike, yet the duty not to kill outweighs saving five",
}.items()}
NAME = namer(LABELS)
# Recognised views, keyed by the claims they drop. The answers on pressure, on suffering and
# palliative care, on the harm principle and on killing versus letting die are SIDE cores (an also line) once a
# core names the view.
CORES = {frozenset(k): v for k, v in [
    ({"SANCTITY"}, "the autonomy and mercy view: helping a dying person who asks to die is not "
                   "always wrong, and the law may not forbid it (Rachels 1986; Brock 1992)"),
    ({"SANCTITYLAW"}, "the liberal view: ending a life at its owner's request is wrong, yet the "
                      "law may not forbid it (cf. Dworkin 1993)"),
    ({"LEGALDYING", "ACTIVEPASSIVE"}, "the sanctity of life, with intention as the test: "
                                      "intentional killing is always wrong, and stopping treatment "
                                      "is allowed only when death is not intended (Keown 2002; "
                                      "Gorsuch 2006)"),
    ({"LEGALDYING", "EQUIVALENCE"}, "the sanctity of life, with killing worse than letting die: "
                                    "intentional killing is always wrong, and stopping treatment "
                                    "only lets the disease take its course"),
    ({"LEGALDYING", "SANCTITY"}, "the vulnerability argument: assisted dying is not always wrong, "
                                 "but a law that allows it endangers others (Kamisar 1958)"),
]}
SIDE = {frozenset(k): v for k, v in [
    ({"HARMPRINCIPLE"}, "harm to others is not the only ground for limiting liberty"),
    ({"OWNLIFE"}, "a law that allows assisted dying harms others, so the harm principle does not "
                  "protect it"),
    ({"MERCY"}, "the palliative care view: care can relieve the suffering of the terminally ill "
                "without ending their lives"),
    ({"MERCYLAW"}, "even suffering that no care can relieve does not oblige the law to allow "
                   "assisted dying"),
    ({"PRESSURE"}, "safeguards work: no sign that vulnerable groups die more often under such laws "
                   "(Battin et al. 2007)"),
    ({"PRESSUREBAN"}, "the risk to vulnerable people does not justify a ban"),
    ({"EQUIVALENCE"}, "killing is in itself worse than letting die"),
    ({"ACTIVEPASSIVE"}, "stopping treatment differs from killing in what is intended"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
