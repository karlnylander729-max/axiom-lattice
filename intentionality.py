"""Grounds of intentionality cluster: what fixes the content of mental
states? Encodes the five survey answers (causal-teleological, inferential,
interpretational, phenomenal, primitive) as rival grounds, each facing its
classic objection: Swampman, holism, indeterminacy, unconscious content
and non-naturalness.

Shares NATONLY (atom Z) with the naturalism hub, atom Dy (determinate
meaning) with rules, atom Uc (unconscious content) with attitudes, and
atom Q with mind (QUALIA): phenomenal intentionality needs phenomenal
consciousness.
Run: uv run intentionality.py
"""
from dictionary import atoms
from hub import NATONLY
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Tl", "Il", "Ii", "Pg", "Pt", "Hw", "Sq", "Dy", "Uc", "Z", "Q")

AXIOMS = [
    Axiom("INTENTIONALITY", "Some mental states have content, and something fixes it: causal "
          "and biological functions, inferential role, interpretation, consciousness, or nothing "
          "beyond the content itself.", "Tl ∨ Il ∨ Ii ∨ Pg ∨ Pt",
          lambda w: w["Tl"] or w["Il"] or w["Ii"] or w["Pg"] or w["Pt"],
          proof="lean/AuditMind.lean: MindAudit.INTENTIONALITY"),
    Axiom("SWAMPMAN", "A being that starts to exist by chance as an exact physical duplicate of a "
          "thinker, with no history, would have thoughts with content.", "Hw",
          lambda w: w["Hw"],
          sources="case from Davidson 1987, who denies it"),
    Axiom("TELEOHISTORY", "If content depends on biological functions, which depend on history, a "
          "being with no history has no thoughts with content.", "Tl → ¬Hw",
          lambda w: not w["Tl"] or not w["Hw"],
          sources="Millikan 1984; Papineau 1987",
          proof="lean/AuditMind.lean: MindAudit.TELEOHISTORY"),
    Axiom("SHAREDCONTENT", "Two thinkers who differ in some of their beliefs can still have "
          "thoughts with the same content.", "Sq", lambda w: w["Sq"],
          sources="Fodor & Lepore 1992"),
    Axiom("ROLEHOLISM", "If inferential role fixes content, any difference in beliefs changes "
          "every role, so thinkers who differ in some beliefs share no content.", "Il → ¬Sq",
          lambda w: not w["Il"] or not w["Sq"],
          sources="Fodor & Lepore 1992",
          proof="lean/AuditMind.lean: MindAudit.ROLEHOLISM"),
    Axiom("CONTENTDETERMINATE", "What our words mean and what our thoughts are about is "
          "determinate.", "Dy", lambda w: w["Dy"]),
    Axiom("INTERPRETINDETERMINACY", "If the best interpretation of behaviour fixes content, "
          "content is indeterminate: incompatible interpretations fit all the behaviour equally "
          "well.", "Ii → ¬Dy", lambda w: not w["Ii"] or not w["Dy"],
          sources="Quine 1960; Davidson 1973; Dennett 1987",
          proof="lean/AuditMind.lean: MindAudit.INTERPRETINDETERMINACY"),
    Axiom("UNCONSCIOUSCONTENT", "Some mental states with no phenomenal character, e.g. beliefs one "
          "is not now thinking of, have content of their own.", "Uc", lambda w: w["Uc"]),
    Axiom("PHENOMENALUNCONSCIOUS", "If phenomenal consciousness fixes content, states with no "
          "phenomenal character have no content of their own.", "Pg → ¬Uc",
          lambda w: not w["Pg"] or not w["Uc"],
          sources="Kriegel 2011"),
    Axiom("PRIMITIVENONNATURAL", "Content that nothing else fixes would be a non-natural "
          "feature of the world.", "Pt → Z", lambda w: not w["Pt"] or w["Z"],
          sources="Fodor 1987",
          proof="lean/AuditMind.lean: MindAudit.PRIMITIVENONNATURAL"),
    NATONLY,
    Axiom("PHENOMENALNEEDSQ", "If phenomenal consciousness fixes content, phenomenal "
          "consciousness exists.", "Pg → Q", lambda w: not w["Pg"] or w["Q"],
          sources="Horgan & Tienson 2002",
          proof="lean/Experience.lean: Qualia.PHENOMENALNEEDSQ"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "INTENTIONALITY": "eliminativism about content (Churchland 1981; Stich 1983)",
    "SWAMPMAN": "causal-teleological: a chance duplicate has no thoughts (teleosemantics: "
                "Millikan 1984; Papineau 1987; Neander 2017)",
    "TELEOHISTORY": "causal-teleological without history: functions fixed by present dispositions",
    "SHAREDCONTENT": "inferential role semantics: no two thinkers share exactly a content "
                     "(Block 1986; Brandom 1994)",
    "ROLEHOLISM": "inferential role semantics with shared content: only some inferences "
                  "fix content",
    "CONTENTDETERMINATE": "interpretationism: content is indeterminate (Quine 1960; Davidson "
                          "1973; Dennett 1987)",
    "INTERPRETINDETERMINACY": "interpretationism with determinate content: natural properties "
                              "constrain interpretation (Lewis 1983)",
    "UNCONSCIOUSCONTENT": "phenomenal intentionality: unconscious states have only derived "
                          "content (Horgan & Tienson 2002; Kriegel 2011)",
    "PHENOMENALUNCONSCIOUS": "phenomenal intentionality that reaches unconscious states",
    "PRIMITIVENONNATURAL": "primitivism: content is basic and yet natural",
    "NATONLY": "primitivism: content is a basic, non-natural feature (Brentano 1874)",
    "PHENOMENALNEEDSQ": "phenomenal intentionality without phenomenal consciousness",
}.items()}
NAME = namer(LABELS)


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
