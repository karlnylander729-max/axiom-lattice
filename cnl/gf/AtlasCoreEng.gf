concrete AtlasCoreEng of AtlasCore = open AtlasRes, Prelude in {
  lincat
    Claim, Conj, Cl, ClX, Slash, A, AP, Adv, Doc = {s : Str} ;
    Num = {s : Str ; a : Ag} ;
    N2 = {s : Ag => Str ; c : Str} ;
    CN, Kind, N = {s : Ag => Str} ;
    NP, PN = {s : Str ; a : Ag} ;
    VP = VPT ;
    V1 = {s : Ag => Str ; neg : Ag => Str ; inf : Str ; ger : Str} ;
    VS = {s : Ag => Str ; inf : Str ; ger : Str} ;
    V2 = V2T ;
    V3 = {s : Ag => Str ; inf : Str ; ger : Str ; mid : Str} ;
  lin
    Simple c = c ;
    If a b = {s = "if" ++ a.s ++ "," ++ "then" ++ b.s} ;
    OnlyIf a b = {s = a.s ++ "only" ++ "if" ++ b.s} ;
    So c = {s = "so" ++ "," ++ c.s} ;
    SoIf a b = {s = "so" ++ "," ++ "if" ++ a.s ++ "," ++ "then" ++ b.s} ;
    Iff a b = {s = a.s ++ "if" ++ "and" ++ "only" ++ "if" ++ b.s} ;
    One c = c ;
    And c cs = {s = c.s ++ "and" ++ cs.s} ;
    Either a b = {s = "either" ++ a.s ++ "or" ++ b.s} ;
    Either3 a b c = {s = "either" ++ a.s ++ "or" ++ b.s ++ "or" ++ c.s} ;

    Pred np vp = {s = np.s ++ vp.s ! np.a} ;
    DocTrue d = {s = d.s ++ "is" ++ "true"} ;
    DocFalse d = {s = d.s ++ "is" ++ "false"} ;
    BothCl a b = {s = "both" ++ a.s ++ "and" ++ b.s} ;
    Nec c = {s = "it" ++ "is" ++ "necessary" ++ "that" ++ c.s} ;
    Poss c = {s = "it" ++ "is" ++ "possible" ++ "that" ++ c.s} ;
    Oblig c = {s = "it" ++ "is" ++ "obligatory" ++ "that" ++ c.s} ;
    Perm c = {s = "it" ++ "is" ++ "permitted" ++ "that" ++ c.s} ;
    Forb c = {s = "it" ++ "is" ++ "forbidden" ++ "that" ++ c.s} ;
    Past c = {s = "it" ++ "was" ++ "the" ++ "case" ++ "that" ++ c.s} ;
    Fut c = {s = "it" ++ "will" ++ "be" ++ "the" ++ "case" ++ "that" ++ c.s} ;
    AlwaysPast c = {s = "it" ++ "has" ++ "always" ++ "been" ++ "the" ++ "case" ++ "that" ++ c.s} ;
    AlwaysFut c = {s = "it" ++ "will" ++ "always" ++ "be" ++ "the" ++ "case" ++ "that" ++ c.s} ;
    CF a b = {s = "were" ++ "it" ++ "the" ++ "case" ++ "that" ++ a.s ++ "," ++
                  "it" ++ "would" ++ "be" ++ "the" ++ "case" ++ "that" ++ b.s} ;
    NomNec c = {s = "it" ++ "is" ++ "physically" ++ "necessary" ++ "that" ++ c.s} ;
    NomPoss c = {s = "it" ++ "is" ++ "physically" ++ "possible" ++ "that" ++ c.s} ;
    NotCl c = {s = "it" ++ "is" ++ "not" ++ "the" ++ "case" ++ "that" ++ c.s} ;
    Given a b = {s = "given" ++ "that" ++ b.s ++ "," ++ a.s} ;
    Because a b = {s = "because" ++ b.s ++ "," ++ a.s} ;
    InVirtue a b = {s = "in" ++ "virtue" ++ "of" ++ "the" ++ "fact" ++ "that" ++ b.s ++ "," ++ a.s} ;
    ItIsA x c = {s = "it" ++ "is" ++ x.s ++ "that" ++ c.s} ;
    UseCl c = c ;
    IfX a b = {s = "if" ++ a.s ++ "," ++ "then" ++ b.s} ;
    EitherX a b = {s = "either" ++ a.s ++ "or" ++ b.s} ;
    EitherX3 a b c = {s = "either" ++ a.s ++ "or" ++ b.s ++ "or" ++ c.s} ;

    Every cn = {s = "every" ++ cn.s ! S3 ; a = S3} ;
    Some cn = {s = "some" ++ cn.s ! S3 ; a = S3} ;
    No cn = {s = "no" ++ cn.s ! S3 ; a = S3} ;
    NotEvery cn = {s = "not" ++ "every" ++ cn.s ! S3 ; a = S3} ;
    Most cn = {s = "most" ++ cn.s ! P ; a = P} ;
    Many cn = {s = "many" ++ cn.s ! P ; a = P} ;
    Few cn = {s = "few" ++ cn.s ! P ; a = P} ;
    Both cn = {s = "both" ++ cn.s ! P ; a = P} ;
    Neither cn = {s = "neither" ++ cn.s ! S3 ; a = S3} ;
    The cn = {s = "the" ++ cn.s ! S3 ; a = S3} ;
    Only cn = {s = "only" ++ cn.s ! P ; a = P} ;
    Generic cn = {s = cn.s ! P ; a = P} ;
    AtLeast n cn = {s = "at" ++ "least" ++ n.s ++ cn.s ! n.a ; a = n.a} ;
    AtMost n cn = {s = "at" ++ "most" ++ n.s ++ cn.s ! n.a ; a = n.a} ;
    Exactly n cn = {s = "exactly" ++ n.s ++ cn.s ! n.a ; a = n.a} ;
    one_Num = {s = "one" ; a = S3} ; two_Num = {s = "two" ; a = P} ; three_Num = {s = "three" ; a = P} ;
    UsePN p = p ;
    That n = {s = "that" ++ n.s ! S3 ; a = S3} ;
    ThatN2 n = {s = "that" ++ n.s ! S3 ; a = S3} ;
    StatementThat c = {s = "the" ++ "statement" ++ "that" ++ c.s ; a = S3} ;
    Succ n = {s = "the" ++ "successor" ++ "of" ++ "that" ++ n.s ! S3 ; a = S3} ;
    Gerund v = {s = v.ger ; a = S3} ;
    UseKind k = k ;
    RelVP k v = {s = \\a => k.s ! a ++ "that" ++ v.s ! a} ;
    RelSlash k sl = {s = \\a => k.s ! a ++ "that" ++ sl.s} ;
    OtherThan k np = {s = \\a => k.s ! a ++ "other" ++ "than" ++ np.s} ;
    UseN n = n ;
    Mod a k = {s = \\n => a.s ++ k.s ! n} ;
    OfN2 n np = {s = \\a => n.s ! a ++ n.c ++ np.s} ;
    SlashV2 np v = {s = np.s ++ v.s ! np.a ++ v.c} ;
    SlashNegV2 np v = {s = np.s ++ v.neg ! np.a ++ v.c} ;

    UseV1 v = vp v.s v.inf v.ger ;
    NegV1 v = vpNeg v.neg v.inf v.ger ;
    ComplV2 v np = vp (\\a => v.s ! a ++ v.c ++ np.s) (v.inf ++ v.c ++ np.s) (v.ger ++ v.c ++ np.s) ;
    NegV2 v np = vpNeg (\\a => v.neg ! a ++ v.c ++ np.s) (v.inf ++ v.c ++ np.s) (v.ger ++ v.c ++ np.s) ;
    Passive v np = cop (v.pp ++ v.c ++ "by" ++ np.s) ;
    ComplV3 v x y = vp (\\a => v.s ! a ++ x.s ++ v.mid ++ y.s) (v.inf ++ x.s ++ v.mid ++ y.s)
                       (v.ger ++ x.s ++ v.mid ++ y.s) ;
    NegV3 v x y = vpNeg (\\a => do ! a ++ "not" ++ v.inf ++ x.s ++ v.mid ++ y.s)
                        (v.inf ++ x.s ++ v.mid ++ y.s) (v.ger ++ x.s ++ v.mid ++ y.s) ;
    ComplVS v c = vp (\\a => v.s ! a ++ "that" ++ c.s) (v.inf ++ "that" ++ c.s) (v.ger ++ "that" ++ c.s) ;
    NegVS v c = vpNeg (\\a => do ! a ++ "not" ++ v.inf ++ "that" ++ c.s)
                      (v.inf ++ "that" ++ c.s) (v.ger ++ "that" ++ c.s) ;
    IsA x = cop x.s ;
    IsNotA x = copNot x.s ;
    IsAP x = cop x.s ;
    IsNotAP x = copNot x.s ;
    IsCN k = vp (\\a => be ! a ++ ind ! a ++ k.s ! a) ("be" ++ art ++ k.s ! S3) ("being" ++ art ++ k.s ! S3) ;
    IsNotCN k = vpNeg (\\a => be ! a ++ "not" ++ ind ! a ++ k.s ! a) ("be" ++ art ++ k.s ! S3)
                      ("being" ++ art ++ k.s ! S3) ;
    IsPN p = cop p.s ;
    MoreA x np = cop ("more" ++ x.s ++ "than" ++ np.s) ;
    IsIdent np = cop ("identical" ++ "to" ++ np.s) ;
    IsNotIdent np = copNot ("identical" ++ "to" ++ np.s) ;
    BothVP v w = vp (\\a => "both" ++ v.s ! a ++ "and" ++ w.s ! a) ("both" ++ v.inf ++ "and" ++ w.inf)
                    ("both" ++ v.ger ++ "and" ++ w.ger) ;
    EitherVP v w = vp (\\a => "either" ++ v.s ! a ++ "or" ++ w.s ! a) ("either" ++ v.inf ++ "or" ++ w.inf)
                      ("either" ++ v.ger ++ "or" ++ w.ger) ;
    InOrderTo v w = vp (\\a => v.s ! a ++ "in" ++ "order" ++ w.to) (v.inf ++ "in" ++ "order" ++ w.to)
                       (v.ger ++ "in" ++ "order" ++ w.to) ;
    SuchThat c = cop ("such" ++ "that" ++ c.s) ;
    AdvVP adv v = vp (\\a => adv.s ++ v.s ! a) (adv.s ++ v.inf) (adv.s ++ v.ger) ;
    Ought v = vp (\\a => "ought" ++ v.to) ("be" ++ "obliged" ++ v.to) ("being" ++ "obliged" ++ v.to) ;
    Permitted v = cop ("permitted" ++ v.to) ;
    Forbidden v = cop ("forbidden" ++ v.to) ;
    Can v = vp (\\a => "can" ++ v.inf) ("be" ++ "able" ++ v.to) ("being" ++ "able" ++ v.to) ;
    Cannot v = vp (\\a => "cannot" ++ v.inf) ("be" ++ "unable" ++ v.to) ("being" ++ "unable" ++ v.to) ;
}
