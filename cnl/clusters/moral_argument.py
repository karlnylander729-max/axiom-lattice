"""Atlas English for the moral_argument cluster."""
from cnl.lexicon import N, A, AP

A("moral"); N("fact"); AP("independent of human attitudes"); A("brute")

CLAIMS = {
    "MORALGROUND": "If some moral fact is independent of human attitudes, then either God "
                   "exists or every moral fact that is independent of human attitudes is "
                   "brute.",
    "NOBRUTEMORALS": "No moral fact that is independent of human attitudes is brute.",
}

NOTES = {
    "MORALGROUND": "'hold independently of human attitudes' is the metaethics predicate "
                   "'is independent of human attitudes'. 'brute necessary truths: nothing "
                   "outside them makes them hold' becomes the adjective 'brute'; its gloss "
                   "('necessary, and nothing outside the fact makes it hold') is not spelled "
                   "out: 'outside them' needs a part-whole relation between a fact and what "
                   "makes it hold.",
    "NOBRUTEMORALS": "The reason 'the authority of such a fact over us needs something that "
                     "makes it hold' is dropped: 'authority over us' and 'something that makes "
                     "it hold' have no Atlas English link to 'brute' while 'brute' is opaque.",
}
