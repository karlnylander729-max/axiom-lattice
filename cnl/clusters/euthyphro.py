"""Atlas English for the euthyphro cluster."""
from cnl.lexicon import N, A, PN, V2, V1have

N("moral obligation"); N("command"); N("atheist")
A("divine"); A("arbitrary")
PN("morality")
V1have("moral knowledge")
V2("constitute")

_DC = "every moral obligation is constituted by some divine command"
_KC = ("it is necessary that every person that has moral knowledge knows of some divine "
       "command")

CLAIMS = {
    "DCT": _DC[0].upper() + _DC[1:] + ".",
    "COMMANDARBITRARY": f"If {_DC}, then morality is arbitrary.",
    "NOTARBITRARY": "Morality is not arbitrary.",
    "DCTGOD": f"It is necessary that if {_DC}, then God exists.",
    "DCTKNOW": f"If {_DC}, then {_KC}.",
    "ATHEISTKNOW": "Some atheist has moral knowledge.",
    "KCNOATHEIST": f"If {_KC}, then no atheist has moral knowledge.",
}

NOTES = {
    "DCT": "'God's commands' becomes 'some divine command' (the grammar has no possessive). "
           "'Divine' is read as 'given by God'.",
    "COMMANDARBITRARY": "'Commands make acts right' is read as DCT, as the atom layer does "
                        "(one atom Dc). 'Morality would be arbitrary' (atom gloss) becomes "
                        "'morality is arbitrary'.",
    "DCTGOD": "'Needs' read as necessity. Not used by any conflict, so no pack is needed.",
    "DCTKNOW": "'Moral knowledge needs knowing God's commands' becomes: necessarily, every "
               "person that has moral knowledge knows of some divine command. 'Knows of' is "
               "de re: it does not say the person knows that the command is God's. On that "
               "reading an atheist can meet the condition, which is the standard reply "
               "(Adams). KCNOATHEIST asserts the opposite; the atom layer has no way to see "
               "this tension. The 'On divine command theory' frame is the antecedent.",
    "ATHEISTKNOW": "'Atheists have moral knowledge' read as existential: some atheist does.",
    "KCNOATHEIST": "'Atheists lack it' read as 'no atheist has moral knowledge'.",
}
