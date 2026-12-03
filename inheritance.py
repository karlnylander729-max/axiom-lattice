"""Inheritance tax cluster: fair equality of opportunity, wealth that passes
down the generations, free transfer, saving, and taxing taxed wealth again.

Facts and values are separate claims: whether large inheritances widen the
differences in wealth between families (Yi), whether a high tax on them
would make the rich save and invest much less (Zx) and whether most of what
they pass on was already taxed as income (Xx) are empirical; fair equality
of opportunity, free transfer, taxing taxed wealth again and the bridges
carry the values.

Imports FAIROPPORTUNITY (atom Oe) from universal healthcare and LIBERTY
(atom Li) from distributive justice (rent control shares it).
Run: uv run inheritance.py
"""
import healthcare
import justice
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster, split_label

FAIROPPORTUNITY = next(a for a in healthcare.AXIOMS if a.id == "FAIROPPORTUNITY")
LIBERTY = next(a for a in justice.AXIOMS if a.id == "LIBERTY")

ATOMS = atoms("Zt", "Oe", "Yi", "Li", "Zx", "Xs", "Xx")

AXIOMS = [
    Axiom("INHERITANCETAX", "The government ought to tax large inheritances at a high rate.", "Zt",
          lambda w: w["Zt"],
          sources="Mill 1848; Rawls 1971"),
    FAIROPPORTUNITY,
    Axiom("DYNASTICWEALTH", "Large inheritances make the differences in wealth between families "
          "larger in each new generation.", "Yi", lambda w: w["Yi"],
          sources="Piketty 2014; criticized by Elinder, Erixson & Waldenström 2018"),
    Axiom("OPPORTUNITYTAX", "If justice needs people with the same talents and effort to have the "
          "same chances in life, and large inheritances make the differences in wealth between "
          "families larger in each new generation, the government ought to tax large inheritances "
          "at a high rate.", "Oe ∧ Yi → Zt", lambda w: not (w["Oe"] and w["Yi"]) or w["Zt"],
          sources="Mill 1848; Rawls 1971",
          proof="lean/AuditEcon2.lean: Inherit.OPPORTUNITYTAX"),
    LIBERTY,
    Axiom("BEQUESTFREE", "If people may freely transfer what they justly hold, the government ought "
          "not tax large inheritances at a high rate: leaving what one owns to others at death is a "
          "free transfer like any gift.", "Li → ¬Zt", lambda w: not w["Li"] or not w["Zt"],
          sources="cf. Nozick 1974",
          proof="lean/AuditEcon2.lean: Inherit.BEQUESTFREE"),
    Axiom("LESSSAVING", "A high tax on large inheritances would lead the rich to save and invest much "
          "less, and so make the whole economy grow more slowly.", "Zx", lambda w: w["Zx"],
          sources="McCaffery 1994; Kopczuk & Slemrod 2001; criticized by Piketty & Saez 2013"),
    Axiom("SAVINGBAR", "If a high tax on large inheritances would lead the rich to save and invest "
          "much less, and so make the whole economy grow more slowly, the government ought not tax "
          "large inheritances at a high rate.", "Zx → ¬Zt", lambda w: not w["Zx"] or not w["Zt"],
          sources="McCaffery 1994",
          proof="lean/AuditEcon2.lean: Inherit.SAVINGBAR"),
    Axiom("NODEATHTAX", "Wealth that was taxed as income ought not be taxed again when its owner "
          "dies and leaves it to others.", "Xs", lambda w: w["Xs"]),
    Axiom("TAXEDINLIFE", "Most of the wealth passed on in large inheritances was already taxed as "
          "income.", "Xx", lambda w: w["Xx"]),
    Axiom("DEATHTAXBAR", "If wealth taxed as income ought not be taxed again when its owner dies, and "
          "most of the wealth passed on in large inheritances was already taxed as income, the "
          "government ought not tax large inheritances at a high rate.", "Xs ∧ Xx → ¬Zt",
          lambda w: not (w["Xs"] and w["Xx"]) or not w["Zt"],
          proof="lean/AuditEcon2.lean: Inherit.DEATHTAXBAR"),
]

# One name per dropped claim; a position joins the names of the claims it drops.
LABELS = {frozenset({k}): v for k, v in {
    "INHERITANCETAX": "the government ought not tax large inheritances at a high rate",
    "FAIROPPORTUNITY": "justice does not need fair equality of opportunity",
    "DYNASTICWEALTH": "large inheritances do not make the differences in wealth between families larger",
    "OPPORTUNITYTAX": "fair equality of opportunity does not call for a high tax on inheritances",
    "LIBERTY": "people may not simply transfer what they hold as they choose",
    "BEQUESTFREE": "free transfer does not rule out a high tax on what is left at death",
    "LESSSAVING": "a high tax on large inheritances would not make the rich save much less",
    "SAVINGBAR": "a high tax on inheritances is right even if it slows the economy",
    "NODEATHTAX": "wealth taxed as income may be taxed again when it passes at death",
    "TAXEDINLIFE": "much of the wealth passed on at death was never taxed as income",
    "DEATHTAXBAR": "a tax on what heirs get does not tax the same money twice",
}.items()}
NAME = namer(LABELS)
# Recognised views, keyed by the claims they drop. For a high tax: two answers to the
# free-transfer argument (transfers are not simply free; or a bequest is not like a gift in
# life). Against: three views keyed by exact drop sets, one per answer to the opportunity
# argument (Audit N1: a bare «no high tax» hid the free-transfer view). Rawls and Mill sit only on
# the versions they hold (nested cores, Round 3 holder sweep): they grant the savings fact and
# reject its bridge, and they tax what each heir receives (Rawls 1971 §43: the progressive
# principle at the beneficiary's end; Mill 1848 II.ii.4: a limit on what any one person may
# acquire by bequest or inheritance), so the double-tax bridge fails, not its premises.
TAXHEIR = {"SAVINGBAR", "DEATHTAXBAR"}
CORES = {frozenset(k): v for k, v in [
    ({"LIBERTY", *TAXHEIR}, "a high inheritance tax: what people may pass on is fixed by just rules "
                            "for the whole society, not by free transfer alone (Rawls 1971)"),
    ({"LIBERTY"}, "a high inheritance tax: what people may pass on is fixed by just rules for the "
                  "whole society, not by free transfer alone"),
    ({"BEQUESTFREE", *TAXHEIR}, "a high inheritance tax: the freedom to give does not rule out a "
                                "limit on what any heir may get (cf. Mill 1848)"),
    ({"BEQUESTFREE"}, "a high inheritance tax: the freedom to give does not rule out a limit on "
                      "what any heir may get"),
    ({"INHERITANCETAX", "FAIROPPORTUNITY"}, "no high inheritance tax: people may give what they "
                                            "justly hold, and justice does not need fair equality "
                                            "of opportunity (cf. Nozick 1974)"),
    ({"INHERITANCETAX", "OPPORTUNITYTAX"}, "no high inheritance tax: fair chances call for other "
                                           "means, such as help for children or a tax on spending, "
                                           "not a high tax at death (cf. McCaffery 1994)"),
    ({"INHERITANCETAX", "DYNASTICWEALTH"}, "no high inheritance tax: large inheritances do not make "
                                           "the differences in wealth between families larger"),
]}
# Order sets the lead version of each view (export ranks versions by SIDE order): for a high
# tax, the one that grants the savings fact and rejects its bridge (Rawls puts fair equality of
# opportunity before the difference principle, so a cost in growth does not decide it).
SIDE = {frozenset(k): v for k, v in [
    ({"FAIROPPORTUNITY"}, "justice does not need fair equality of opportunity"),
    ({"DYNASTICWEALTH"}, "large inheritances do not make the differences in wealth between "
                         "families larger (cf. Elinder, Erixson & Waldenström 2018)"),
    ({"OPPORTUNITYTAX"}, "fair equality of opportunity calls for good schools and other help for "
                         "children, or for a lower tax, not a high tax on inheritances"),
    ({"SAVINGBAR"}, "a high tax on inheritances is right even if it slows the economy"),
    ({"LESSSAVING"}, "a high tax on large inheritances would not make the rich save much less"),
    ({"NODEATHTAX"}, "wealth taxed as income may be taxed again when it passes at death"),
    ({"TAXEDINLIFE"}, "much of the wealth passed on at death was never taxed as income"),
    ({"DEATHTAXBAR"}, "a tax on what heirs get taxes a new gain of the heir, not the same money "
                      "twice"),
]}
# The nested cores keep the also lines of the claims they absorb.
ALSO = {k: (SIDE[frozenset({"SAVINGBAR"})], SIDE[frozenset({"DEATHTAXBAR"})]) for k in CORES
        if TAXHEIR <= k}
REJECTS = {}
# Round 6 symmetry: the two practical «against» views also have the versions that reject free
# transfer or its bridge, as the high-tax views do. Each is a nested core with no source
# (McCaffery takes no stand on free transfer) and a variant (REJECTS of its own extra). The
# Nozick view keeps both: its name asserts the premise.
for _core in ({"INHERITANCETAX", "OPPORTUNITYTAX"}, {"INHERITANCETAX", "DYNASTICWEALTH"}):
    _name = split_label(CORES[frozenset(_core)])[0]
    for _premise in ("LIBERTY", "BEQUESTFREE"):
        _key = frozenset(_core | {_premise})
        CORES[_key] = _name
        REJECTS[_key] = frozenset({_premise})
        ALSO[_key] = (LABELS[frozenset({_premise})],)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
