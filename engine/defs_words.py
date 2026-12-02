"""Competing definitions of contested base words that had none: «morally right», «morally wrong»,
«what one ought to do» and «law of nature» (2026-12-01, for the word popovers: vocabulary.WORD_READINGS).

A module of its own whose name sorts last: engine.atoms merges the groups in name order, so these
concepts come after every older one. Share links carry a concept's index (site/contest.js readingCode),
so a concept added before an older one would change what old links say.

Each reading states the view in the words of an atlas atom where one exists:
- outcomes: Ac (act consequentialism; defs_acting OUTBETTER: some option has a better outcome);
- moral rules: Dn and Mz (deontology; violates(a, c) with a moral rule c);
- virtue: Vr (an act is right iff every virtuous agent with that option chooses it);
- divine command: Dc (God commands; GOD is an actual God-like being);
- reasons first, value first, ought first: the normative debate (Rf, Vf, Of);
- summary and governing laws: Hl and Gv (laws).
No new atom, axiom or postulate: the readings are only definitions to compare and to pick.
"""

from .defs_acting import GOD, OUTBETTER, VIRTUOUS

DEFS = {}
POSTULATES = []
SKIPPED = {}

_BETTER_OPTION = OUTBETTER.format(a="a", b="b")  # option b has a better outcome than act a

CONCEPTS = {
    "morally right": [
        ("outcomes: no option open to the agent has a better outcome", "a",
         f"act(a) and exists x. (option(a, x) and forall b. (option(b, x) -> not {_BETTER_OPTION}))"),
        ("moral rules: it violates no moral rule", "a",
         "act(a) and not (exists c. (rule(c) and moral(c) and violates(a, c)))"),
        ("virtue: every virtuous agent who has the option chooses it", "a",
         "act(a) and forall x. ((" + VIRTUOUS.format(x="x") + " and option(a, x)) -> chooses(x, a))"),
        ("divine command: God commands it", "a",
         "exists g x. (" + GOD.format("g") + " and commands(g, x, a))"),
    ],
    "morally wrong": [
        ("outcomes: some other option open to the agent has a better outcome", "a",
         f"act(a) and exists x b. (option(a, x) and option(b, x) and {_BETTER_OPTION})"),
        ("moral rules: it violates a moral rule", "a",
         "act(a) and exists c. (rule(c) and moral(c) and violates(a, c))"),
        ("virtue: no virtuous agent who has the option chooses it", "a",
         "act(a) and forall x. ((" + VIRTUOUS.format(x="x") + " and option(a, x)) -> not chooses(x, a))"),
        ("divine command: God forbids it", "a",
         "exists g. (" + GOD.format("g") + " and forbids(g, a))"),
    ],
    "what one ought to do": [
        ("reasons first: a reason for doing it outweighs every reason for not doing it", "a",
         "exists r. (reason(r, a) and forall n s. ((opposite(n, a) and reason(s, n)) -> outweighs(r, s)))"),
        ("value first: no option open to the agent has a better outcome", "a",
         f"exists x. (option(a, x) and forall b. (option(b, x) -> not {_BETTER_OPTION}))"),
        ("ought first: basic, not analysed (it uses ought itself)", "a", "exists x. ought(x, a)"),
    ],
    "law of nature": [
        ("summary: it summarizes what happens and governs nothing", "l",
         "(exists e. (happens(e) and summarizes(l, e))) and not (exists e. governs(l, e))"),
        ("governing: it governs what happens", "l", "exists e. (happens(e) and governs(l, e))"),
    ],
}
