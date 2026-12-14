"""Count semantic phenomena in cnl/corpus.json by surface patterns.

The patterns are cues, not parses: each count is an estimate. PHENOMENA.md
gives the counts after a hand check of the matches. Counts are over unique
claim texts and over atom texts.
Run from the repo root: uv run python -m cnl.scan_phenomena [category | --subfields]
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

W = r"\b"
CUES = {
    "universal": r"\b(every|each|all|any|always|never|whatever|whoever|wherever|no one|nothing|none|no \w+)\b",
    "existential": r"\b(some|something|someone|exists?|there (is|are)|sometimes|a \w+ that)\b",
    "nested quantifiers": r"\b(every|each|all|any|no)\b[^.:;]*\b(some|a|an|another|other)\b[^.:;]*\b(that|who|which|its|their|it|them)\b",
    "generalized quantifier": r"\b(most|many|few|much|little|a few|a large part|more than|at least|exactly one|more than one|only one|two distinct|both)\b",
    "bare plural / generic": r"^(?!(some|every|all|no|each|if|the|a|an|it|there|this|we|our|one)\b)[A-Z]?[a-z\-]+( [a-z\-]+)? (are|have|cause|exist|need|persist|change|deserve|own|lead|make|tend|share|respond|harm|give|count|depend)\b",
    "collective plural": r"\b(together|as a whole|share|shared|jointly|each other|one another|all together|common asset|a people|the parties|both later people|in common)\b",
    "mass noun": r"\b(evil|suffering|wealth|money|knowledge|justice|truth|consciousness|meat|water|clay|power|healthcare|evidence|content|information|well-being|crime|time|space|mathematics|logic|housing|labour|value|work)\b",
    "definite description": r"\b(the (original|liar|predictor|statue|lump|victim|driver|last|best|actual|right|main|only|one who|greatest|universe|world|state|government|law|veil|replica|bank|grandfather|chooser|virtuous agent|subject|speaker|concept|picture theory|wave function|continuum hypothesis)|god's|its own|their own)\b",
    "presupposition trigger": r"\b(still|again|already|stop|even|too|also|only|keeps?|continues?|remain|lose|lost|another|other|before the|after)\b",
    "anaphora": r"\b(it|its|they|them|their|theirs|he|him|his|she|her|such|so|these|those|this|that (mind|being|truth|pattern|belief|science|reasoning|disagreement|inference|relief|system|attachment|dependence|reasoning|idea|explanation|conjunction|justification))\b",
    "\"if so\" / cross-claim anaphora": r"^(If so|So |Such |That |These |Those |This |Even if he|On the desire theory, that|If those|If such)|\b(the two views|both bank verdicts|these two|both keep premises|the same reasoning|that reasoning|the two sentences|the two drivers)\b",
    "tense / time": r"\b(was|were|had|will|did|before|after|past|future|present|now|already|yet|later|earlier|today|ever|forever|since|until|when|while|time|times|once|then|year|years|decades?|generation|2050|2100|1850|2012)\b",
    "aspect / events / change": r"\b(starts?|started|ends?|ended|begins?|keeps? \w+ing|go on|goes on|continual|happens?|happened|change|changes|becom\w*|grow\w*|declin\w*|persist\w*|still|gradual|one at a time|rolling|staying|living|waking)\b",
    "alethic modality": r"\b(possibl\w*|possibility|necessar\w*|impossible|can|cannot|can't|could|might|must|able|unable|contingent|feasible|conceivable|world where|in every world|accessible)\b",
    "epistemic modality / probability": r"\b(probab\w*|likely|chance|credence|expected|expect\w*|risk\w*|reliable|predict\w*|on average|tend\w*|evidence leaves|one half|one third)\b",
    "deontic": r"\b(ought|may|must|permissible|impermissible|permit\w*|forbid\w*|duty|duties|obliged|obligation|right|rights|wrong\w*|justified|unjust|just|owe\w*|deserve\w*|allowed|allow|need not|rational|should)\b",
    "propositional attitude": r"\b(believ\w*|know\w*|desir\w*|wants?|intend\w*|judg\w*|thinks?|thought|hope|fear|aware|conscious of|accept\w*|trust\w*|care about|cares|perceiv\w*|understand\w*|doubt|assert\w*|says?|said|learn\w*|appear\w*|seem\w*|love\w*|prefer)\b",
    "attitude + embedded clause": r"\b(believ\w*|know\w*|desire|judg\w*|accept\w*|trust|says?|learn\w*|appear\w*) (that|whether|which|what|how|of|in|we|she|it|the)\b",
    "counterfactual / subjunctive": r"\b(would|could have|might have|had \w+ not|were (that|it|we)|if \w+ were|were an option|even if|otherwise|without \w+ing|would have|would then)\b",
    "causal / explanatory / grounding": r"\b(because|caus\w*|explain\w*|explanation|ground\w*|in virtue of|makes? (it|them|him|her|us|a|the|someone|something|their|our|one)|made|depends?|depend\w* on|rests? on|fix\w*|determin\w*|constitut\w*|supervene\w*|realiz\w*|consists? in|leads? to|lead \w+ to|so that|since|through|by (biology|psychology|necessitation)|comes? from|arise\w*|issue from|is what|just is|is nothing more|produce\w*|prevent\w*|bring\w* about|due to|responsible)\b",
    "comparative / degree": r"\b(better|worse|more|less|fewer|greater|richer|poorer|larger|smaller|higher|lower|most|least|best|worst|as much as|as \w+ as|far above|much|very|enough|too|equally|equal|same weight|than|maximal\w*|minimum|maximum|maximi\w*|highly|approximately|almost|barely|seriously|completely|wholly|partly|mainly|mostly)\b",
    "vagueness / imprecise predicate": r"\b(heap\w*|vague|borderline|sharp|cutoff|large|small|few|many|much|little|low|high|rich|poor|serious\w*|decent|healthy|enough|great|grave|heavy|young|old|well-off|very|far|near|approximately|almost|most|tend)\b",
    "kind terms / properties as objects": r"\b(kind|kinds|type|types|property|properties|universal\w*|trope\w*|concept\w*|feature|quality|qualities|role\w*|species|race|races|gender|category|categories|being a \w+|having \w+|the \w+ness|largeness|redness)\b",
    "nominalization / gerund subject": r"(^|: |, )(\b\w+ing\b)( \w+)? (is|are|does|makes?|needs?|has|gives?|harms?|leads?|helps?|benefits?|wrongs?)\b",
    "quotation / mention": r"'[^']+'",
    "self-reference / reflexive content": r"\b(this sentence|its own|itself|themselves|himself|oneself|applied to itself|of itself|own gödel|own thought|own judgment)\b",
    "hyperintensional context": r"\b(in virtue of|ground\w*|explain\w*|constitut\w*|consists? in|just is|is what|is nothing more|essence\w*|by its nature|informative|believe one necessary|hyperintensional|what makes|makes? \w+ (true|right|wrong|admirable|justified|matter|law))\b",
    "exhaustive classification (one of A, B, C)": r"(, or [a-z]|\beither\b.*\bor\b|\b\w+, \w+(,)? or \w+\b|one of|neither|in some and fails in others)",
    "non-material conditional": r"\b(if|only if|unless|when|whenever|given|needs|need|requires?|suffices?|enough for|implies|presupposes|rules out|incompatible|means)\b",
    "'needs' / 'suffices' (dependence conditionals)": r"\b(needs?|requires?|suffices?|is enough|presuppos\w*|rules? out|only if)\b",
    "argument-in-a-claim (so / since / then)": r"\b(so|since|therefore|thus|hence|then|because)\b|: ",
    "parenthetical label / gloss": r"\([^)]*\)",
    "example ('e.g.', 'such as')": r"\b(e\.g\.|such as|for example|as with|like)\b",
    "focus particle (only/even/alone/just)": r"\b(only|even|alone|just|merely|mere|solely|at most|at least|itself|themselves)\b",
    "negation scope / negative quantifier": r"\b(no|not|never|none|nothing|nowhere|neither|nor|without|lacks?|cannot|no one|non-\w+|un\w+able)\b",
    "evaluative / loaded wording": r"\b(genuine\w*|real(ly)?|true\b|merely|mere|serious\w*|grave|great|huge|vicious|arbitrary|trivial|brute|deep|really|truly|properly|rightly|wrongly|exploit\w*|tyrann\w*|oppress\w*|injustice|innocent|vulnerable|faultless|ideal\w*|decent|fair\w*)\b",
    "indexical / speaker-relative": r"\b(we|our|us|ours|ourselves|I|my|me|one's|one|now|today|here)\b",
}


def texts():
    data = json.loads((Path(__file__).parent / "corpus.json").read_text())
    seen, claims = set(), []
    for c in data["claims"]:
        if c["claim"] not in seen:
            seen.add(c["claim"])
            claims.append((c["id"], c["cluster"], c["claim"]))
    atoms = [(a["atom"], "atom", a["text"]) for a in data["atoms"]]
    return claims, atoms


def count(rows, pattern):
    rx = re.compile(pattern, re.IGNORECASE)
    return [r for r in rows if rx.search(r[2])]


def subfield_table(claims):
    """Percent of each subfield's claims that hit each cue."""
    from subfields import SUBFIELDS
    field = {c: f for f, cs in SUBFIELDS.items() for c in cs.split()}
    names = list(SUBFIELDS)
    size = Counter(field[r[1]] for r in claims)
    print("cue | " + " | ".join(f"{n[:10]} ({size[n]})" for n in names))
    for name, pattern in CUES.items():
        hits = Counter(field[r[1]] for r in count(claims, pattern))
        print(name + " | " + " | ".join(f"{100 * hits[n] // size[n]}%" for n in names))


def main():
    claims, atoms = texts()
    only = sys.argv[1] if len(sys.argv) > 1 else None
    if only == "--subfields":
        return subfield_table(claims)
    for name, pattern in CUES.items():
        if only and only not in name:
            continue
        hits = count(claims, pattern)
        by_cluster = Counter(r[1] for r in hits).most_common(6)
        print(f"{name}: claims {len(hits)}/{len(claims)}, atoms {len(count(atoms, pattern))}/{len(atoms)}")
        print("   top clusters:", ", ".join(f"{c} {n}" for c, n in by_cluster))
        if only:
            for r in hits:
                print("  ", r[0], "|", r[2])


if __name__ == "__main__":
    main()
