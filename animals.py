"""Eating animals cluster: suffering, marginal cases, necessity and the
difference one purchase makes.

Shares atom Fl (the future-like-ours principle) with abortion, and atom Sa
with environmental ethics. Run: uv run animals.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Sa", "Hs", "Fm", "Nc", "Wm", "Df", "Vg", "Fl")

AXIOMS = [
    Axiom("SUFFERCOUNTS", "Animal suffering has direct moral weight.", "Sa", lambda w: w["Sa"],
          sources="Bentham 1789; Singer 1975"),
    Axiom("HUMANSTATUS", "The suffering of humans who cannot reason has direct moral weight.",
          "Hs", lambda w: w["Hs"]),
    Axiom("MARGINALCASES", "No morally relevant difference separates such humans from animals "
          "with like mental abilities, so if their suffering counts, animal suffering counts too "
          "(argument from marginal cases).", "Hs → Sa", lambda w: not w["Hs"] or w["Sa"],
          sources="Singer 1975; Regan 1983",
          proof="lean/AuditEthics.lean: EthLives.MARGINALCASES"),
    Axiom("FACTORYFARMS", "Most meat comes from farms that cause animals much suffering.", "Fm",
          lambda w: w["Fm"]),
    Axiom("NONECESSITY", "Most people can live healthy lives without eating meat.", "Nc",
          lambda w: w["Nc"]),
    Axiom("NEEDLESSHARM", "Supporting much suffering that is not necessary is wrong, so if "
          "animal suffering counts, eating meat is wrong for those who can live healthily "
          "without it.", "Sa ∧ Fm ∧ Nc → Wm",
          lambda w: not (w["Sa"] and w["Fm"] and w["Nc"]) or w["Wm"],
          sources="Engel 2000; Norcross 2004",
          proof="lean/AuditEthics.lean: EthLives.NEEDLESSHARM"),
    Axiom("OMNIVORE", "Eating meat is permissible.", "¬Wm", lambda w: not w["Wm"]),
    Axiom("MAKESDIFF", "Eating meat is wrong only if one's buying makes a difference to how "
          "many animals suffer.", "Wm → Df", lambda w: not w["Wm"] or w["Df"],
          proof="lean/AuditEthics.lean: EthLives.MAKESDIFF"),
    Axiom("NODIFF", "A single person's buying meat makes no difference to how many animals suffer.", "¬Df", lambda w: not w["Df"],
          sources="cf. Budolfson 2019"),
    Axiom("FLOANIMALS", 'If killing a being is seriously wrong when it deprives the being of a future like ours, eating meat is wrong for those who can live healthy lives without it.', "Fl → Wm",
          lambda w: not w["Fl"] or w["Wm"],
          sources="cf. Marquis 1989; bridge: reads 'a future like ours' as any valuable future",
          proof="lean/AuditEthics.lean: EthLives.FLOANIMALS"),
    Axiom("VEGANBRIDGE", "Egg and dairy farming also causes much suffering and kills male "
          "chicks and calves, so if eating meat is wrong, so is eating eggs and dairy.",
          "Wm → Vg", lambda w: not w["Wm"] or w["Vg"],
          proof="lean/AuditEthics.lean: EthLives.VEGANBRIDGE"),
    Axiom("LACTOOVO", "Eating eggs and dairy is permissible.", "¬Vg", lambda w: not w["Vg"]),
]

# Core views, keyed by the axioms they drop; modifiers for other drops.
LABELS = {
    frozenset({"OMNIVORE", "LACTOOVO"}): "veganism",
    frozenset({"OMNIVORE", "VEGANBRIDGE"}): "vegetarianism",
    frozenset({"SUFFERCOUNTS", "MARGINALCASES"}): "omnivorism: only human suffering counts "
                                                  "directly (human-kind view: Cohen 1986; "
                                                  "Williams 2006; contractualism: Carruthers "
                                                  "1992)",
    frozenset({"SUFFERCOUNTS", "HUMANSTATUS"}): "omnivorism: only rational beings count directly",
    frozenset({"FACTORYFARMS"}): "omnivorism: most meat comes without much suffering",
    frozenset({"NONECESSITY"}): "omnivorism: meat is necessary for health",
    frozenset({"NEEDLESSHARM"}): "omnivorism: needless animal suffering may be supported",
}
MODIFIERS = {
    "MAKESDIFF": "wrong even if it changes nothing (complicity)",
    "NODIFF": "a purchase may make a difference (expected difference: Kagan 2011)",
    "FLOANIMALS": "killing animals is not the wrong",
}
# Named views against eating meat, keyed by the axioms they drop: why one purchase matters.
# SIDE: the diet that goes with it (eggs and dairy, or not).
CORES = {frozenset(k): v for k, v in [
    ({"OMNIVORE", "NODIFF"}, "the expected-difference argument: eating meat is wrong, since one "
                             "purchase may make a difference (Singer 1975; Norcross 2004; "
                             "Kagan 2011)"),
    # Regan holds veganism, so he is the holder of the vegan form only (the full key wins over
    # the core; the vegetarian form keeps the name, without a holder).
    ({"OMNIVORE", "MAKESDIFF", "LACTOOVO"}, "the rights view: eating meat is wrong even if one "
                                            "purchase changes nothing (Regan 1983)"),
    ({"OMNIVORE", "MAKESDIFF"}, "the rights view: eating meat is wrong even if one purchase "
                                "changes nothing"),
]}
SIDE = {frozenset(k): v for k, v in [
    ({"LACTOOVO"}, "veganism: eggs and dairy are wrong too"),
    ({"VEGANBRIDGE"}, "vegetarianism: eggs and dairy may be permissible"),
]}
NAME = namer(LABELS, MODIFIERS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
