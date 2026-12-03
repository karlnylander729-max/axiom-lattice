"""Social media and children cluster: whether the government ought to forbid social media
platforms to let children under sixteen have accounts.

Facts and values are separate claims. Whether heavy use of social media is one of the main causes
of the rise in teenage anxiety and depression (Zd), whether parents can keep their own children off
it without cutting them off from their friends (Cab), and whether an age limit can be enforced only
by making every user prove their age (Cac) are empirical. The values are the government's duty to
protect children (Caa), the parents' right (Vj) and children's right to take part in life online
(Cad).

Imports PARENTSRIGHT (atom Vj) from school choice (theology in public life shares it). The harm
principle (free speech) speaks of adults, so it is not imported; drug laws and assisted dying ask
about adults' choices. Run: uv run social_media.py
"""
import school_choice
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

PARENTSRIGHT = next(a for a in school_choice.AXIOMS if a.id == "PARENTSRIGHT")

ATOMS = atoms("Yk", "Zd", "Caa", "Vj", "Cab", "Cac", "Cad")

AXIOMS = [
    Axiom("ACCOUNTAGE", "The government ought to forbid social media platforms to let children under "
          "sixteen have accounts.", "Yk", lambda w: w["Yk"],
          sources="Haidt 2024"),
    Axiom("MEDIAHARM", "Heavy use of social media is one of the main causes of the rise in anxiety "
          "and depression among teenagers since about 2012.", "Zd", lambda w: w["Zd"],
          sources="Twenge 2017; Haidt 2024; criticized by Orben & Przybylski 2019; Odgers 2024"),
    Axiom("CHILDPROTECT", "The government has a duty to protect children from serious harm to their "
          "health, including their mental health, even when their parents allow what harms them.",
          "Caa", lambda w: w["Caa"],
          sources="cf. UN 1989"),
    Axiom("PROTECTLIMIT", "If heavy use of social media is one of the main causes of the rise in "
          "anxiety and depression among teenagers, and the government has a duty to protect children "
          "from serious harm to their health even when their parents allow it, the government ought "
          "to forbid social media platforms to let children under sixteen have accounts.",
          "Zd ∧ Caa → Yk", lambda w: not (w["Zd"] and w["Caa"]) or w["Yk"],
          sources="Haidt 2024",
          proof="lean/AuditSociety.lean: Media.PROTECTLIMIT"),
    PARENTSRIGHT,
    Axiom("PARENTSCAN", "Parents who choose to can keep their own children off social media, or limit "
          "their use of it, by settings on their phones and by family rules, without leaving them "
          "cut off from their friends.", "Cab", lambda w: w["Cab"],
          sources="denied by Haidt 2024"),
    Axiom("PARENTSBAR", "If parents have a right to choose how their own children are brought up, and "
          "parents who choose to can keep their children off social media without leaving them cut "
          "off from their friends, the government need not forbid social media platforms to let "
          "children under sixteen have accounts: the choice is the parents'.", "Vj ∧ Cab → ¬Yk",
          lambda w: not (w["Vj"] and w["Cab"]) or not w["Yk"],
          proof="lean/AuditSociety.lean: Media.PARENTSBAR"),
    Axiom("AGECHECKS", "An age limit for social media accounts can be enforced only by making every "
          "user, including adults, prove their age, e.g. by an identity document or a scan of their "
          "face.", "Cac", lambda w: w["Cac"]),
    Axiom("AGECHECKBAR", "If an age limit for social media accounts can be enforced only by making "
          "every user, including adults, prove their age, the government need not forbid social "
          "media platforms to let children under sixteen have accounts.", "Cac → ¬Yk",
          lambda w: not w["Cac"] or not w["Yk"],
          proof="lean/AuditSociety.lean: Media.AGECHECKBAR"),
    Axiom("CHILDVOICE", "Children of thirteen to fifteen have a right to take part in life online: to "
          "speak, to learn and to meet others there.", "Cad", lambda w: w["Cad"],
          sources="cf. UN 1989"),
    Axiom("VOICEBAR", "If children of thirteen to fifteen have a right to take part in life online, "
          "the government need not forbid social media platforms to let children under sixteen have "
          "accounts: such a ban would take away a right they have.", "Cad → ¬Yk",
          lambda w: not w["Cad"] or not w["Yk"],
          proof="lean/AuditSociety.lean: Media.VOICEBAR"),
]

# One name per dropped claim; a position joins the names of the claims it drops.
LABELS = {frozenset({k}): v for k, v in {
    "ACCOUNTAGE": "the government need not forbid accounts for children under sixteen",
    "MEDIAHARM": "social media is not one of the main causes of teenagers' anxiety and depression",
    "CHILDPROTECT": "protecting children's health against their parents' choices is not the government's duty",
    "PROTECTLIMIT": "a duty to protect children does not call for an age limit on social media",
    "PARENTSRIGHT": "parents have no right to choose how their children are brought up and taught, the parents' own beliefs and values included, even within limits that protect the children from serious harm",
    "PARENTSCAN": "parents cannot keep their children off social media alone without cutting them off",
    "PARENTSBAR": "the parents' right does not rule out an age limit on social media",
    "AGECHECKS": "an age limit can be enforced without making every user prove their age",
    "AGECHECKBAR": "checks on every user's age do not rule out an age limit",
    "CHILDVOICE": "children of thirteen to fifteen have no right to take part in life online",
    "VOICEBAR": "a right to take part in life online does not rule out an age limit",
}.items()}
NAME = namer(LABELS)
# Recognised views, keyed by the claims they drop. For an age limit: three answers to the parents'
# argument. Against: three answers to the harm argument. The answers on age checks and on
# children's right to take part online are SIDE cores (also lines). Haidt 2024 sits only on the
# version that grants children's right to take part online and denies that it, or checks on
# users' ages, rule out a limit (RSI round 3); the other versions show no source.
# Headline fairness (round 4): in SIDE each bridge comes before its claim, so the unsourced
# age-limit views lead, as Haidt's does, with the version that grants that a limit needs checks
# on every user's age and that children have a right to take part online.
CORES = {frozenset(k): v for k, v in [
    ({"PARENTSCAN", "VOICEBAR", "AGECHECKBAR"},
     "an age limit: parents cannot keep their own children off social media without cutting them off "
     "from their friends, so only a rule for all works (Haidt 2024)"),
    ({"PARENTSCAN"}, "an age limit: parents cannot keep their own children off social media without "
                     "cutting them off from their friends, so only a rule for all works"),
    ({"PARENTSBAR"}, "an age limit, whatever parents can do: the parents' right does not rule out a "
                     "law against serious harm"),
    ({"PARENTSRIGHT"}, "an age limit; parents have no right to choose how their children are brought "
                       "up and taught, the parents' own beliefs and values included, even within limits that protect the children from serious harm"),
    ({"ACCOUNTAGE", "MEDIAHARM"}, "no age limit: social media is not one of the main causes of "
                                "teenagers' anxiety and depression (Orben & Przybylski 2019; Odgers "
                                "2024)"),
    ({"ACCOUNTAGE", "PROTECTLIMIT"}, "no age limit, even if social media harms teenagers: a duty to "
                                   "protect them does not call for one"),
    ({"ACCOUNTAGE", "CHILDPROTECT"}, "no age limit: protecting children's health against their "
                                   "parents' choices is not the government's duty"),
    # Round 6 symmetry: versions of the no-limit views whose holders also reject the parents'
    # right (no source).
    ({"ACCOUNTAGE", "MEDIAHARM", "PARENTSRIGHT"}, "no age limit: social media is not one of the "
                                                  "main causes of teenagers' anxiety and depression"),
    ({"ACCOUNTAGE", "PROTECTLIMIT", "PARENTSRIGHT"}, "no age limit, even if social media harms "
                                                     "teenagers: a duty to protect them does not "
                                                     "call for one"),
    ({"ACCOUNTAGE", "CHILDPROTECT", "PARENTSRIGHT"}, "no age limit: protecting children's health "
                                                     "against their parents' choices is not the "
                                                     "government's duty"),
]}
SIDE = {frozenset(k): v for k, v in [
    ({"AGECHECKBAR"}, "checks on every user's age do not rule out an age limit"),
    ({"AGECHECKS"}, "an age limit can be enforced without making every user prove their age"),
    ({"VOICEBAR"}, "a right to take part in life online does not rule out an age limit"),
    ({"CHILDVOICE"}, "children of thirteen to fifteen have no right to take part in life online"),
]}
# Haidt's core holds two SIDE claims; ALSO keeps their lines under it.
ALSO = {frozenset({"PARENTSCAN", "VOICEBAR", "AGECHECKBAR"}):
        (SIDE[frozenset({"AGECHECKBAR"})], SIDE[frozenset({"VOICEBAR"})]),
        **{frozenset({"ACCOUNTAGE", c, "PARENTSRIGHT"}): (LABELS[frozenset({"PARENTSRIGHT"})],)
           for c in ["MEDIAHARM", "PROTECTLIMIT", "CHILDPROTECT"]}}
# Round 6 symmetry: the age-limit views have versions that reject the parents' right; a no-limit
# view keeps it only because keeping it is consistent. Holders who reject it (they oppose a limit
# for other reasons) get a variant core each (export.variant_drops).
REJECTS = {frozenset({"ACCOUNTAGE", c, "PARENTSRIGHT"}): frozenset({"PARENTSRIGHT"})
           for c in ["MEDIAHARM", "PROTECTLIMIT", "CHILDPROTECT"]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
