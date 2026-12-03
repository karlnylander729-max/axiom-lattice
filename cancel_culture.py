"""Cancel culture and accountability cluster: whether it is sometimes permissible to press an
employer to fire someone, or a publisher to drop them, for lawful views they have expressed, and
whether the law ought to forbid employers to fire workers for lawful political views.

The question is about social and professional punishment for lawful speech, not about the law
against speech: free speech asks whether the law may ban hate speech. This debate imports two of its
claims, HATEHARMS (atom Zb) and MARKETPLACE (atom Zc), and repeats none. Facts and values are
separate claims: whether fear of losing one's job or friends now keeps many people silent (Cam) is
empirical, as is MARKETPLACE; the values are freedom of association (Cal) and that no one's job
ought to depend on their lawful political views (Cao). «Permissible» is a moral word: the moral
question is the first anchor, the legal one the second.
Run: uv run cancel_culture.py
"""
import free_speech
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

HATEHARMS = next(a for a in free_speech.AXIOMS if a.id == "HATEHARMS")
MARKETPLACE = next(a for a in free_speech.AXIOMS if a.id == "MARKETPLACE")

ATOMS = atoms("Cak", "Zb", "Cal", "Zc", "Cam", "Can", "Cao")

AXIOMS = [
    Axiom("PRESSFIRING", "It is sometimes permissible to press an employer to fire someone, or a "
          "publisher to drop them, because of lawful views they have expressed outside their work.",
          "Cak", lambda w: w["Cak"]),
    HATEHARMS,
    Axiom("HARMPRESS", "If hate speech harms the people it targets, it is sometimes permissible to "
          "press an employer to fire someone, or a publisher to drop them, because of lawful views "
          "they have expressed outside their work: e.g. lawful hate speech.", "Zb → Cak",
          lambda w: not w["Zb"] or w["Cak"],
          proof="lean/AuditSociety.lean: Cancel.HARMPRESS"),
    Axiom("ASSOCIATION", "It is permissible for anyone to refuse to work with, buy from or listen to "
          "someone because of the political views that person expresses (freedom of association).",
          "Cal", lambda w: w["Cal"],
          sources="Mill 1859, ch. 4"),
    Axiom("ASSOCIATIONPRESS", "If it is permissible for anyone to refuse to work with, buy from or "
          "listen to someone because of their political views, it is sometimes permissible to press "
          "an employer to fire someone, or a publisher to drop them, because of lawful views they "
          "have expressed outside their work: to press is only to ask others to use the same "
          "freedom.", "Cal → Cak", lambda w: not w["Cal"] or w["Cak"],
          proof="lean/AuditSociety.lean: Cancel.ASSOCIATIONPRESS"),
    MARKETPLACE,
    Axiom("SELFCENSOR", "The fear of losing one's job or one's friends now keeps many people from "
          "saying what they think about political questions.", "Cam", lambda w: w["Cam"],
          sources="Gibson & Sutherland 2023"),
    Axiom("CHILLBAR", "If true views tend in time to win out in open debate, and the fear of losing "
          "one's job or friends now keeps many people from saying what they think about political "
          "questions, it is never permissible to press an employer to fire someone, or a publisher "
          "to drop them, because of lawful views they have expressed outside their work: doing so "
          "silences the debate in which true views win out.", "Zc ∧ Cam → ¬Cak",
          lambda w: not (w["Zc"] and w["Cam"]) or not w["Cak"],
          sources="cf. Mill 1859",
          proof="lean/AuditSociety.lean: Cancel.CHILLBAR"),
    Axiom("JOBPROTECT", "The law ought to forbid employers to fire workers for lawful political views "
          "that the workers express outside their work.", "Can", lambda w: w["Can"]),
    Axiom("ASSOCIATIONBAR", "If it is permissible for anyone to refuse to work with someone because "
          "of the political views that person expresses, the law need not forbid employers to fire "
          "workers for lawful political views that the workers express outside their work.",
          "Cal → ¬Can", lambda w: not w["Cal"] or not w["Can"],
          proof="lean/AuditSociety.lean: Cancel.ASSOCIATIONBAR"),
    Axiom("LIVELIHOOD", "No one's job ought to depend on the lawful political views they express "
          "outside their work, and so it is never permissible to press an employer to fire someone, "
          "or a publisher to drop them, because of lawful views they have expressed outside their "
          "work.", "Cao ∧ ¬Cak", lambda w: w["Cao"] and not w["Cak"],
          sources="cf. Anderson 2017",
          proof="lean/AuditSociety.lean: Cancel.LIVELIHOOD"),
    Axiom("LIVELIHOODLAW", "If no one's job ought to depend on the lawful political views they express "
          "outside their work, the law ought to forbid employers to fire workers for such views.",
          "Cao → Can", lambda w: not w["Cao"] or w["Can"],
          sources="cf. Anderson 2017",
          proof="lean/AuditSociety.lean: Cancel.LIVELIHOODLAW"),
]

# One name per dropped claim; a position joins the names of the claims it drops.
LABELS = {frozenset({k}): v for k, v in {
    "PRESSFIRING": "it is never permissible to press for someone to be fired or dropped for lawful views",
    "HATEHARMS": "hate speech does no harm beyond offence",
    "HARMPRESS": "harm from hate speech does not allow pressing for anyone to be fired for lawful views",
    "ASSOCIATION": "refusing to deal with someone for their political views is not always permissible",
    "ASSOCIATIONPRESS": "freedom of association does not allow pressing for someone to be fired",
    "MARKETPLACE": "true views do not reliably win out in open debate",
    "SELFCENSOR": "fear of losing one's job or friends does not keep many people silent",
    "CHILLBAR": "fear of speaking does not make every call for someone to be fired wrong",
    "JOBPROTECT": "the law need not forbid employers to fire workers for lawful political views",
    "ASSOCIATIONBAR": "freedom of association does not rule out a law that protects workers' views",
    "LIVELIHOOD": "a job may depend on the lawful political views one expresses, or it can be right to press for someone to be fired for them",
    "LIVELIHOODLAW": "that no job ought to depend on views does not call for a law",
}.items()}
NAME = namer(LABELS)
# Recognised views, keyed by the claims they drop. On pressing for someone to be fired: three
# accountability answers to the fear-of-speaking argument, two open-debate answers to the harm
# argument. On the law: three answers. A name joins the views a position holds; the answers on
# freedom of association are SIDE cores. Mill 1859 sits only on the open-debate version that keeps
# freedom of association (ch. 4) and that no job ought to depend on one's views (ch. 2: social
# penalties that exclude a person «from the means of earning their bread»), and that leaves the
# remedy to opinion, not law. Headline fairness (round 4): the accountability view shown first
# grants that fear keeps many people silent (SELFCENSOR; Gibson & Sutherland 2023) and rejects
# the bridge (CHILLBAR); the view that denies the fear comes second.
CORES = {frozenset(k): v for k, v in [
    ({"CHILLBAR", "LIVELIHOOD"}, "accountability, even if many are afraid to speak: the fear does not make every "
                   "call for someone to be fired wrong"),
    ({"SELFCENSOR", "LIVELIHOOD"}, "accountability: it is sometimes right to press for someone to be fired for "
                     "lawful views, and fear of this does not keep many people silent"),
    ({"MARKETPLACE", "LIVELIHOOD"}, "accountability: true views do not reliably win out in open debate, so pressure "
                      "on employers and publishers can be right"),
    ({"PRESSFIRING", "HATEHARMS"}, "open debate: never press for anyone to be fired or dropped for "
                                   "lawful views; hate speech does no harm beyond offence"),
    ({"PRESSFIRING", "HARMPRESS", "ASSOCIATIONPRESS", "LIVELIHOODLAW"},
     "open debate: never press for anyone to be fired or dropped for lawful views, even if hate "
     "speech harms (cf. Mill 1859)"),
    ({"PRESSFIRING", "HARMPRESS"}, "open debate: never press for anyone to be fired or dropped for "
                                   "lawful views, even if hate speech harms"),
    ({"ASSOCIATIONBAR"}, "a law that protects workers' lawful political views, despite freedom of "
                         "association (cf. Anderson 2017)"),
    ({"JOBPROTECT", "LIVELIHOOD"}, "no law that protects workers' views: a job may depend on the "
                                   "views one expresses"),
    ({"JOBPROTECT", "LIVELIHOODLAW"}, "no law that protects workers' views, though no job ought to "
                                      "depend on them"),
]}
SIDE = {frozenset(k): v for k, v in [
    ({"ASSOCIATION"}, "refusing to deal with someone for their political views is not always "
                      "permissible"),
    ({"ASSOCIATIONPRESS"}, "freedom of association does not allow pressing for someone to be fired"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
