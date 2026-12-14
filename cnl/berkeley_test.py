"""Acceptance test for compiling claims, not atoms.

The atom layer gives Berkeley's route to God as valid:
  UNPERCEIVED: Up;  PERCEIVEDBYGOD: Up -> Yp;  PERCEIVERISGOD: Yp -> Y.
Here each claim is written from its own English words. The mind-independence
clause of PERCEIVEDBYGOD is dropped (the idealist branch), which only helps
the route. Run: uv run python -m cnl.berkeley_test
"""
from engine.solver import prove

UNPERC = "(physical({0}) and not (exists c. (creature(c) and perceives(c, {0}))))"

CLAIMS = {
    # Physical objects go on existing when no human or animal perceives them.
    "UNPERCEIVED": "exists o. " + UNPERC.format("o"),
    # If [objects] exist when no creature perceives them, some mind that is not
    # a creature perceives them.  (each such object has some such perceiver)
    "PERCEIVEDBYGOD": "forall o. (" + UNPERC.format("o") + " -> exists m. "
                      "(mind(m) and not creature(m) and perceives(m, o)))",
    # If a mind that is not a creature perceives every object that no creature
    # perceives, that mind is God, so God exists.  (one perceiver for all)
    "PERCEIVERISGOD": "(exists m. (mind(m) and not creature(m) and forall o. (" +
                      UNPERC.format("o") + " -> perceives(m, o)))) -> god_exists",
}

# The premise the atom layer silently assumes (ENCODING_REVIEW: PERCEIVERISGOD).
ONEPERCEIVER = ("(forall o. (" + UNPERC.format("o") + " -> exists m. (mind(m) and not "
                "creature(m) and perceives(m, o)))) -> exists m. (mind(m) and not creature(m) "
                "and forall o. (" + UNPERC.format("o") + " -> perceives(m, o)))")


def main():
    plain = prove(list(CLAIMS.values()), "god_exists")
    print("compiled from the claims:", plain.status)
    if plain.countermodel:
        print(plain.countermodel)
    fixed = prove(list(CLAIMS.values()) + [ONEPERCEIVER], "god_exists")
    print("with the hidden premise 'one perceiver for all':", fixed.status)


if __name__ == "__main__":
    main()
