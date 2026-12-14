"""The Atlas English lexicon: one entry per word sense.

gen_lexicon.py writes gf/AtlasLex.gf and gf/AtlasLexEng.gf from this table.
The FOL predicate of an entry is its GF function name without the category
suffix. Two senses with the same surface word must get different surface
forms (e.g. "free" and "politically free"); this is how Atlas English
blocks equivocation.
"""
import re


def slug(text):
    return re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_")


def q(*words):
    return " ".join(f'"{w}"' for w in words)


def verb(v):
    """'perceive' or ('beat', 'beat', 'beaten') -> a GF V expression."""
    return f"(mkV {q(v)})" if isinstance(v, str) else f"(irr {q(*v)})"


def base(v):
    return v if isinstance(v, str) else v[0]


ENTRIES = []  # (fun, cat, lin)


def add(name, cat, lin):
    """Raw entry: name gives the slug (the FOL predicate), lin is GF code."""
    ENTRIES.append((f"{slug(name)}_{cat}", cat, lin))


def N(sg, pl=None):
    add(sg, "N", f"noun (mkN {q(sg, pl) if pl else q(sg)})")


def N2(sg, prep="of", pl=None):
    """Relational noun: 'critic of X'. The predicate is critic_of(x, X)."""
    add(f"{sg} {prep}", "N2", f"n2 (mkN {q(sg, pl) if pl else q(sg)}) {q(prep)}")


def A(w):
    add(w, "A", f"word {q(w)}")


def AP(w):
    add(w, "AP", f"word {q(w)}")


def Adv(w):
    add(w, "Adv", f"word {q(w)}")


def Doc(w):
    add(w, "Doc", f"word {q(w)}")


def PN(w, plural=False):
    add(w, "PN", f"pn {q(w)} {'P' if plural else 'S3'}")


def V1(v, rest=""):
    add(f"{base(v)} {rest}", "V1", f"v1 {verb(v)} {q(rest) if rest else '[]'}")


def V1have(rest):
    add(f"have {rest}", "V1", f"v1 haveV {q(rest)}")


def V1modal(m, mneg, rest):
    add(f"{m} {rest}", "V1", f"modal {q(m)} {q(mneg)} {q(rest)}")


def V2(v, prep=""):
    add(f"{base(v)} {prep}", "V2", f"v2 {verb(v)} {q(prep) if prep else '[]'}")


def V3(v, mid):
    add(f"{base(v)} {mid}", "V3", f"v3 {verb(v)} {q(mid)}")


def VS(v):
    add(base(v), "VS", f"vs {verb(v)}")


# --- G1: idealism and theology ---------------------------------------------
for w in ["object", "creature", "mind", "world", "evil", "suffering", "event",
          "good", "thing", "nonbeliever"]:
    N(w)
for w in ["feasible", "physical", "natural", "free", "human", "gratuitous",
          "mind-independent", "mind-dependent", "nonresistant"]:
    A(w)
PN("God"); PN("we", plural=True); PN("the actual world")
V1("exist"); V1have("hands"); V1have("source freedom")
for v in ["perceive", "directly perceive", "contain", "create", "cause"]:
    V2(v)
V2(("beat", "beat", "beaten")); V2(("know", "knew", "known"), "of")
V3("justify", "in allowing")
VS(("know", "knew", "known"))
Doc("determinism")

# --- G2: the Atlas Inference Suite -----------------------------------------
for w in ["empiricist", "philosopher", "thinker", "miracle", "occurrence", "virtue",
          "disposition", "trait", "zombie", "being", "proposition", "truth-bearer",
          "theist", "believer", "agent", "action", "theory", "citizen", "law",
          "law of nature", "lawgiver", "regularity", "argument",
          "conclusion"]:
    N(w)
N("person", "people")
for w in ["abstract", "rational", "valid", "conscious", "wise", "responsible", "sound", "moral"]:
    A(w)
for w in ["politically free", "visible in the evening"]:
    AP(w)
PN("Hesperus"); PN("Phosphorus"); PN("gravitation")
for v in ["admire", "fear", "refute", "respect"]:
    V2(v)
add("have", "V2", "v2 haveV []")
V1("act"); V1("deliberate")
Adv("freely"); Adv("sincerely")
for w in ["dualism", "libertarianism", "skepticism"]:
    Doc(w)

# --- G2: FraCaS section 1, rewritten ---------------------------------------
for w in ["tenor", "man", "delegate", "European", "committee member", "commissioner",
          "Swede", "Scandinavian", "Irishman", "Nobel prize", "result", "Canadian resident",
          "individual"]:
    N(w)
N("businessman", "businessmen")
N("resident of the North American continent", "residents of the North American continent")
N("resident of a member state", "residents of a member state")
N("resident of a western country", "residents of a western country")
N("resident of a major western country", "residents of a major western country")
for w in ["Italian", "great", "leading", "Swedish", "German", "British", "modest", "Irish",
          "Portuguese", "female", "male", "excellent", "indispensable", "interesting"]:
    A(w)
A("Scandinavian")  # same property as the noun: see SHARED
for w in ["from Sweden", "from Scandinavia", "from Portugal", "from southern Europe",
          "resident in Europe", "resident outside Europe"]:
    AP(w)
PN("Pavarotti"); PN("the report"); PN("the survey"); PN("the Nobel prize for literature")
V1("want", "to be a great tenor"); V1("want", "to be great")
V1(("sing", "sang", "sung"), "popular music"); V1("like", "popular music")
V1(("take", "took", "taken"), "part in the concert")
V1("contribute", "fees to charity"); V1("publish", "results")
V1(("come", "came", "come"), "cheap"); V1(("spend", "spent", "spent"), "time at home")
V1modal("can", "cannot", "travel freely within Europe")
V1have("the right to live in Europe")
V2("finish"); V2(("win", "won", "won")); V2("obtain")
Adv("punctually"); Adv("often")

# --- G3: the five hardest sentences ---------------------------------------------
for w in ["fact", "explanation", "number", "statement", "truth", "knower",
          "ticket", "lottery", "bystander"]:
    N(w)
for w in ["contingent", "true", "false", "meaningful", "large"]:
    A(w)
AP("enough for a heap")
V1(("hold", "held", "held")); V1("win", "the draw"); V1("lose", "the draw")
V2("explain"); V2(("know", "knew", "known")); V2("belong", "to")
add("be part of", "V2", 'v2be "part of"')
V3("turn", "onto")
VS("rationally believe")
for w in ["the big fact", "the trolley", "the one", "one", "Bob"]:
    PN(w)

# --- G4 wave 1: core vocabulary for the new constructs --------------------------
for w in ["wrong", "permissible", "innocent", "happy", "unjust", "rich", "poor"]:
    A(w)
V1("lie"); V1("suffer"); V1("vote"); V1(("think", "thought", "thought"))
V2("punish"); V2("help"); V2(("hurt", "hurt", "hurt"))
for w in ["promise", "state", "society", "law"]:
    pass
N("king"); N("France"); N("bird"); N("crime")
V1(("fly", "flew", "flown"))

# --- G4 wave 2 -------------------------------------------------------------------
N2("critic")

# Predicates that two categories share on purpose.
SHARED = {"scandinavian", "know", "learn"}
