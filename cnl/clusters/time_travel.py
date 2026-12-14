"""Atlas English for the time_travel cluster."""
from cnl.lexicon import A, N, PN, V1, V2

A("present"); N("child", "children")

PN("Tim"); PN("Grandfather")
V1("travel", "into the past")
V2("kill")

_TT = "it is possible that some person travels into the past"
_FIXED = "given that Grandfather has some child, Tim cannot kill Grandfather"

CLAIMS = {
    "TIMETRAVEL": _TT[0].upper() + _TT[1:] + ".",
    "CANKILL": f"If {_TT}, then Tim can kill Grandfather.",
    "CANNOTKILL": f"If {_TT}, then {_FIXED}.",
    "NOBOTH": f"It is not the case that both Tim can kill Grandfather and {_FIXED}.",
    "NOPASTTOVISIT": "If only present things exist, then it is necessary that no person "
                     "travels into the past.",
}

NOTES = {
    "TIMETRAVEL": "'Time travel into the past is possible' becomes 'it is possible that some "
                  "person travels into the past'.",
    "CANKILL": "Lewis's names: Tim is the time traveller, Grandfather is his grandfather "
               "(relational nouns like 'his grandfather' are outside the grammar). 'with a gun, "
               "the skill and the chance' and 'before his father was conceived' are dropped: "
               "the grammar has no 'before' clause. 'can' is the grammar's possibility, relative "
               "to no extra facts.",
    "CANNOTKILL": "Wave 2: 'cannot' relative to the fixed past ('given that Grandfather has "
                  "some child, Tim cannot kill Grandfather'). The fact held fixed is that the "
                  "grandfather lived to have children; 'has some child' keeps it without tense "
                  "('lived to', 'before his father was conceived' are lost). The gloss 'the "
                  "past cannot be changed' is the reason for holding that fact fixed; it is "
                  "dropped. Before wave 2 this was absolute 'necessary that Tim does not kill "
                  "Grandfather', which gave a false NEW conflict with CANKILL.",
    "NOBOTH": "Wave 2: the denial of relativity is stated for Lewis's case: the absolute "
              "'can' and the 'cannot' given the fixed fact do not both hold. The general form "
              "('no one, for any act and any facts held fixed') needs quantification over "
              "facts and act types, so the schematic generality is lost; the instance is what "
              "the conflict uses. Without NOBOTH the three other claims are consistent "
              "(Lewis's compossibility reply), so the old NEW conflict is gone.",
    "NOPASTTOVISIT": "If only present things exist, then it is necessary that no person "
                     "travels into the past.",
}

NOTES = {
    "TIMETRAVEL": "'Time travel into the past is possible' becomes 'it is possible that some "
                  "person travels into the past'.",
    "CANKILL": "Lewis's names: Tim is the time traveller, Grandfather is his grandfather "
               "(relational nouns like 'his grandfather' are outside the grammar). 'with a gun, "
               "the skill and the chance' and 'before his father was conceived' are dropped: "
               "the grammar has no 'before' clause. 'can' is the grammar's possibility, relative "
               "to no extra facts.",
    "CANNOTKILL": "'cannot kill him' becomes 'it is necessary that Tim does not kill "
                  "Grandfather' ('cannot' as not-possible is not in the grammar; 'can not' "
                  "reads possibly-not). The reason ('the grandfather in fact lived to have "
                  "children: the past cannot be changed') is dropped.",
    "NEW": "NEW conflict {TIMETRAVEL, CANKILL, CANNOTKILL} in FOL: 'can' and 'necessarily not' "
           "contradict at one world, so NOBOTH is not needed. This is not a new philosophical "
           "conflict: it shows that the grammar's absolute 'can' has NOBOTH built in. Lewis's "
           "reply (drop NOBOTH) is not expressible until 'can' can be relative to facts.",
    "NOPASTTOVISIT": "'only the present exists' is the persistence wording 'only present things "
                     "exist' (atom Pz). 'impossible' becomes 'it is necessary that no person "
                     "travels into the past'.",
}
