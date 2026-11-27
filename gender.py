"""Gender cluster: is gender biological, psychological, social or unreal?
Encodes the sex/gender distinction, trans inclusion, the circularity
objection and the commonality problem.

Shares atom Ws (a shared social position) with gender categories.
Run: uv run gender.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Gx", "Gp", "Gq", "Ws")

AXIOMS = [
    Axiom("GENDERREAL", "Some people really are women and some really are men, made so by "
          "their biology, their psychology or their place in society.", "Gx ∨ Gp ∨ Gq",
          lambda w: w["Gx"] or w["Gp"] or w["Gq"],
          proof="lean/AuditSocial.lean: Gender.GENDERREAL"),
    Axiom("SEXGENDER", "The word 'woman' names a gender, what a society makes of sex, not a "
          "sex; so being a woman is not just being an adult human female.",
          "¬Gx", lambda w: not w["Gx"],
          sources="cf. Beauvoir 1949; Rubin 1975; denied by Byrne 2020 and Stock 2021, who keep the "
                  "sex/gender distinction"),
    Axiom("TRANSWOMEN", "Trans women are women, and some trans women are not female, so being a "
          "woman is not being an adult human female.", "¬Gx", lambda w: not w["Gx"],
          sources="Bettcher 2009; Jenkins 2016"),
    Axiom("CIRCULARITY", "Being a woman cannot be having the gender identity of a woman: that "
          "would use 'woman' to say what a woman is (circularity objection).", "¬Gp",
          lambda w: not w["Gp"]),
    Axiom("SOCIALSHARED", "If gender is a place in society, all women share a single social "
          "position that makes them women.", "Gq → Ws", lambda w: not w["Gq"] or w["Ws"],
          proof="lean/AuditSocial.lean: Gender.SOCIALSHARED"),
    Axiom("COMMONALITY", "Women differ so much across race, class and culture that no single "
          "social position is shared by all of them (commonality problem).", "¬Ws",
          lambda w: not w["Ws"],
          sources="Spelman 1988"),
]

# Core views, keyed by the axioms they drop.
LABELS = {
    frozenset({"GENDERREAL"}): "gender is unreal: no one really is a woman or a man",
    frozenset({"SEXGENDER", "TRANSWOMEN"}): "biological view: being a woman is being an adult "
                                            "human female (Byrne 2020; Stock 2021)",
    frozenset({"CIRCULARITY"}): "psychological view: gender identity makes one a woman, and "
                                "the account is not circular, since gender identity is a sense of "
                                "which gender norms apply to oneself (cf. Jenkins 2016)",
    frozenset({"SOCIALSHARED"}): "social view without a common feature: women form a series or a "
                                 "family of resembling cases (Young 1994; Stoljar 1995)",
    frozenset({"COMMONALITY"}): "social view with a common feature: all women share "
                                "subordination because of observed or imagined female bodily "
                                "features (Haslanger 2000)",
}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
