"""Surveillance and privacy cluster: whether the government may collect the
communication records of everyone (whom they call and message, when, and which
websites they use, but not what they say) without suspecting them of a
crime. Values: a right to privacy, and whether a person who does nothing wrong
loses anything by being recorded. Facts, each its own empirical claim tied to
the values by an if-claim: whether collecting everyone's records prevents many
attacks, and whether such records will in time be misused.

No claim is shared with another debate. Run: uv run surveillance.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Jj", "Jz", "Jp", "Ju", "Xq")

AXIOMS = [
    Axiom("BULKRECORDS", "It is permissible for the government to collect and keep the communication "
          "records of all its citizens, without suspecting them of any crime.", "Jj",
          lambda w: w["Jj"],
          sources="cf. Posner & Vermeule 2007"),
    Axiom("PRIVACYRIGHT", "Everyone has a right not to have their communication records collected by "
          "the government unless there is good reason to suspect them of a crime (right to "
          "privacy).", "Jz", lambda w: w["Jz"],
          sources="Warren & Brandeis 1890; Brandeis 1928"),
    Axiom("PRIVACYBARS", "If everyone has a right to privacy, it is wrong for the government to "
          "collect the communication records of all its citizens, even to prevent terrorist "
          "attacks.", "Jz → ¬Jj", lambda w: not w["Jz"] or not w["Jj"],
          proof="lean/AuditPolicy.lean: Surveil.PRIVACYBARS"),
    Axiom("PREVENTSATTACKS", "Collecting the communication records of all citizens prevents many "
          "terrorist attacks that watching only suspects would miss.",
          "Jp", lambda w: w["Jp"],
          sources="denied by PCLOB 2014 (telephone records only); denied by Bergen, Sterman, "
                  "Schneider & Cahall 2014"),
    Axiom("PREVENTPERMITS", "If collecting everyone's records prevents many terrorist attacks that "
          "watching only suspects would miss, it is permissible for the government to collect "
          "them.", "Jp → Jj", lambda w: not w["Jp"] or w["Jj"],
          proof="lean/AuditPolicy.lean: Surveil.PREVENTPERMITS"),
    Axiom("NOTHINGTOHIDE", "A person who does nothing wrong loses nothing of value when the "
          "government collects their communication records, if the records are never misused.", "Ju", lambda w: w["Ju"],
          sources="criticized by Solove 2007"),
    Axiom("HIDENORIGHT", "If a person who does nothing wrong loses nothing of value by being "
          "recorded, there is no right to privacy: a right protects only something of value.",
          "Ju → ¬Jz", lambda w: not w["Ju"] or not w["Jz"],
          proof="lean/AuditPolicy.lean: Surveil.HIDENORIGHT"),
    Axiom("MISUSERECORDS", "Records that the government collects about all its citizens will in time be "
          "used against people who did nothing wrong, such as journalists, protesters or political "
          "opponents.", "Xq", lambda w: w["Xq"]),
    Axiom("MISUSEWRONG", "If records of all citizens will in time be used against people who did "
          "nothing wrong, it is wrong for the government to collect them.", "Xq → ¬Jj",
          lambda w: not w["Xq"] or not w["Jj"],
          proof="lean/AuditPolicy.lean: Surveil.MISUSEWRONG"),
]

# One name per dropped claim; a position joins the names of the claims it drops.
LABELS = {frozenset({k}): v for k, v in {
    "BULKRECORDS": "it is wrong to collect records of all citizens without suspicion",
    "PRIVACYRIGHT": "there is no right to privacy against such records",
    "PRIVACYBARS": "the right to privacy may be overridden to prevent attacks",
    "PREVENTSATTACKS": "collecting everyone's records prevents few or no attacks that watching suspects would miss",
    "PREVENTPERMITS": "preventing attacks does not make collecting everyone's records permissible",
    "NOTHINGTOHIDE": "being recorded is a loss even for those who do nothing wrong",
    "HIDENORIGHT": "a right to privacy does not depend on a loss from being recorded",
    "MISUSERECORDS": "records of all citizens can be kept from misuse",
    "MISUSEWRONG": "a risk of misuse does not make collecting records wrong",
}.items()}
NAME = namer(LABELS)
# Recognised views, keyed by the claims they drop. Answers on the facts (attacks prevented,
# misuse) and on «nothing to hide» are SIDE cores (also lines) where they are not the view.
# Sources sit only on the version their authors hold (nested cores lead; RSI round 3): Posner &
# Vermeule count the privacy loss as a real cost traded against security and doubt that abuse
# will follow; Solove rejects «nothing to hide» and keeps the right to privacy.
CORES = {frozenset(k): v for k, v in [
    ({"PRIVACYRIGHT", "MISUSERECORDS"}, "security first: there is no right to privacy against such "
                                        "records, and they can be kept from misuse (cf. Blackmun "
                                        "1979)"),
    ({"PRIVACYRIGHT", "MISUSEWRONG"}, "security first: there is no right to privacy against such "
                                      "records, and a risk of misuse does not make collecting them "
                                      "wrong"),
    ({"PRIVACYBARS", "MISUSERECORDS", "NOTHINGTOHIDE"}, "an overridable right: there is a right "
                                                         "to privacy, but preventing attacks can "
                                                         "override it (cf. Posner & Vermeule "
                                                         "2007)"),
    ({"PRIVACYBARS"}, "an overridable right: there is a right to privacy, but preventing attacks "
                      "can override it"),
    ({"BULKRECORDS", "PREVENTSATTACKS"}, "against mass collection: collecting everyone's records "
                                         "prevents few or no attacks that watching suspects would "
                                         "miss"),
    ({"BULKRECORDS", "PREVENTPERMITS", "NOTHINGTOHIDE"}, "against mass collection: even if it "
                                                         "prevents attacks, that does not make it "
                                                         "permissible (see Solove 2011)"),
    ({"BULKRECORDS", "PREVENTPERMITS"}, "against mass collection: even if it prevents attacks, "
                                        "that does not make it permissible"),
]}
SIDE = {frozenset(k): v for k, v in [
    ({"MISUSERECORDS"}, "records of all citizens can be kept from misuse"),
    ({"MISUSEWRONG"}, "a risk of misuse does not make collecting records wrong"),
    ({"NOTHINGTOHIDE"}, "being recorded is a loss even for those who do nothing wrong"),
    ({"HIDENORIGHT"}, "a right to privacy does not depend on a loss from being recorded"),
    ({"PRIVACYRIGHT"}, "there is no right to privacy against such records"),
]}
# The nested cores keep the also lines of the claims they add.
ALSO = {
    frozenset({"PRIVACYBARS", "MISUSERECORDS", "NOTHINGTOHIDE"}): (
        SIDE[frozenset({"MISUSERECORDS"})], SIDE[frozenset({"NOTHINGTOHIDE"})]),
    frozenset({"BULKRECORDS", "PREVENTPERMITS", "NOTHINGTOHIDE"}): (
        SIDE[frozenset({"NOTHINGTOHIDE"})],),
}

if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
