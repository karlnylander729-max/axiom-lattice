"""Atlas English for the metaphilosophy cluster."""
from cnl.lexicon import N, A, AP, PN, V1, V2, add

N("statement"); N("fact"); N("judgment"); N("factor")
N("intuition about cases", "intuitions about cases")
A("philosophical"); A("natural"); A("true"); A("cultural"); A("presentation-order")
AP("evidence"); AP("continuous with the natural sciences")
PN("philosophy")
V1("use", "only the methods of the natural sciences")
V2("vary", "with")
add("be irrelevant to the truth of", "V2", 'v2be "irrelevant to the truth of"')
add("know a priori", "VS",
    '{s = \\\\a => fin (irr "know" "knew" "known") ! a ++ "a" ++ "priori" ; '
    'inf = "know" ++ "a" ++ "priori" ; ger = "knowing" ++ "a" ++ "priori"}')

_MQ = "philosophy uses only the methods of the natural sciences"
_PY = "some philosophical statement is such that we know a priori that that statement is true"
_NOPY = "no philosophical statement is such that we know a priori that that statement is true"
_AP = "some statement is such that we know a priori that that statement is true"
_IA = "every intuition about cases is evidence"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "METHODNATURALISM": f"{_s(_MQ)[:-1]} and philosophy is continuous with the natural sciences.",
    "NATURALEMPIRICAL": f"If {_MQ}, then {_NOPY}.",
    "INTUITIONEVIDENCE": _s(_IA),
    "INTUITIONAPRIORI": f"If {_IA}, then {_PY}.",
    "VARIATION": "Some intuition about cases varies with some cultural factor that is "
                 "irrelevant to the truth of that intuition about cases and some intuition "
                 "about cases varies with some presentation-order factor that is irrelevant "
                 "to the truth of that intuition about cases.",
    "VARIATIONDEFEATS": "No judgment that varies with some factor that is irrelevant to the "
                        "truth of that judgment is evidence.",
    "PHILAPRIORI": f"If {_PY}, then {_AP}.",
    "NATMETHOD": f"If only natural facts exist, then {_MQ}.",
}

HIDDEN = {
    "INTUITIONJUDGMENT": "Every intuition about cases is a judgment.",
}

NOTES = {
    "METHODNATURALISM": "'uses only the methods of the natural sciences' and 'continuous with "
                        "the natural sciences' are opaque predicates of the name 'philosophy'. "
                        "The label '(methodological naturalism)' is dropped.",
    "NATURALEMPIRICAL": "'If so' is the first conjunct of METHODNATURALISM (atom Mq). "
                        "'philosophical knowledge is a priori' uses the apriori cluster's "
                        "form: we know a priori that a philosophical statement is true.",
    "INTUITIONEVIDENCE": "The generic 'intuitions about cases are evidence' is read as "
                         "universal: a bare generic allows exceptions and would not meet "
                         "VARIATIONDEFEATS. 'in philosophy' names the cluster's domain and is "
                         "dropped, so the predicate 'evidence' is the same as in "
                         "VARIATIONDEFEATS.",
    "INTUITIONAPRIORI": "The reason 'intuitions are intellectual seemings, not perceptual "
                        "experiences' is dropped; it would also undercut INTUITIONJUDGMENT.",
    "VARIATION": "'differ between cultures' and 'with the order in which the cases are "
                 "given' become two existential claims with the factors 'cultural factor' and "
                 "'presentation-order factor'. 'neither makes a difference to which answer is "
                 "true' becomes 'irrelevant to the truth of that intuition about cases'. The "
                 "existential reading is the weakest that the data supports.",
    "VARIATIONDEFEATS": "'Judgments that differ with factors irrelevant to their truth' "
                        "becomes 'no judgment that varies with some factor that is irrelevant "
                        "to the truth of that judgment' (universal, no exceptions).",
    "INTUITIONJUDGMENT": "Hidden: VARIATIONDEFEATS is about judgments, VARIATION and "
                         "INTUITIONEVIDENCE about intuitions. The atom layer assumes an "
                         "intuition is a judgment. INTUITIONAPRIORI's reason ('intellectual "
                         "seemings') is the view that denies it, so this is a real gap.",
    "PHILAPRIORI": "True by form alone, correctly: a philosophical statement known a priori "
                   "is a statement known a priori. The atom layer needs it as an axiom only "
                   "because Py and Ap are separate atoms.",
    "NATMETHOD": "'only natural facts exist' uses the grammar's 'only Ns'. The reason 'there "
                 "is nothing else for a priori methods to discover' is dropped. The consequent "
                 "is Mq only, without 'continuous with them'.",
}
