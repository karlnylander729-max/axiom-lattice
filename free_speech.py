"""Free speech cluster: the harm principle, offence, hate speech, the
marketplace of ideas, the misuse of a ban, and private platforms.

Shares atom Zh (the harm principle) with assisted dying and drug laws.
Two questions: may the law ban hate speech (harm or only offence; more
speech or a ban; who decides what counts as hate speech), and may large
platforms remove lawful posts (a private company or the public square).
Run: uv run free_speech.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Za", "Zb", "Zh", "Zc", "Zg", "Ze", "Zf")

AXIOMS = [
    Axiom("BANHATE", "The law may ban hate speech.", "Za", lambda w: w["Za"],
          sources="Waldron 2012; Delgado 1982"),
    Axiom("HATEHARMS", "Hate speech harms the people it targets: it does more than offend them.",
          "Zb", lambda w: w["Zb"],
          sources="Matsuda 1989; Waldron 2012"),
    Axiom("OFFENCEONLY", "Hate speech does not harm the people it targets: at most it offends "
          "them.", "¬Zb", lambda w: not w["Zb"]),
    Axiom("HARMPRINCIPLE", "The government may limit the liberty of adults only to prevent harm "
          "to others (the harm principle).", "Zh", lambda w: w["Zh"],
          sources="Mill 1859; Feinberg 1984"),
    Axiom("HARMONLY", "If the government may limit liberty only to prevent harm to others, and "
          "hate speech does not harm the people it targets, the law may not ban hate speech.",
          "Zh ∧ ¬Zb → ¬Za", lambda w: not (w["Zh"] and not w["Zb"]) or not w["Za"],
          sources="Mill 1859; cf. Feinberg 1985",
          proof="lean/AuditLiberty.lean: Speech.HARMONLY"),
    Axiom("MARKETPLACE", "In open debate, true views tend in time to win out over false ones (the "
          "marketplace of ideas).", "Zc", lambda w: w["Zc"],
          sources="Mill 1859; Holmes 1919"),
    Axiom("MOREHATE", "If true views tend to win out in open debate, the law may not ban hate "
          "speech: the answer to it is more speech.", "Zc → ¬Za",
          lambda w: not w["Zc"] or not w["Za"],
          sources="Brandeis 1927; Strossen 2018",
          proof="lean/AuditLiberty.lean: Speech.MOREHATE"),
    Axiom("MISUSE", "A law against hate speech would in time be used to silence views that are "
          "only unpopular.", "Zg", lambda w: w["Zg"],
          sources="Schauer 1982; Strossen 2018"),
    Axiom("MISUSEBAN", "If a law against hate speech would in time be used to silence views that "
          "are only unpopular, the law may not ban hate speech.", "Zg → ¬Za",
          lambda w: not w["Zg"] or not w["Za"],
          sources="Strossen 2018",
          proof="lean/AuditLiberty.lean: Speech.MISUSEBAN"),
    Axiom("PLATFORMRULES", "It is permissible for large social media platforms to remove lawful "
          "posts for the views they express.", "Ze", lambda w: w["Ze"]),
    Axiom("PUBLICSQUARE", "A few large social media platforms are now the main place of public "
          "debate.", "Zf", lambda w: w["Zf"]),
    Axiom("SQUARERULE", "If a few large social media platforms are the main place of public "
          "debate, it is not permissible for them to remove lawful posts for the views they "
          "express.", "Zf → ¬Ze",
          lambda w: not w["Zf"] or not w["Ze"],
          proof="lean/AuditLiberty.lean: Speech.SQUARERULE"),
]

# One name per dropped claim; a position joins the names of the claims it drops.
LABELS = {frozenset({k}): v for k, v in {
    "BANHATE": "the law may not ban hate speech",
    "HATEHARMS": "hate speech only offends",
    "OFFENCEONLY": "hate speech does harm",
    "HARMPRINCIPLE": "harm to others is not the only ground for limiting liberty",
    "HARMONLY": "hate speech harms society, even if not the people it targets",
    "MARKETPLACE": "true views do not reliably win out in open debate",
    "MOREHATE": "more speech is not enough answer to hate speech",
    "MISUSE": "a hate speech law can be kept to hate speech",
    "MISUSEBAN": "the risk of misuse does not rule out a ban on hate speech",
    "PLATFORMRULES": "it is wrong for large platforms to remove lawful posts for their views",
    "PUBLICSQUARE": "large platforms are not the main place of public debate",
    "SQUARERULE": "platforms do no wrong to remove posts, even as the main place of debate",
}.items()}
NAME = namer(LABELS)
# Recognised views on hate speech, keyed by the claims they drop; the answers on misuse and
# on platforms are SIDE cores (an also line), as are the two ways to resist the marketplace
# argument when a core already names the view.
CORES = {frozenset(k): v for k, v in [
    ({"BANHATE", "OFFENCEONLY"}, "the counterspeech view: hate speech can harm, but the answer is "
                                 "more speech, not a ban (Brandeis 1927; Strossen 2018)"),
    ({"BANHATE", "HATEHARMS"}, "the offence view: hate speech only offends, and offence is no "
                               "ground for a ban"),
    ({"OFFENCEONLY", "MOREHATE"}, "the dignity view: hate speech harms those it targets even when "
                                  "it loses the debate, so the law may ban it (Waldron 2012; "
                                  "Matsuda 1989)"),
    ({"OFFENCEONLY", "MARKETPLACE"}, "the regulation view: hateful and false views often win in "
                                     "open debate, so the law may ban them"),
    ({"HATEHARMS", "HARMPRINCIPLE"}, "the offence principle: deep offence can be a ground for a "
                                     "ban, beside harm (see Feinberg 1985)"),
    ({"HATEHARMS", "HARMONLY"}, "the public-good view: hate speech may only offend those it "
                                "targets, yet it harms society, so the law may ban it"),
]}
SIDE = {frozenset(k): v for k, v in [
    ({"MARKETPLACE"}, "true views do not reliably win out in open debate"),
    ({"MOREHATE"}, "more speech is not enough answer to hate speech"),
    ({"MISUSE"}, "a hate speech law can be kept to hate speech"),
    ({"MISUSEBAN"}, "the risk of misuse does not rule out a ban on hate speech"),
    ({"PLATFORMRULES"}, "the public square view: it is wrong for large platforms to remove lawful "
                        "posts for their views"),
    ({"PUBLICSQUARE"}, "large platforms are not the main place of public debate"),
    ({"SQUARERULE"}, "free speech binds only the government: even the main place of debate does no "
                     "wrong to remove posts for their views"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
