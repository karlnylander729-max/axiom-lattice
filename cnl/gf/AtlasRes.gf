resource AtlasRes = open ParadigmsEng, ResEng, CatEng, Prelude in {
  param Ag = S3 | P ;
  oper
    -- "a universal", "a one-off", "an hour": the listed prefixes win over the vowel rule
    art : Str = pre {"a" ; "a" / strs {"uni" ; "use" ; "usu" ; "eu" ; "one" ; "Euro" ; "Eu"} ;
                     "an" / strs {"a" ; "e" ; "i" ; "o" ; "u" ; "hour" ; "hon"}} ;
    ind : Ag => Str = table {S3 => art ; P => []} ;
    be : Ag => Str = table {S3 => "is" ; P => "are"} ;
    do : Ag => Str = table {S3 => "does" ; P => "do"} ;
    fin : V -> Ag => Str = \v -> table {S3 => v.s ! VPres ; P => v.s ! VInf} ;
    noun : N -> {s : Ag => Str} = \n ->
      {s = table {S3 => n.s ! Sg ! Nom ; P => n.s ! Pl ! Nom}} ;
    word : Str -> {s : Str} = \w -> {s = w} ;
    -- verbs: finite (by agreement), infinitive, gerund
    v1 : V -> Str -> {s : Ag => Str ; neg : Ag => Str ; inf : Str ; ger : Str} = \v, rest ->
      {s = \\a => fin v ! a ++ rest ; neg = \\a => do ! a ++ "not" ++ v.s ! VInf ++ rest ;
       inf = v.s ! VInf ++ rest ; ger = v.s ! VPresPart ++ rest} ;
    modal : Str -> Str -> Str -> {s : Ag => Str ; neg : Ag => Str ; inf : Str ; ger : Str} =
      \m, mneg, rest -> {s = \\_ => m ++ rest ; neg = \\_ => mneg ++ rest ;
                         inf = "be" ++ "able" ++ "to" ++ rest ; ger = "being" ++ "able" ++ "to" ++ rest} ;
    -- neg: the finite negated form ("does not admire", "is not part of")
    V2T : Type = {s : Ag => Str ; neg : Ag => Str ; inf : Str ; ger : Str ; pp : Str ; c : Str} ;
    v2 : V -> Str -> V2T = \v, c ->
      {s = fin v ; neg = \\a => do ! a ++ "not" ++ v.s ! VInf ; inf = v.s ! VInf ;
       ger = v.s ! VPresPart ; pp = v.s ! VPPart ; c = c} ;
    v2be : Str -> V2T = \w ->
      {s = \\a => be ! a ++ w ; neg = \\a => be ! a ++ "not" ++ w ; inf = "be" ++ w ;
       ger = "being" ++ w ; pp = w ; c = []} ;
    n2 : N -> Str -> {s : Ag => Str ; c : Str} = \n, c -> {s = (noun n).s ; c = c} ;
    v3 : V -> Str -> {s : Ag => Str ; inf : Str ; ger : Str ; mid : Str} = \v, m ->
      {s = fin v ; inf = v.s ! VInf ; ger = v.s ! VPresPart ; mid = m} ;
    vs : V -> {s : Ag => Str ; inf : Str ; ger : Str} = \v ->
      {s = fin v ; inf = v.s ! VInf ; ger = v.s ! VPresPart} ;
    pn : Str -> Ag -> {s : Str ; a : Ag} = \w, a -> {s = w ; a = a} ;
    irr : Str -> Str -> Str -> V = \a, b, c -> mkV a b c ;
    haveV : V = mkV "have" "has" "had" "had" "having" ;
    -- verb phrases
    -- to: the form after "ought", "permitted", "in order": "to lie", "not to lie"
    VPT : Type = {s : Ag => Str ; inf : Str ; ger : Str ; to : Str} ;
    vp : (Ag => Str) -> Str -> Str -> VPT = \s, i, g -> {s = s ; inf = i ; ger = g ; to = "to" ++ i} ;
    -- a negated VP from its finite form and its positive infinitive and gerund
    vpNeg : (Ag => Str) -> Str -> Str -> VPT = \s, i, g ->
      {s = s ; inf = "not" ++ i ; ger = "not" ++ g ; to = "not" ++ "to" ++ i} ;
    cop : Str -> VPT = \x -> vp (\\a => be ! a ++ x) ("be" ++ x) ("being" ++ x) ;
    copNot : Str -> VPT = \x -> vpNeg (\\a => be ! a ++ "not" ++ x) ("be" ++ x) ("being" ++ x) ;
}
