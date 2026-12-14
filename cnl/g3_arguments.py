"""The five hardest claims (PHENOMENA.md) as Atlas English arguments (G3).

Each argument: premises, conclusion, the packs it is checked under, and
notes. "DEF" marks a definition written in Atlas English. "HIDDEN" marks a
premise the original claim needs but does not state.
"""
DEF_CONTINGENT = [
    "every contingent fact is such that both that fact holds and it is possible that "
    "that fact does not hold",
    "every fact that holds is such that if it is possible that that fact does not hold, "
    "then that fact is contingent",
]

MODALCOLLAPSE = dict(
    original="If every fact has an explanation that necessitates it, the conjunction of "
             "all contingent facts has one. A necessary explanation would make that "
             "conjunction necessary; a contingent one would be part of it and explain "
             "itself. So no fact is contingent.",
    premises=DEF_CONTINGENT + [
        # the principle of sufficient reason, with necessitation
        "every fact that holds is explained by some explanation that is such that both "
        "that explanation holds and it is necessary that if that explanation holds, then "
        "that fact holds",
        "every explanation is a fact",
        # the big conjunctive contingent fact
        "if some contingent fact holds, then the big fact is a contingent fact and every "
        "contingent fact is part of the big fact",
        # "a contingent one would be part of it and explain itself"
        "every explanation that is part of the big fact is such that if that explanation "
        "explains the big fact, then that explanation explains that explanation",
        "no explanation explains that explanation",
    ],
    conclusion="so, no fact is contingent",
    packs=(),
)

LOTTERY_PREMISES = [
    "some lottery is large",
    # the threshold, de re: of each ticket, that it loses
    "every ticket that belongs to that lottery is such that we rationally believe that "
    "that ticket loses the draw",
    "we rationally believe that some ticket that belongs to that lottery wins the draw",
    "it is necessary that no ticket is such that both that ticket wins the draw and that "
    "ticket loses the draw",
]
LOTTERY = dict(
    original="In a large lottery where every ticket has the same chance, the threshold "
             "makes it rational to believe of each ticket that it loses; conjunction then "
             "gives the inconsistent belief that all lose and one wins.",
    premises=LOTTERY_PREMISES,
    conclusion="so, we rationally believe that both every ticket that belongs to that "
               "lottery loses the draw and some ticket that belongs to that lottery wins "
               "the draw",
    packs=("AGGREGATION", "CONJUNCTION"),
)

DEF_TRUTH = [
    "every proposition that is true is a truth",
    "every truth is such that both that truth is a proposition and that truth is true",
]
FITCH = "the statement that both that truth is true and no knower knows that truth"
KNOWABILITY_LEMMAS = [
    # "otherwise 'p, and no knower knows p' would be a truth"
    dict(premises=DEF_TRUTH,
         conclusion=f"so, every truth that no knower knows is such that {FITCH} is a truth",
         packs=("TRUTH", "COMPREHENSION")),
    # "... which it cannot be [known]"
    dict(premises=[],
         conclusion=f"so, every truth is such that it is necessary that no knower knows {FITCH}",
         packs=("FACTIVITY", "DISTRIBUTION", "TRANSPARENCY")),
]
KNOWABILITY = dict(
    original="If every truth is knowable, every truth is known: otherwise 'p, and no finite "
             "knower knows p' would be a knowable truth, which it cannot be.",
    premises=[f"every truth that no knower knows is such that {FITCH} is a truth",
              f"every truth is such that it is necessary that no knower knows {FITCH}"],
    conclusion="so, if every truth is such that it is possible that some knower knows that "
               "truth, then every truth is such that some knower knows that truth",
    packs=(),
)

SELF = "that bystander"
SELFCOST_CLAIM = (
    f"every bystander that is such that were it the case that {SELF} can turn the "
    f"trolley onto {SELF}, it would be the case that {SELF} does not turn the trolley "
    f"onto {SELF} is such that it is forbidden that {SELF} turns the trolley onto the one")
SELFCOST = dict(
    original="A bystander who would not turn the trolley onto himself, were that an option, "
             "may not turn it onto the one.",
    premises=[SELFCOST_CLAIM, "Bob is a bystander",
              "were it the case that Bob can turn the trolley onto Bob, it "
              "would be the case that Bob does not turn the trolley onto Bob"],
    conclusion="so, it is forbidden that Bob turns the trolley onto the one",
    packs=("RUSSELLIAN",),
)
BOB_CF = "were it the case that Bob can turn the trolley onto Bob, it would be the case that Bob"
CEM = (f"so, either {BOB_CF} turns the trolley onto Bob or {BOB_CF} does not turn the trolley "
       "onto Bob")

BIVSHARP_CLAIM = (
    "if every meaningful statement is such that either that statement is true or that "
    "statement is false and some number is enough for a heap, then some number is such that "
    "both the statement that that number is enough for a heap is false and the statement "
    "that the successor of that number is enough for a heap is true")
BIVSHARP_HIDDEN = [
    "every number is such that the statement that that number is enough for a heap is "
    "meaningful",
    "one is not enough for a heap",
]
BIVSHARP = dict(
    original="If every meaningful statement is true or false and heaps exist, then for some "
             "number n, 'n grains make a heap' is false and 'n + 1 grains make a heap' is true.",
    premises=BIVSHARP_HIDDEN,
    conclusion="so, " + BIVSHARP_CLAIM,
    packs=("TRUTH", "FALSITY", "COMPREHENSION", "ARITHMETIC"),
)
