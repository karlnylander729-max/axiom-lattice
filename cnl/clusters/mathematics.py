"""Atlas English for the mathematics cluster."""
from cnl.lexicon import A, PN, add

A("mathematical"); A("approximately true")
PN("mathematics"); PN("science"); PN("our best science")
add("be about", "V2", 'v2be "about"')
add("be indispensable to", "V2", 'v2be "indispensable to"')

_SR = "every theory that belongs to our best science is approximately true"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "MATHKNOW": "We know some mathematical statement.",
    "FACTIVE": "It is necessary that every mathematical statement that we know is true.",
    "SEMUNIF": "It is necessary that every true mathematical statement is about some abstract "
               "object that exists.",
    "CAUSALK": "It is necessary that if both we know some mathematical statement and some "
               "mathematical statement is true, then no abstract mathematical object exists.",
    "INDISP": "Mathematics is indispensable to science.",
    "INDISPEXIST": f"If mathematics is indispensable to our best science and {_SR}, then some "
                   "abstract mathematical object exists.",
    "REALISM": _s(_SR),
    "ABSNAT": "No abstract object that exists is natural.",
}

HIDDEN = {
    "MATHOBJECTS": "Every abstract object that some mathematical statement is about is "
                   "mathematical.",
    "BESTSCIENCE": "If mathematics is indispensable to science, then mathematics is "
                   "indispensable to our best science.",
}

PACKS = ("T",)

NOTES = {
    "PACKS": "T: FACTIVE, SEMUNIF ('needs') and CAUSALK ('cannot') are read as necessity; T "
             "brings them to the actual world. No conflict holds without it.",
    "MATHKNOW": "'We know some mathematics' becomes 'we know some mathematical statement' "
                "(knowledge of statements; 'mathematics' as a mass noun has no quantifier).",
    "FACTIVE": "'Mathematical knowledge needs mathematical truth' becomes: necessarily, every "
               "mathematical statement that we know is true. Narrowed to 'we' (the knowers of "
               "MATHKNOW); a general 'some agent' would need 'we are agents'.",
    "TRUTH": "Atom Tm is 'some mathematical statement is true'. CAUSALK says 'literal' truth; "
             "the word is dropped and 'true' is read literally everywhere. The atom layer "
             "also has one atom for both. A fictionalist reading ('true in the story') would "
             "need a second predicate.",
    "SEMUNIF": "'Mathematical truth needs abstract objects' becomes: necessarily, every true "
               "mathematical statement is about some abstract object that exists. 'that "
               "exists' is part of 'needs abstract objects'; it lets ABSNAT and NATONLY apply.",
    "CAUSALK": "The claim is the main clause: knowledge, truth and abstract mathematical "
               "objects cannot all hold (necessity of a conditional). The colon gloss 'we "
               "cannot know literal truths about abstract objects' is the reason; it is "
               "dropped. Read as the gloss ('no true statement that we know is about an "
               "abstract object'), CAUSALK would not conflict with INDISP + INDISPEXIST "
               "without SEMUNIF: the objects that exist need not be the ones our known truths "
               "are about. The main clause is stronger than its gloss.",
    "MATHOBJECTS": "Hidden: SEMUNIF says 'abstract objects', CAUSALK says 'abstract "
                   "mathematical objects'. The conflict CAUSALK + FACTIVE + MATHKNOW + SEMUNIF "
                   "needs: every abstract object that some mathematical statement is about is "
                   "mathematical. The atom layer has one atom Ao for both.",
    "INDISP": "Kept: 'indispensable to science'. INDISPEXIST says 'our best science'; see "
              "BESTSCIENCE.",
    "BESTSCIENCE": "Hidden: INDISP says 'science', INDISPEXIST 'our best science'; the atom "
                   "layer has one atom Ix. Both INDISP conflicts need the bridge.",
    "INDISPEXIST": "'that science is approximately true' is the REALISM sentence (one atom "
                   "Sr): every theory that belongs to our best science is approximately true.",
    "REALISM": "'Our best theories' becomes 'every theory that belongs to our best science' "
               "(no possessive). The label '(scientific realism)' is dropped.",
    "ABSNAT": "'If abstract objects exist, they are not natural' becomes 'no abstract object "
              "that exists is natural' (no pronouns). NATONLY's 'every thing' has no "
              "restriction, so no 'is a thing' premise is needed.",
}
