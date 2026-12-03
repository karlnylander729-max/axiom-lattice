"""Word senses: does each base word's gloss fit how the atlas uses it?

A base word (vocabulary.PRIMITIVES) has one gloss. A claim can use the word in
another sense: «right» glossed «morally correct» but used as a noun («a right to
vote»). This module lists every use of every base word that site/data.js links
as a «word» segment (claim segs, readsSegs, atomSegs, term definitions), and
gives a crude part-of-speech check for test_word_senses_fit.

The check is a heuristic, not a tagger:
- Gloss classes: each «;» part of a gloss is VERB («to …», «past form of …»,
  «as a verb, …»), NOUN («a/an/the/one/what/how/something …», «plural of …»,
  «as a noun, …», or a noun phrase: its first word is a plural or a base word
  whose own gloss starts as a noun), else ADJ (adjectives, adverbs, the rest).
- Use classes, from the words around the use: VERB after to/will/would/can/
  could/may/might/must/shall/should/does/do/did/cannot, an -s form after a
  subject pronoun or before an object, and every -ed/-ing form; NOUN after a
  determiner (a, the, no, their, …) when no noun follows, and other -s forms
  (plurals); ATTR after a determiner with a noun next; ADJ after is/are/be/
  seem/become or «very».
- Fit: NOUN needs a NOUN gloss; VERB needs a VERB gloss; ADJ and ATTR fail only
  on a VERB-only gloss (a noun can modify a noun and stand after «is»), and ATTR
  also passes for a participle form.
Run: uv run senses.py > /tmp/senses.txt   (every word: gloss, classes, uses)
"""
import json
import re
from collections import defaultdict
from pathlib import Path

import vocabulary

DATA = Path(__file__).parent / "site" / "data.js"
DETERMINERS = set("a an the no any every each some their its his her our my your this these "
                  "those another whose".split())
MODALS = set("will would can could may might must shall should cannot".split())
AUX = MODALS | {"do", "does", "did"}  # «does not X»: X is a verb («does better» is not)
# «to» marks a verb only after these (else it is often a preposition: «a right to life»).
TO_VERB = set("ought able unable have has had want wants need needs try tries order used going "
              "allowed free likely wrong permissible required choose chooses refuse fail fails seem "
              "seems tend tends how whether".split())
SUBJECTS = set("it he she who one someone something everyone anyone nobody everything nothing".split())
COPULAS = set("is are was were be been being seem seems become becomes very".split())
NOUN_STARTS = set("a an the one what how something someone anything everything whatever all".split())
FUNCTION_WORDS = vocabulary.FUNCTION | set(vocabulary.LOGICAL)
NOT_NOUN_LEAD = set("not of in on at about with without by very more less most able being having".split())

# Reviewed 2026-12-03: the heuristic flags these, but the gloss fits the use.
WORD_SENSES_OK = {
    "still": "an adverb after a modal («can still have»)",
    "now": "an adverb after a modal («cannot now reason»)",
    "say": "«Some say …»: «some» read as a determiner",
    "sufficient": "«each sufficient on its own»: «each» read as a determiner",
    "actual": "«its actual and possible instances»: an adjective before «and»",
    "poor": "«the poor»: an adjective standing for people",
    "rich": "«the rich»: an adjective standing for people",
    "old": "«the old»: an adjective standing for people",
    "disabled": "«the disabled»: an adjective standing for people",
    "guilty": "«the guilty»: an adjective standing for people",
    "innocent": "«the innocent»: an adjective standing for people",
    "worse": "«the worse off», «the worse for it»: adjective idioms",
    "better": "«goes no better», «a better and a worse judgment»: the noun is left out",
    "smaller": "«a smaller very happy one»: the noun is left out",
    "mental": "«a mental one», «the mental»: the noun is left out",
    "natural": "«the natural»: the noun is left out (natural facts)",
    "ought": "«an ought»: the philosophers' noun for a duty; the gloss fits",
    "society": "the gloss is a noun phrase («people living together») the rule reads as ADJ",
    "liberty": "the gloss is a noun phrase («being free») the rule reads as ADJ",
    "freedom": "the gloss is a noun phrase («being free») the rule reads as ADJ",
    "punishment": "the gloss is a noun phrase («harm given») the rule reads as ADJ",
    "insight": "the gloss is a noun phrase («understanding of») the rule reads as ADJ",
    "resistance": "the gloss is a noun phrase («acting against») the rule reads as ADJ",
    "reasoning": "the gloss is a noun phrase («thinking that») the rule reads as ADJ",
    "worth": "the gloss «worth: having enough value» covers «the worth of»",
    "hurt": "«is hurt»: a past participle (passive)",
    "cut": "«are cut»: a past participle (passive)",
    "overcome": "«can be overcome»: a past participle (passive)",
    "structure": "«structured»: having a structure; the gloss fits",
    "place": "«well placed»: in a good position; the gloss fits",
}

# Real misfits: the gloss does not fit a use. The lead fixes them (a two-sense gloss
# «…; as a verb, …» or a new TERM), then removes the word here. Value: the proposed fix.
WORD_SENSES_PENDING = {
    # Another meaning: the gloss misleads.
    # Same meaning, other word class: the gloss reads oddly at the use.
}


def load_atlas():
    return json.loads(DATA.read_text()[len("const ATLAS = "):-2])


def seg_lists(atlas):
    """(where, segs) for every segmented text in the atlas."""
    for cid, c in atlas["claims"].items():
        yield f"claim {cid}", c["segs"]
        yield f"reads {cid}", c["readsSegs"]
    for k, segs in atlas["atomSegs"].items():
        yield f"atom {k}", segs
    for t, e in atlas["terms"].items():
        yield f"term «{t}»", e["segs"]


def tokens(segs):
    """[shown, kind, key] per word: links as they are, plain words with kind None."""
    out = []
    for s in segs:
        if isinstance(s, list):
            out.append(s)
        else:
            found = re.findall(r"[A-Za-zà-ÿ][A-Za-zà-ÿ'’-]*|[.,;:!?()«»—]", s)
            out += [[w, None, None] for w in found]  # punctuation stays: it breaks the context
    return out


def usages(atlas):
    """{word key: [(where, toks, i)]}: every «word» link, with its tokens and index."""
    uses = defaultdict(list)
    for where, segs in seg_lists(atlas):
        toks = tokens(segs)
        for i, (_, kind, key) in enumerate(toks):
            if kind == "word":
                uses[key].append((where, toks, i))
    return uses


def context(toks, i, n=4):
    words = [t[0] for t in toks[max(0, i - n):i]] + [f"«{toks[i][0]}»"] + [t[0] for t in toks[i + 1:i + 1 + n]]
    return " ".join(words)


def part_class(part, glosses):
    """VERB, NOUN, PART (past form: verb and adjective) or ADJ for one «;» part of a gloss."""
    part = part.strip().lower()
    for label, cls in (("as a verb,", "VERB"), ("as a noun,", "NOUN")):
        if part.startswith(label):
            return cls
    part = re.sub(r"^of [^,:]+[,:] |^[a-z]+: ", "", part)
    words = [w.strip(",:()") for w in part.split()] + [""]
    if part.startswith("past form of"):
        return "PART"
    if words[0] == "to" and words[1] not in ("a", "an", "the"):
        return "VERB"
    if words[0] in NOUN_STARTS or part.startswith("plural of") or is_noun_word(words[0], glosses):
        return "NOUN"
    lead_ok = words[0] not in NOT_NOUN_LEAD and not words[0].endswith(("ing", "ly"))
    return "NOUN" if lead_ok and is_noun_word(words[1], glosses) else "ADJ"


def is_noun_word(word, glosses):
    """A base word (or its plural) whose gloss starts as a noun: «a …», «the …», «what …»."""
    gloss = glosses.get(word) or glosses.get(word[:-1]) or glosses.get(word[:-2]) or ""
    return gloss.split(" ")[0].lower() in NOUN_STARTS - {"how", "all"}


def gloss_classes(gloss, glosses):
    """The set of classes a gloss covers (one per «;» part)."""
    return {part_class(p, glosses) for p in re.split(r";|\balso:", gloss) if p.strip()}


def form(shown, key):
    """How the shown form differs from the key: 's', 'ed', 'ing', 'ly' or '' (the base form)."""
    w, k = shown.lower(), key.lower()
    if w == k or not w.startswith(k[:-1]):
        return ""
    for end in ("ing", "ed", "ly", "s"):
        if w.endswith(end) and not k.endswith(end):
            return end
    return ""


def usage_class(toks, i):
    """NOUN, VERB, ADJ, ATTR or None (no signal) for the word at toks[i]."""
    low = [t[0].lower() for t in toks]
    prev, prev2 = (low[i - 1] if i else ""), (low[i - 2] if i > 1 else "")
    nxt = toks[i + 1] if i + 1 < len(toks) else ["", None, None]
    f = form(toks[i][0], toks[i][2])
    if f == "ly" or low[i].endswith("ly"):
        return None  # an adverb
    if low[i].endswith(("'s", "’s")):
        return "NOUN"  # a possessor
    verb_slot = prev in MODALS or prev == "to" and prev2 in TO_VERB or prev == "not" and prev2 in AUX
    if f in ("ed", "ing") or verb_slot and not f:
        return "VERB"
    if f == "s":
        return "VERB" if prev in SUBJECTS else "NOUN" if prev in DETERMINERS else None
    if prev in DETERMINERS:
        return "ATTR" if modifies(nxt) else "NOUN"
    return "ADJ" if prev in COPULAS else None


def modifies(nxt):
    """Whether the next token is a content word (or «being», «one»), so the word before it modifies it."""
    w = nxt[0].lower()
    return bool(nxt[1]) or w in ("being", "one", "ones") or w.isalpha() and w not in FUNCTION_WORDS


def fits(use, classes, shown, key):
    """Whether a gloss with these classes covers a use of this class."""
    if "PART" in classes:
        return True  # a past form: verb, adjective, or a noun («those chosen»)
    if use in ("NOUN", "VERB"):
        return use in classes
    if use == "ATTR" and form(shown, key) in ("ed", "ing"):
        return True
    return classes != {"VERB"}


def misfits(atlas, glosses):
    """{word: [(use class, where, context)]} for every use its gloss does not cover."""
    out = defaultdict(list)
    for key, uses in usages(atlas).items():
        classes = gloss_classes(glosses[key], glosses)
        for where, toks, i in uses:
            use = usage_class(toks, i)
            if use and not fits(use, classes, toks[i][0], key):
                out[key].append((use, where, context(toks, i)))
    return out


def report(atlas):
    """Every base word used in the atlas, most used first: gloss, classes, each use."""
    glosses = vocabulary.PRIMITIVES
    uses = usages(atlas)
    for key in sorted(uses, key=lambda k: (-len(uses[k]), k)):
        classes = "/".join(sorted(gloss_classes(glosses[key], glosses)))
        print(f"\n{key} ({len(uses[key])} uses) [{classes}]: {glosses[key]}")
        for where, toks, i in uses[key]:
            print(f"  {usage_class(toks, i) or '-':5} {where}: {context(toks, i)}")


if __name__ == "__main__":
    report(load_atlas())
