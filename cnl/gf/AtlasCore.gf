-- Atlas English syntax. One reading per sentence by construction:
-- scope follows surface order; "that N" picks the nearest accessible
-- referent with head noun N; one relative clause per noun; adverbs come
-- before the verb; binary sentence operators are prefixed ("both", "either",
-- "if", "because", "in virtue of the fact that").
abstract AtlasCore = {
  cat
    Claim ; Conj ; Cl ; ClX ; NP ; CN ; Kind ; VP ; Slash ; Num ;
    N ; N2 ; A ; AP ; PN ; V1 ; V2 ; V3 ; VS ; Adv ; Doc ;
  fun
    Simple : Conj -> Claim ;
    If     : Conj -> Conj -> Claim ;         -- if A, then B
    OnlyIf : Conj -> Conj -> Claim ;         -- A only if B
    So     : Conj -> Claim ;                 -- so, A (conclusion of an argument)
    SoIf   : Conj -> Conj -> Claim ;         -- so, if A, then B
    Iff    : Conj -> Conj -> Claim ;         -- A if and only if B
    One    : Cl -> Conj ;
    And    : Cl -> Conj -> Conj ;            -- right-nested only
    Either : Cl -> Cl -> Conj ;              -- either A or B
    Either3 : Cl -> Cl -> Cl -> Conj ;       -- either A or B or C

    Pred   : NP -> VP -> Cl ;
    DocTrue, DocFalse : Doc -> Cl ;
    BothCl : Cl -> Cl -> Cl ;                -- both A and B
    Nec, Poss, Oblig, Perm, Forb : ClX -> Cl ;   -- it is necessary that ...
    Past, Fut, AlwaysPast, AlwaysFut : ClX -> Cl ; -- it was the case that ...
    CF : Cl -> Cl -> Cl ;                    -- were it the case that A, it would be the case that B
    NomNec, NomPoss : ClX -> Cl ;            -- it is physically necessary that ...
    NotCl : ClX -> Cl ;                      -- it is not the case that ...
    Given : Cl -> Cl -> Cl ;                 -- given that B, A (B restricts A's modals)
    Because : Cl -> Cl -> Cl ;               -- because B, A
    InVirtue : Cl -> Cl -> Cl ;              -- in virtue of the fact that B, A
    ItIsA : A -> ClX -> Cl ;                 -- it is A that ...
    UseCl : Cl -> ClX ;
    IfX : Cl -> Cl -> ClX ;                  -- if A, then B (embedded)
    EitherX : Cl -> Cl -> ClX ;              -- either A or B (embedded)
    EitherX3 : Cl -> Cl -> Cl -> ClX ;

    Every, Some, No, NotEvery, Most, Many, Few, Both, Neither, The, Only : CN -> NP ;
    Generic : CN -> NP ;                     -- bare plural
    AtLeast, AtMost, Exactly : Num -> CN -> NP ;
    one_Num, two_Num, three_Num : Num ;
    UsePN  : PN -> NP ;
    That   : N -> NP ;                       -- anaphor
    ThatN2 : N2 -> NP ;                      -- that critic
    StatementThat : Cl -> NP ;               -- the statement that A
    Succ   : N -> NP ;                       -- the successor of that N
    Gerund : VP -> NP ;                      -- lying, punishing every innocent person
    UseKind  : Kind -> CN ;
    RelVP    : Kind -> VP -> CN ;
    RelSlash : Kind -> Slash -> CN ;
    OtherThan : Kind -> NP -> CN ;           -- philosopher other than Bob
    UseN : N -> Kind ;
    Mod  : A -> Kind -> Kind ;
    OfN2 : N2 -> NP -> Kind ;                -- critic of Bob
    SlashV2    : NP -> V2 -> Slash ;
    SlashNegV2 : NP -> V2 -> Slash ;

    UseV1, NegV1 : V1 -> VP ;
    ComplV2, NegV2 : V2 -> NP -> VP ;
    Passive : V2 -> NP -> VP ;
    ComplV3, NegV3 : V3 -> NP -> NP -> VP ;
    ComplVS, NegVS : VS -> Cl -> VP ;
    IsA, IsNotA : A -> VP ;
    IsAP, IsNotAP : AP -> VP ;
    IsCN, IsNotCN : Kind -> VP ;
    IsPN : PN -> VP ;
    MoreA : A -> NP -> VP ;                  -- is more A than NP
    IsIdent, IsNotIdent : NP -> VP ;         -- is (not) identical to NP
    BothVP, EitherVP : VP -> VP -> VP ;      -- both lies and suffers
    InOrderTo : VP -> VP -> VP ;             -- lies in order to help Bob
    SuchThat : ClX -> VP ;
    AdvVP : Adv -> VP -> VP ;                -- punctually finishes ...
    Ought, Permitted, Forbidden, Can, Cannot : VP -> VP ; -- ought to ..., cannot ...
}
