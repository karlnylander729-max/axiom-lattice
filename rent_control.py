"""Rent control cluster: a right to a secure home, tenants who can remain,
fewer homes for rent, free transfer, and building more.

Facts and values are separate claims: whether rent control lets many
tenants remain in their homes (Yv), whether it leads landlords to offer less
housing for rent (Zp) and whether rents are high mainly because land-use
rules stop building (Qu) are empirical; a right to a secure home, free
transfer and the bridges carry the values. Both rent-control facts can hold
at once (Diamond, McQuade & Qian 2019 find both), so the clash is in the
bridges.

Imports LIBERTY (atom Li) from distributive justice (the inheritance tax
shares it). Run: uv run rent_control.py
"""
import justice
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster, split_label

LIBERTY = next(a for a in justice.AXIOMS if a.id == "LIBERTY")

ATOMS = atoms("Qn", "Yo", "Yv", "Zp", "Li", "Qu")

AXIOMS = [
    Axiom("RENTCONTROL", "The government ought to limit by law how much landlords may raise rents "
          "(rent control).", "Qn", lambda w: w["Qn"],
          sources="cf. Arnott 1995"),
    Axiom("HOUSINGRIGHT", "Everyone has a right to a secure home at a rent they can afford.", "Yo",
          lambda w: w["Yo"],
          sources="CESCR 1991"),
    Axiom("TENANTSREMAIN", "Rent control lets many tenants remain in homes that rising rents would "
          "otherwise force them to leave.", "Yv", lambda w: w["Yv"],
          sources="Diamond, McQuade & Qian 2019"),
    Axiom("SECUREHOME", "If everyone has a right to a secure home at a rent they can afford, and rent "
          "control lets many tenants remain in homes that rising rents would otherwise force them to "
          "leave, the government ought to limit by law how much landlords may raise rents.",
          "Yo ∧ Yv → Qn", lambda w: not (w["Yo"] and w["Yv"]) or w["Qn"],
          proof="lean/AuditEcon2.lean: Rent.SECUREHOME"),
    Axiom("LESSHOUSING", "Rent control leads landlords to offer less housing for rent, which raises "
          "the rents that other tenants pay.", "Zp", lambda w: w["Zp"],
          sources="Diamond, McQuade & Qian 2019; Friedman & Stigler 1946; criticized by Arnott 1995"),
    Axiom("HOUSINGBAR", "If rent control leads landlords to offer less housing for rent, which raises "
          "the rents that other tenants pay, the government ought not limit by law how much "
          "landlords may raise rents.", "Zp → ¬Qn", lambda w: not w["Zp"] or not w["Qn"],
          proof="lean/AuditEcon2.lean: Rent.HOUSINGBAR"),
    LIBERTY,
    Axiom("LETTINGFREE", "If people may freely transfer what they justly hold, the government ought not "
          "limit by law how much landlords may raise rents: letting a home for rent is a free "
          "exchange between owner and tenant.", "Li → ¬Qn", lambda w: not w["Li"] or not w["Qn"],
          sources="cf. Nozick 1974",
          proof="lean/AuditEcon2.lean: Rent.LETTINGFREE"),
    Axiom("TOOFEWHOMES", "Rents are high in many cities mainly because rules on the use of land stop "
          "enough homes from being built.", "Qu", lambda w: w["Qu"],
          sources="Glaeser & Gyourko 2018; criticized by Rodríguez-Pose & Storper 2020"),
    Axiom("BUILDINSTEAD", "If rents are high in many cities mainly because rules on the use of land "
          "stop enough homes from being built, the government ought not limit by law how much "
          "landlords may raise rents: it ought to let more homes be built.", "Qu → ¬Qn",
          lambda w: not w["Qu"] or not w["Qn"],
          sources="Glaeser & Gyourko 2018",
          proof="lean/AuditEcon2.lean: Rent.BUILDINSTEAD"),
]

# One name per dropped claim; a position joins the names of the claims it drops.
LABELS = {frozenset({k}): v for k, v in {
    "RENTCONTROL": "the government ought not limit how much landlords may raise rents",
    "HOUSINGRIGHT": "not everyone has a right to a secure home at a rent they can afford",
    "TENANTSREMAIN": "rent control does not let many tenants remain in their homes",
    "SECUREHOME": "a right to a secure home does not call for rent control",
    "LESSHOUSING": "rent control does not lead landlords to offer less housing for rent",
    "HOUSINGBAR": "rent control is right even if it means less housing for rent",
    "LIBERTY": "people may not simply transfer what they hold as they choose",
    "LETTINGFREE": "free transfer does not rule out limits on rents",
    "TOOFEWHOMES": "rules on the use of land are not the main reason rents are high",
    "BUILDINSTEAD": "building more homes does not rule out limits on rents",
}.items()}
NAME = namer(LABELS)
# Recognised views, keyed by the claims they drop. For rent control: two answers to the
# lost-housing argument (it does not cut housing; or keeping tenants in their homes is worth
# it). Against: three answers to the case for it. The building and free-transfer answers are
# side lines.
# Sources sit only on the version their authors hold (RSI round 3): Arnott 1995 on the lead
# version, which grants the facts and free transfer and rejects the bridges.
CORES = {frozenset(k): v for k, v in [
    ({"LESSHOUSING", "BUILDINSTEAD", "LETTINGFREE"}, "rent control: small limits on rent rises "
                                                     "that leave out new buildings need not cut "
                                                     "the housing for rent (cf. Arnott 1995)"),
    ({"LESSHOUSING"}, "rent control: small limits on rent rises that leave out new buildings need "
                      "not cut the housing for rent"),
    ({"HOUSINGBAR"}, "rent control, even if it cuts the housing for rent: keeping tenants in their "
                     "homes is worth it"),
    ({"RENTCONTROL", "SECUREHOME"}, "no rent control: a right to a secure home can be met by "
                                    "other means, such as more homes or help with rent (cf. "
                                    "Friedman & Stigler 1946; cf. Glaeser & Gyourko 2018)"),
    ({"RENTCONTROL", "HOUSINGRIGHT"}, "no rent control: not everyone has a right to a secure home "
                                      "at a rent they can afford"),
    ({"RENTCONTROL", "TENANTSREMAIN"}, "no rent control: it does not let many tenants remain in "
                                       "their homes"),
]}
# The bridges first, so the lead version of each view grants the facts and the premise and
# rejects the bridge (export ranks versions by SIDE order).
SIDE = {frozenset(k): v for k, v in [
    ({"BUILDINSTEAD"}, "build more homes and also limit rent rises"),
    ({"TOOFEWHOMES"}, "rules on the use of land are not the main reason rents are high "
                      "(cf. Rodríguez-Pose & Storper 2020)"),
    ({"LETTINGFREE"}, "free transfer does not rule out limits on rents"),
    ({"LIBERTY"}, "people may not simply transfer what they hold as they choose"),
]}
# The nested core keeps the also lines of the claims it adds.
ALSO = {frozenset({"LESSHOUSING", "BUILDINSTEAD", "LETTINGFREE"}): (
    SIDE[frozenset({"BUILDINSTEAD"})], SIDE[frozenset({"LETTINGFREE"})])}
REJECTS = {}
# Round 6 symmetry: each «against» view also has the versions that reject free transfer or its
# bridge, as the rent-control views do (Krugman rejects LETTINGFREE, Glaeser LIBERTY). Each is a
# nested core with no source (no cited author clearly rejects either) and a variant (REJECTS of
# its own extra).
for _core in ({"RENTCONTROL", "SECUREHOME"}, {"RENTCONTROL", "HOUSINGRIGHT"},
              {"RENTCONTROL", "TENANTSREMAIN"}):
    _name = split_label(CORES[frozenset(_core)])[0]
    for _premise in ("LETTINGFREE", "LIBERTY"):
        _key = frozenset(_core | {_premise})
        CORES[_key] = _name
        REJECTS[_key] = frozenset({_premise})
        ALSO[_key] = (SIDE[frozenset({_premise})],)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
