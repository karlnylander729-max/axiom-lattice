"""Laws of nature cluster: can our actions lead to worlds where our laws fail?

Free will imports KEEPLAWS from here: with KEEPPAST and determinism it
gives the Consequence Argument (proven from primitives in
lean/NoChoice.lean). Run: uv run laws.py
"""
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster

ATOMS = atoms("Kl", "Hl", "Gv")

KEEPLAWS = Axiom("KEEPLAWS", "No available act leads to a world where our laws fail.",
                 "Kl", lambda w: w["Kl"])

AXIOMS = [
    KEEPLAWS,
    Axiom("SUMMARYLAWS", "Laws only summarize what happens.", "Hl", lambda w: w["Hl"],
          sources="Lewis 1973"),
    Axiom("SUMMARYCHOICE", 'If laws only summarize what happens and do not govern it, some available act leads to a world where our laws of nature fail.', "Hl → ¬Kl", lambda w: not w["Hl"] or not w["Kl"],
          sources="Beebee & Mele 2002",
          proof="lean/AuditMetaphysics.lean: MetaAudit.SUMMARYCHOICE"),
    Axiom("GOVERNING", "Laws govern what happens (by necessitation, or as primitive laws).", "Gv",
          lambda w: w["Gv"],
          sources="Armstrong 1983 (necessitation); Maudlin 2007 (primitive laws)"),
    Axiom("RIVALS", "Laws do not both merely summarize and govern.", "¬(Hl ∧ Gv)",
          lambda w: not (w["Hl"] and w["Gv"]),
          proof="lean/Metaphysics.lean: Laws.RIVALS"),
    Axiom("GOVKEEP", "If laws govern, no act leads to a world where they fail (contested).",
          "Gv → Kl", lambda w: not w["Gv"] or w["Kl"],
          sources="cf. van Inwagen 1983; contested",
          proof="lean/AuditMetaphysics.lean: MetaAudit.GOVKEEP"),
]

# One name per response; a position joins the responses it makes.
LABELS = {frozenset({k}): v for k, v in {
    "KEEPLAWS": "we could act so that a law would be broken (local miracles: Lewis 1981; Beebee & Mele 2002)",
    "SUMMARYLAWS": "governing laws (Armstrong 1983; Maudlin 2007)",
    "GOVERNING": "laws as summaries of what happens (Lewis 1973)",
    "SUMMARYCHOICE": "summary laws we still cannot act against",
    "RIVALS": "laws both summarize and govern",
    "GOVKEEP": "governing laws we could act against",
}.items()}
NAME = namer(LABELS)

# Familiar views: what laws are, then whether we could act against them.
CORES = {frozenset(k): v for k, v in [
    ({"GOVERNING"}, "laws as summaries of what happens (Lewis 1973)"),
    ({"KEEPLAWS"}, "we could act so that a law would be broken (local miracles: Lewis 1981; Beebee & Mele 2002)"),
    # Law eliminativism denies both rival views of laws; its drop set is not maximal (a variant
    # core: REJECTS adds GOVERNING to the governing-laws drop, which stays).
    ({"SUMMARYLAWS", "GOVERNING"}, "no laws of nature (van Fraassen 1989; Mumford 2004)"),
]}
REJECTS = {frozenset(k): frozenset(v) for k, v in [
    ({"SUMMARYLAWS", "GOVERNING"}, {"GOVERNING"}),
]}


if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
