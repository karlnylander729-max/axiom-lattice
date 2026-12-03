"""Free will cluster, built on primitives.

Leeway, ultimacy and determinism are defined in lean/NoChoice.lean from
worlds, actions, the past and the laws. Two theorems replace the old
Consequence Argument chain: CONSEQ and NOULTIMACY. What remains are
explicit premises: KEEPPAST, KEEPLAWS (from laws.py), and the source
premises that split compatibilists from incompatibilists.
Run: uv run freewill.py
"""
from laws import KEEPLAWS
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("L", "S", "R", "D", "Kp", "Kl", "Ul", "Rr", "Cg", "G")

PRIMITIVES = "lean/NoChoice.lean"

AXIOMS = [
    Axiom("LEEWAY", "We could have done otherwise.", "L", lambda w: w["L"]),
    Axiom("SOURCE", "We have source freedom.", "S", lambda w: w["S"]),
    Axiom("RESP", "We are morally responsible for some acts.", "R", lambda w: w["R"]),
    Axiom("PAP", "Responsibility needs leeway.", "R → L",
          lambda w: not w["R"] or w["L"],
          sources="denied by Frankfurt 1969",
          proof="lean/AuditMetaphysics.lean: MetaAudit.PAP"),
    Axiom("NEEDSRC", "Responsibility needs source freedom.", "R → S",
          lambda w: not w["R"] or w["S"],
          proof="lean/AuditMetaphysics.lean: MetaAudit.NEEDSRC"),
    Axiom("KEEPPAST", "No available act leads to a world with a different past.", "Kp",
          lambda w: w["Kp"]),
    KEEPLAWS,
    Axiom("CONSEQ", "Determinism and both keep premises leave no leeway (Consequence "
          "Argument).", "D ∧ Kp ∧ Kl → ¬L",
          lambda w: not (w["D"] and w["Kp"] and w["Kl"]) or not w["L"],
          proof=f"{PRIMITIVES}: consequence_primitive (needs Kl: consequence_needs_keep_laws;"
                " needs Kp: consequence_needs_keep_past)"),
    Axiom("NOULTIMACY", "Determinism and both keep premises rule out ultimacy.",
          "D ∧ Kp ∧ Kl → ¬Ul", lambda w: not (w["D"] and w["Kp"] and w["Kl"]) or not w["Ul"],
          proof=f"{PRIMITIVES}: no_ultimacy"),
    Axiom("SOURCEULT", "Source freedom needs ultimacy.", "S → Ul",
          lambda w: not w["S"] or w["Ul"],
          sources="Kane 1996; Pereboom 2001",
          proof="lean/AuditMetaphysics.lean: MetaAudit.SOURCEULT"),
    Axiom("REASONSRESP", "Our acts issue from reasons-responsive mechanisms.", "Rr",
          lambda w: w["Rr"],
          proof=f"{PRIMITIVES}: guidance_without_leeway (consistent with determinism, "
                "both keep premises and no leeway)"),
    Axiom("SOURCERR", "Moderate reasons-responsiveness suffices for source freedom "
          "(ownership of the mechanism assumed).", "Rr → S", lambda w: not w["Rr"] or w["S"],
          sources="Fischer & Ravizza 1998 (moderate reasons-responsiveness plus ownership)",
          proof="lean/AuditMetaphysics.lean: MetaAudit.SOURCERR"),
    Axiom("LUCK", "If control means guaranteeing, undetermined acts without agent "
          "causation are luck (Mind Argument).", "¬D ∧ ¬G ∧ Cg → ¬S",
          lambda w: w["D"] or w["G"] or not w["Cg"] or not w["S"],
          proof=f"{PRIMITIVES}: luck (given: ¬D ∧ ¬G means every action can go "
                "either way; S requires two-way guaranteeing control)"),
    Axiom("GUARANTEE", "Control over an outcome needs an act that guarantees it.",
          "Cg", lambda w: w["Cg"]),
    Axiom("NATURAL", "No irreducible agent causation exists.", "¬G",
          lambda w: not w["G"]),
    Axiom("DETERM", "Determinism is true.", "D", lambda w: w["D"]),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "LEEWAY": "no leeway",
    "SOURCE": "no source freedom",
    "RESP": "no moral responsibility",
    "PAP": "responsibility without leeway (Frankfurt)",
    "NEEDSRC": "responsibility without source freedom",
    "KEEPPAST": "we could act so that the past would differ (backtracking)",
    "KEEPLAWS": "we could act so that a law would be broken (local miracles: Lewis 1981)",
    "CONSEQ": "leeway survives determinism",
    "NOULTIMACY": "ultimacy survives determinism",
    "SOURCEULT": "source without ultimacy (source compatibilism: McKenna; Fischer & Ravizza)",
    "REASONSRESP": "our acts are not reasons-responsive",
    "SOURCERR": "reasons-responsiveness is not enough (manipulation argument: Pereboom)",
    "LUCK": "reject the luck objection",
    "GUARANTEE": "control without guaranteeing (Kane: plural voluntary control)",
    "NATURAL": "agent causation (Chisholm, O'Connor)",
    "DETERM": "indeterminism",
}.items()}
# Exact names for known views (namer prefers the largest matching key).
LABELS |= {frozenset(k): v for k, v in [
    ({"KEEPLAWS"}, "local-miracle compatibilism (Lewis 1981)"),
    ({"KEEPPAST"}, "backtracking compatibilism"),
    ({"NATURAL", "DETERM"}, "agent-causal libertarianism (Chisholm 1964; O'Connor 2000)"),
    ({"GUARANTEE", "DETERM"}, "event-causal libertarianism (Kane 1996)"),
    ({"LUCK", "DETERM"}, "libertarianism that rejects the luck objection"),
    ({"CONSEQ", "SOURCEULT"}, "classical compatibilism: conditional analysis (Moore, Ayer)"),
    ({"LEEWAY", "PAP", "SOURCEULT"}, "semicompatibilism (Fischer & Ravizza 1998)"),
    ({"SOURCE", "RESP", "SOURCERR", "DETERM"}, "hard incompatibilism, if indeterminism: no one is morally responsible in the basic-desert sense (Pereboom 2001)"),
    ({"LEEWAY", "SOURCE", "RESP", "SOURCERR"}, "hard determinism (d'Holbach 1770; Spinoza 1677)"),
    ({"LEEWAY", "SOURCE", "PAP", "NEEDSRC", "SOURCERR"}, "responsibility without metaphysical freedom, neutral on determinism (P. F. Strawson 1962)"),
]}
NAME = namer(LABELS)

# Familiar views in textbook order (hard determinism, compatibilism, libertarianism,
# hard incompatibilism); export lists positions they name first, in this order.
CORES = {frozenset(k): v for k, v in [
    ({"LEEWAY", "SOURCE", "RESP", "SOURCERR"}, "hard determinism (d'Holbach 1770; Spinoza 1677)"),
    ({"CONSEQ", "SOURCEULT"}, "classical compatibilism (conditional analysis: Hobbes 1651; Hume 1748; Moore 1912; Ayer 1954)"),
    ({"NATURAL", "DETERM"}, "agent-causal libertarianism (Chisholm 1964; O'Connor 2000)"),
    ({"GUARANTEE", "DETERM"}, "event-causal libertarianism (Kane 1996)"),
    ({"SOURCE", "RESP", "SOURCERR", "DETERM"}, "hard incompatibilism, if indeterminism: no one is morally responsible in the basic-desert sense (Pereboom 2001)"),
    # Compatibilists need not hold determinism. Under indeterminism a view that keeps source
    # freedom, the luck premise and naturalism must give up GUARANTEE (control without
    # guaranteeing), so these versions reject DETERM and GUARANTEE (REJECTS below). No holder.
    ({"CONSEQ", "SOURCEULT", "DETERM", "GUARANTEE"}, "classical compatibilism, if indeterminism"),
    ({"LEEWAY", "PAP", "SOURCEULT", "DETERM", "GUARANTEE"}, "semicompatibilism, if indeterminism"),
]}

# Claims the holders of a view reject although keeping them is consistent. Libertarians deny
# that reasons-responsiveness suffices for source freedom (Kane 1996, ch. 5; Chisholm 1964;
# O'Connor 2000): source freedom needs ultimacy. The compatibilist keys are variant cores.
REJECTS = {frozenset(k): frozenset(v) for k, v in [
    ({"NATURAL", "DETERM"}, {"SOURCERR"}),
    ({"GUARANTEE", "DETERM"}, {"SOURCERR"}),
    ({"CONSEQ", "SOURCEULT", "DETERM", "GUARANTEE"}, {"DETERM", "GUARANTEE"}),
    ({"LEEWAY", "PAP", "SOURCEULT", "DETERM", "GUARANTEE"}, {"DETERM", "GUARANTEE"}),
]}

# The side each named view takes on whether free will or responsibility is compatible with
# determinism (the site's compare page groups the nearest positions by it).
FAMILIES = {frozenset(k): v for k, v in [
    ({"CONSEQ", "SOURCEULT"}, "compatibilist"),
    ({"CONSEQ", "SOURCEULT", "DETERM", "GUARANTEE"}, "compatibilist"),
    ({"LEEWAY", "PAP", "SOURCEULT", "DETERM", "GUARANTEE"}, "compatibilist"),
    ({"KEEPLAWS"}, "compatibilist"),
    ({"KEEPPAST"}, "compatibilist"),
    ({"LEEWAY", "PAP", "SOURCEULT"}, "compatibilist"),
    ({"LEEWAY", "SOURCE", "PAP", "NEEDSRC", "SOURCERR"}, "compatibilist"),
    ({"LEEWAY", "SOURCE", "RESP", "SOURCERR"}, "incompatibilist"),
    ({"NATURAL", "DETERM"}, "incompatibilist"),
    ({"GUARANTEE", "DETERM"}, "incompatibilist"),
    ({"LUCK", "DETERM"}, "incompatibilist"),
    ({"SOURCE", "RESP", "SOURCERR", "DETERM"}, "incompatibilist"),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
