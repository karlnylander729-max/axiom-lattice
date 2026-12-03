"""Universal healthcare cluster: whether the government has a duty to pay, from
taxes, for at least a decent minimum of healthcare for everyone. Values: a right to healthcare, fair
equality of opportunity, self-ownership. Facts, each its own empirical claim
tied to the values by an if-claim: whether systems paid for by the government
give as good health at a lower cost, and whether they make patients wait longer
and give less access to new drugs.

The anchor and the right are for «at least a decent minimum» (Audit N1): the
textbook middle view (Buchanan 1984; Dworkin 2000, prudent insurance) holds
both, so it is not filed with those who deny any right to healthcare.

Imports SELFOWNERSHIP (atom Ow) from self-ownership (capitalism, drug laws and
immigration share it). Run: uv run healthcare.py
"""
import selfownership
from dictionary import atoms
from lattice import Axiom
from report import namer, report_cluster, split_label

SELFOWNERSHIP = next(a for a in selfownership.AXIOMS if a.id == "SELFOWNERSHIP")

ATOMS = atoms("Ld", "Ly", "Oe", "Ow", "Yz", "Wx")

AXIOMS = [
    Axiom("PUBLICHEALTH", "The government has a duty to pay, from taxes, for at least a decent "
          "minimum of healthcare for everyone living in the country.", "Ld", lambda w: w["Ld"]),
    Axiom("HEALTHRIGHT", "Everyone has a right to at least a decent minimum of healthcare, whether "
          "or not they can pay.", "Ly", lambda w: w["Ly"],
          sources="Daniels 1985; criticized by Sade 1971"),
    Axiom("RIGHTTAXES", "If everyone has a right to at least a decent minimum of healthcare, the "
          "government has a duty to pay, from taxes, for at least a decent minimum of healthcare "
          "for everyone living in the country.", "Ly → Ld",
          lambda w: not w["Ly"] or w["Ld"],
          proof="lean/AuditPolicy.lean: Health.RIGHTTAXES"),
    Axiom("FAIROPPORTUNITY", "Justice needs people with the same talents and effort to have the "
          "same chances in life (fair equality of opportunity).", "Oe", lambda w: w["Oe"],
          sources="Rawls 1971; Daniels 1985"),
    Axiom("OPPORTUNITYCARE", "If justice needs people with the same talents and effort to have the "
          "same chances in life, everyone has a right to at least a decent minimum of healthcare: "
          "disease takes such chances away.",
          "Oe → Ly", lambda w: not w["Oe"] or w["Ly"],
          sources="Daniels 1985",
          proof="lean/AuditPolicy.lean: Health.OPPORTUNITYCARE"),
    SELFOWNERSHIP,
    Axiom("TAXCARE", "If each person completely owns their own body, talents and labour, the "
          "government has no duty to pay, from taxes, even for a decent minimum of healthcare for "
          "everyone: "
          "taxing people's earnings to pay for the healthcare of others takes their labour "
          "without their consent.", "Ow → ¬Ld", lambda w: not w["Ow"] or not w["Ld"],
          sources="Nozick 1974; Sade 1971",
          proof="lean/AuditPolicy.lean: Health.TAXCARE"),
    Axiom("PUBLICCHEAPER", "Systems in which the government pays for everyone's healthcare give "
          "health as good as systems in which most people pay through private insurance, at a "
          "lower total cost.", "Yz", lambda w: w["Yz"],
          sources="Papanicolas, Woskie & Jha 2018; criticized by Cannon & Tanner 2007"),
    Axiom("CHEAPERDUTY", "If a system in which the government pays gives as good health at a lower "
          "total cost, the government has a duty to pay, from taxes, for at least a decent minimum "
          "of healthcare for everyone living in the country.", "Yz → Ld", lambda w: not w["Yz"] or w["Ld"],
          proof="lean/AuditPolicy.lean: Health.CHEAPERDUTY"),
    Axiom("PUBLICWAITS", "Systems in which the government pays for everyone's healthcare make "
          "patients wait longer for healthcare, and give them less access to new drugs, than "
          "systems in which most people pay through private insurance.", "Wx", lambda w: w["Wx"],
          sources="Cannon & Tanner 2007"),
    Axiom("WAITSDUTY", "If systems in which the government pays make patients wait longer and give "
          "them less access to new drugs, the government has no duty to pay, from taxes, even for a "
          "decent minimum of healthcare for everyone.", "Wx → ¬Ld", lambda w: not w["Wx"] or not w["Ld"],
          proof="lean/AuditPolicy.lean: Health.WAITSDUTY"),
]

# One name per dropped claim; a position joins the names of the claims it drops.
LABELS = {frozenset({k}): v for k, v in {
    "PUBLICHEALTH": "the government has no duty to pay even for a decent minimum of healthcare",
    "HEALTHRIGHT": "there is no right even to a decent minimum of healthcare",
    "RIGHTTAXES": "a right to healthcare can be met without paying from taxes",
    "FAIROPPORTUNITY": "justice does not need fair equality of opportunity",
    "OPPORTUNITYCARE": "fair equality of opportunity gives no right to healthcare",
    "SELFOWNERSHIP": "no one completely owns their own body, talents and labour",
    "TAXCARE": "self-ownership allows taxes for healthcare",
    "PUBLICCHEAPER": "government-paid systems do not give as good health at a lower cost",
    "CHEAPERDUTY": "a lower cost gives the government no duty to pay",
    "PUBLICWAITS": "government-paid systems are not worse for waiting and new drugs",
    "WAITSDUTY": "longer waits and fewer new drugs do not outweigh healthcare for everyone",
}.items()}
NAME = namer(LABELS)
# Recognised views, keyed by the claims they drop. The answers on the two facts (cost and
# waiting) and their if-claims are SIDE cores (also lines), so each view can be reached with
# either answer to a fact. Sources sit only on the versions their authors hold (nested cores,
# Round 3 holder sweep): Daniels and Dworkin reject the waiting bridge (a right is not lost to
# waiting times) and take no side on the fact; Sade rejects the cost bridge and, as a libertarian
# who denies any right to the services of others, fair equality of opportunity as a demand of
# justice.
CORES = {frozenset(k): v for k, v in [
    ({"SELFOWNERSHIP", "WAITSDUTY"}, "universal healthcare as a right: everyone has a right to at "
                                     "least a decent minimum of healthcare, and the government "
                                     "ought to pay for it from taxes (Daniels 1985; cf. Dworkin "
                                     "2000)"),
    ({"SELFOWNERSHIP"}, "universal healthcare as a right: everyone has a right to at least a decent "
                        "minimum of healthcare, and the government ought to pay for it from taxes"),
    ({"TAXCARE"}, "universal healthcare within self-ownership: owning oneself does not rule out "
                  "taxes that pay for everyone's healthcare"),
    ({"PUBLICHEALTH", "RIGHTTAXES"}, "a right met by compulsory insurance: everyone has a right to "
                                     "at least a decent minimum of healthcare, but the government "
                                     "may meet it by making people buy private insurance and "
                                     "helping those who cannot pay"),
    ({"PUBLICHEALTH", "HEALTHRIGHT", "CHEAPERDUTY", "FAIROPPORTUNITY"}, "no right to healthcare: "
                                                                        "healthcare is bought like "
                                                                        "other services, and owning "
                                                                        "oneself rules out taxes "
                                                                        "that pay for it (Sade 1971)"),
    ({"PUBLICHEALTH", "HEALTHRIGHT"}, "no right to healthcare: healthcare is bought like other "
                                      "services, and owning oneself rules out taxes that pay for it"),
]}
# Order sets the lead version of each view (export ranks versions by SIDE order): the one that
# grants the facts and rejects the bridge, since the named holders argue from rights and take
# no side on waiting times or cost.
SIDE = {frozenset(k): v for k, v in [
    ({"WAITSDUTY"}, "longer waits and fewer new drugs do not outweigh healthcare for everyone"),
    ({"PUBLICWAITS"}, "government-paid systems are not worse for waiting and new drugs"),
    ({"CHEAPERDUTY"}, "a lower cost gives the government no duty to pay"),
    ({"PUBLICCHEAPER"}, "government-paid systems do not give as good health at a lower cost"),
    ({"OPPORTUNITYCARE"}, "fair equality of opportunity gives no right to healthcare"),
    ({"FAIROPPORTUNITY"}, "justice does not need fair equality of opportunity"),
]}
# The nested cores keep the also lines of the claims they absorb.
ALSO = {frozenset({"SELFOWNERSHIP", "WAITSDUTY"}): (SIDE[frozenset({"WAITSDUTY"})],),
        frozenset({"PUBLICHEALTH", "HEALTHRIGHT", "CHEAPERDUTY", "FAIROPPORTUNITY"}):
            (SIDE[frozenset({"CHEAPERDUTY"})], SIDE[frozenset({"FAIROPPORTUNITY"})])}
REJECTS = {}
# Round 6 symmetry: the compulsory-insurance view also has the versions that reject
# self-ownership or its bridge, as the universal-healthcare views do. Each is a nested core
# (no source) and a variant (REJECTS of its own extra). The «no right» views keep both: their
# name asserts the premise.
_name = split_label(CORES[frozenset({"PUBLICHEALTH", "RIGHTTAXES"})])[0]
for _premise in ("SELFOWNERSHIP", "TAXCARE"):
    _key = frozenset({"PUBLICHEALTH", "RIGHTTAXES", _premise})
    CORES[_key] = _name
    REJECTS[_key] = frozenset({_premise})
    ALSO[_key] = (LABELS[frozenset({_premise})],)

if __name__ == "__main__":
    report_cluster(ATOMS, AXIOMS, NAME)
