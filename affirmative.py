"""Affirmative action cluster: colour-blind rules, merit, repair of past wrongs,
equal opportunity (with the mismatch question: does weighing race help those it favours?)
and diversity.

Shares atom Dt (deserving one's talents) with distributive justice: if the
best-qualified deserve their places, they deserve the talents their
qualifications rest on (QUALBASES), which the natural lottery denies. Shares
atom Kr (using racial categories) with race categories: weighing race uses
racial categories (RACECATEGORIES), which eliminativism rejects.
Run: uv run affirmative.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Va", "Vq", "Vw", "Vk", "Vb", "Vm", "Dt", "Kr")

AXIOMS = [
    Axiom("COLOURBLIND", "Giving any weight to an applicant's race in admissions or hiring is "
          "never permissible: fair rules are colour-blind.", "¬Va", lambda w: not w["Va"],
          sources="Goldman 1979; Roberts 2007"),
    Axiom("BESTQUALIFIED", "The best-qualified applicants deserve the places.", "Vq", lambda w: w["Vq"],
          sources="denied by Dworkin 1977"),
    Axiom("MERITBAR", "If the best-qualified applicants deserve the places, giving weight to race "
          "in choosing among applicants is never permissible.", "Vq → ¬Va",
          lambda w: not w["Vq"] or not w["Va"],
          proof="lean/AuditCivic.lean: Affirm.MERITBAR"),
    Axiom("QUALBASES", "If the best-qualified applicants deserve the places, they deserve the "
          "innate talents that their qualifications rest on.", "Vq → Dt",
          lambda w: not w["Vq"] or w["Dt"],
          sources="cf. Rawls 1971; criticized by Nozick 1974",
          proof="lean/AuditCivic.lean: Affirm.QUALBASES"),
    Axiom("PASTWRONGS", "Some racial groups still suffer from the effects of past racial "
          "injustice, such as slavery and segregation.", "Vw", lambda w: w["Vw"],
          sources="Boxill 1984; Anderson 2010"),
    Axiom("COMPENSATE", "If some racial groups still suffer from the effects of past racial "
          "injustice, giving weight to race to repair those effects is sometimes permissible.",
          "Vw → Va", lambda w: not w["Vw"] or w["Va"],
          sources="Thomson 1973; Boxill 1984; criticized by Goldman 1979",
          proof="lean/AuditCivic.lean: Affirm.COMPENSATE"),
    Axiom("EQUALCHANCES", "Equal opportunity needs more than equal treatment: people of every "
          "group need real chances to develop their talents.", "Vk", lambda w: w["Vk"],
          sources="Rawls 1971"),
    Axiom("RACEHELPS", "Giving weight to race in admissions or hiring helps the applicants it "
          "favours: most do well in the places they gain.", "Vb", lambda w: w["Vb"],
          sources="Bowen & Bok 1998; denied by Sander 2004"),
    Axiom("LEVELFIELD", "If equal opportunity needs real chances for every group, some racial "
          "groups still suffer from past injustice, and giving weight to race helps the applicants "
          "it favours, then giving weight to race to widen their chances is sometimes "
          "permissible.", "Vk ∧ Vw ∧ Vb → Va",
          lambda w: not (w["Vk"] and w["Vw"] and w["Vb"]) or w["Va"],
          sources="Boxill 1984",
          proof="lean/AuditCivic.lean: Affirm.LEVELFIELD"),
    Axiom("DIVERSITY", "A racially diverse student body or workforce benefits everyone in it.",
          "Vm", lambda w: w["Vm"],
          sources="Powell 1978"),
    Axiom("DIVERSEPERMIT", "If racial diversity benefits everyone, giving weight to race to "
          "achieve it is sometimes permissible.", "Vm → Va",
          lambda w: not w["Vm"] or w["Va"],
          sources="Powell 1978",
          proof="lean/AuditCivic.lean: Affirm.DIVERSEPERMIT"),
    Axiom("RACECATEGORIES", "If giving weight to race is sometimes permissible, we ought to use "
          "racial categories in some form.", "Va → Kr", lambda w: not w["Va"] or w["Kr"],
          proof="lean/AuditCivic.lean: Affirm.RACECATEGORIES"),
]

LINKS = {
    "QUALBASES": ("justice", "No view in this debate rejects it. It matters only beside the view "
                             "that no one deserves their natural talents."),
    "RACECATEGORIES": ("race_categories", "No view in this debate rejects it. It matters only "
                                          "beside the view that we ought to drop racial categories."),
}

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "COLOURBLIND": "race may sometimes count",
    "BESTQUALIFIED": "no one deserves a place by qualifications alone",
    "MERITBAR": "what the best-qualified deserve can be outweighed",
    "QUALBASES": "qualifications can be deserved without deserving one's talents",
    "PASTWRONGS": "past racial injustice no longer holds groups back",
    "COMPENSATE": "repair is owed to individuals, not to racial groups",
    "EQUALCHANCES": "equal opportunity is equal treatment",
    "RACEHELPS": "weighing race sets back many of those it favours",
    "LEVELFIELD": "unequal chances call for help that does not weigh race",
    "DIVERSITY": "diversity brings no benefit that could justify weighing race",
    "DIVERSEPERMIT": "diversity may not be pursued by weighing race",
    "RACECATEGORIES": "weighing race without racial categories",
}.items()}
NAME = namer(LABELS)
# Named views, keyed by the axioms they drop. Main cores: affirmative action, the reply on
# repair, and the diversity rationale (a variant of affirmative action: its holders also reject
# the repair and equal-opportunity arguments, see REJECTS). SIDE: the answer to the merit
# argument (for affirmative action), and the answers to the equal-opportunity and diversity
# arguments (against it).
CORES = {frozenset(k): v for k, v in [
    ({"COLOURBLIND"}, "race-conscious selection: race may count, to repair past wrongs, widen "
                      "opportunity or bring diversity (Thomson 1973; Boxill 1984)"),
    ({"COMPENSATE"}, "colour-blind rules: repair is owed to the individuals harmed, not to "
                     "racial groups (Goldman 1979)"),
    ({"COLOURBLIND", "COMPENSATE", "LEVELFIELD"}, "the diversity rationale: race may count as one "
                                                  "factor, to bring diversity, but not to repair "
                                                  "past wrongs (Powell 1978)"),
    ({"PASTWRONGS"}, "colour-blind rules: past racial injustice no longer holds any group back"),
]}
REJECTS = {frozenset(k): frozenset(v) for k, v in [
    ({"COLOURBLIND", "COMPENSATE", "LEVELFIELD"}, {"COMPENSATE", "LEVELFIELD"}),
]}
SIDE = {frozenset(k): v for k, v in [
    ({"BESTQUALIFIED"}, "no one deserves a place by qualifications alone (Dworkin 1977)"),
    ({"MERITBAR"}, "what the best-qualified deserve can be outweighed"),
    ({"EQUALCHANCES"}, "equal opportunity is equal treatment"),
    ({"RACEHELPS"}, "weighing race sets back many of those it favours (mismatch: Sander 2004)"),
    ({"LEVELFIELD"}, "unequal chances call for help that does not weigh race (class-based "
                     "preference: Kahlenberg 1996)"),
    ({"DIVERSITY"}, "diversity brings no benefit that could justify weighing race"),
    ({"DIVERSEPERMIT"}, "diversity may not be pursued by weighing race"),
]}

if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
