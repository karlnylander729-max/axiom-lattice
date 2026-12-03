"""Reasons for and against the claims of the batch 3B debates: school choice and elite schools,
theology in public life, social media and children, marriage and family policy, cancel culture and
accountability. For an empirical claim, the reasons give the evidence each side cites; they do not
decide it."""

REASONS = {}

FRIEDMAN = "Friedman 1955, The Role of Government in Education"
LADD = "Ladd 2002, School Vouchers: A Critical View"
GUTMANN = "Gutmann 1987, Democratic Education"
UDHR = "UN 1948, Universal Declaration of Human Rights"
COONS = "Coons & Sugarman 1978, Education by Choice: The Case for Family Control"
HOWELL = "Howell & Peterson 2002, The Education Gap: Vouchers and Urban Schools"
APW = "Abdulkadiroğlu, Pathak & Walters 2018, Free to Choose: Can School Choice Reduce Student Achievement?"
EPPLE = ("Epple & Romano 1998, Competition between Private and Public Schools, Vouchers, and "
         "Peer-Group Effects")
HSIEH = ("Hsieh & Urquiola 2006, The Effects of Generalized School Choice on Achievement and "
         "Stratification: Evidence from Chile's Voucher Program")
HOXBY = ("Hoxby 2003, School Choice and School Productivity: Could School Choice Be a Tide That "
         "Lifts All Boats?")
GREEN = "Green, Machin, Murphy & Zhu 2012, The Changing Economic Advantage from Private Schools"
AAP = ("Abdulkadiroğlu, Angrist & Pathak 2014, The Elite Illusion: Achievement Effects at Boston and "
       "New York Exam Schools")
CLARK = "Clark 2010, Selective Schools and Academic Achievement"
SWIFT = "Swift 2003, How Not to Be a Hypocrite: School Choice for the Morally Perplexed Parent"
BRIGHOUSE = "Brighouse & Swift 2014, Family Values: The Ethics of Parent-Child Relationships"
FEINBERG = "Feinberg 1980, The Child's Right to an Open Future"
RAWLS = "Rawls 1993, Political Liberalism"
RAWLS97 = "Rawls 1997, The Idea of Public Reason Revisited"
AUDI = "Audi 2000, Religious Commitment and Secular Reason"
WOLTERSTORFF = "Wolterstorff 1997, The Role of Religion in Decision and Discussion of Political Issues"
EBERLE = "Eberle 2002, Religious Conviction in Liberal Politics"
HABERMAS = "Habermas 2006, Religion in the Public Sphere"
RAZ = "Raz 1986, The Morality of Freedom"
MODOOD = "Modood 1994, Establishment, Multiculturalism and British Citizenship"
LABORDE = "Laborde 2017, Liberalism's Religion"
MACEDO = "Macedo 2000, Diversity and Distrust: Civic Education in a Multicultural Democracy"
GALSTON = "Galston 1991, Liberal Purposes: Goods, Virtues, and Diversity in the Liberal State"
HAIDT = "Haidt 2024, The Anxious Generation"
TWENGE = "Twenge 2017, iGen"
ORBEN = "Orben & Przybylski 2019, The Association between Adolescent Well-Being and Digital Technology Use"
ODGERS = ("Odgers 2024, The Great Rewiring: Is Social Media Really behind an Epidemic of Teenage "
          "Mental Illness?")
CRC = "UN 1989, Convention on the Rights of the Child"
WAITE = "Waite & Gallagher 2000, The Case for Marriage"
CRAWFORD = ("Crawford, Goodman & Greaves 2013, Cohabitation, Marriage, Relationship Stability and Child "
            "Outcomes: Final Report")
MCLANAHAN = "McLanahan & Sandefur 1994, Growing Up with a Single Parent"
METZ = "Metz 2010, Untying the Knot: Marriage, the State, and the Case for Their Divorce"
BRAKE = "Brake 2012, Minimizing Marriage: Marriage, Morality, and the Law"
FOLBRE = "Folbre 1994, Children as Public Goods"
RAKOWSKI = "Rakowski 1991, Equal Justice"
CASAL = "Casal & Williams 1995, Rights, Equality and Procreation"
WHITE = "White 2003, The Civic Minimum: On the Rights and Obligations of Economic Citizenship"
MILL = "Mill 1859, On Liberty"
NORRIS = "Norris 2023, Cancel Culture: Myth or Reality?"
GIBSON = "Gibson & Sutherland 2023, Keeping Your Mouth Shut: Spiraling Self-Censorship in the United States"
ANDERSON = "Anderson 2017, Private Government"
RONSON = "Ronson 2015, So You've Been Publicly Shamed"
WALDRON = "Waldron 2012, The Harm in Hate Speech"
STROSSEN = "Strossen 2018, HATE: Why We Should Resist It with Free Speech, Not Censorship"

# School choice and elite schools (school_choice)
REASONS.update({
    "VOUCHERS": {
        "for": "Today a family's school is often fixed by where it can afford to live. Vouchers let poorer parents choose too, and schools that must win pupils have reason to improve.",
        "against": "Vouchers move public money to private schools that need not take every child. Public schools, which must, lose money and the pupils easiest to teach.",
        "read": f"{FRIEDMAN}; {LADD}; {HOXBY}",
    },
    "PARENTSRIGHT": {
        "for": "Parents know and love their children, answer for them, and live with the consequences. A state that chose how every child is raised and taught would hold a power no state should have.",
        "against": "Children are not their parents' property. They have interests of their own, such as an education that lets them judge for themselves, and a society has a stake in how its future citizens are taught.",
        "read": f"{UDHR}; {GUTMANN}; {FEINBERG}; {BRIGHOUSE}",
    },
    "CHOICEVOUCHER": {
        "for": "A right to choose a school that only the rich can use is a right in name only. Public money that follows the child makes the right real for every family.",
        "against": "A right to choose does not oblige others to pay for the choice. Parents may choose a private school, just as they may choose a private doctor, without the public paying for it.",
        "read": f"{COONS}; {GUTMANN}",
    },
    "VOUCHERGAINS": {
        "for": "Those who hold it cite random lotteries for vouchers in some American cities in the 1990s: some groups of pupils who won places at private schools did better on tests, and later studies found more of them finished school.",
        "against": "Those who deny it cite larger, later programmes, as in Louisiana and Indiana, where pupils who used vouchers did worse in mathematics, at least in the first years. The evidence differs from place to place and does not answer the question either way.",
        "read": f"{HOWELL}; {APW}",
    },
    "GAINSVOUCHER": {
        "for": "Schools exist for pupils' learning. A policy that helps children learn more, at no greater cost, ought to be adopted.",
        "against": "Gains for the pupils who leave may come at a cost to those who stay, and test scores are not all that a school system is for: it also brings children of every background together.",
        "read": f"{HOXBY}; {LADD}",
    },
    "SORTING": {
        "for": "Those who hold it point to Chile, where a national voucher system for decades led the middle classes into private schools and left the poorest in public ones, with little gain in learning; models of school choice predict this when schools may choose their pupils.",
        "against": "Those who deny it point to voucher programmes open only to poor families, with places given by lottery: these move some of the pupils who need most help into private schools, not out of public ones.",
        "read": f"{HSIEH}; {EPPLE}; {HOWELL}",
    },
    "SORTINGBAR": {
        "for": "If the pupils who need most help are left together in schools with less money, their chances shrink. Fair equality of opportunity rules out a policy that does that.",
        "against": "Many poor children are already stuck in failing public schools. A policy that lets some of them out widens their chances, even if it does not help everyone at once.",
        "read": f"{LADD}; {COONS}",
    },
    "PRIVATESCHOOLS": {
        "for": "Parents may spend their money on music lessons, books and tutors for their children; a school is not different in kind. Selective schools let able children from any background learn at the pace that suits them.",
        "against": "Private and selective schools let some children buy or win a head start that others cannot get, and they draw the most able pupils and the most engaged parents away from the schools for all.",
        "read": f"{SWIFT}; {BRIGHOUSE}; {CLARK}",
    },
    "ELITEEDGE": {
        "for": "Those who hold it cite studies of England, where pupils from private schools earn more later than pupils of similar ability from other schools, and many more reach the most selective universities.",
        "against": "Those who deny it cite studies of exam schools in Boston and New York, where pupils just above the cut-off score did no better on later tests than pupils just below it; much of the edge may come from the pupils' families, not the schools.",
        "read": f"{GREEN}; {AAP}; {CLARK}",
    },
    "EDGEBAR": {
        "for": "If some children get better chances because of their parents' money or the coaching they could buy, the race is not fair. A just society would close the schools that make it so.",
        "against": "Closing these schools would make no child better off and some worse off. Fair chances call for better schools for all, not for taking good schools from some.",
        "read": f"{SWIFT}; {BRIGHOUSE}",
    },
    "PARENTSELITE": {
        "for": "If parents may choose how their children are taught, they may choose a school that teaches them well, and the law that allows such schools only respects that right.",
        "against": "The right to raise one's children is about a loving family life, not about buying an advantage over other children. A private school is not part of what the right protects.",
        "read": f"{BRIGHOUSE}; {UDHR}",
    },
})

# Theology in public life (public_theology)
REASONS.update({
    "THEOLOGYLAWS": {
        "for": "A citizen who opposes a war or the death penalty because of a teaching of their faith does nothing wrong in voting by it. Many great reforms, such as the end of slavery, were argued from theology.",
        "against": "A law forces everyone, including those who do not share a faith. Forcing people for reasons they cannot accept, as reasonable people, treats them as less than equal citizens.",
        "read": f"{WOLTERSTORFF}; {EBERLE}; {AUDI}",
    },
    "PUBLICREASON": {
        "for": "Citizens who disagree deeply about God and the good life must still live under the same laws. They respect one another as free and equal only if they justify those laws by reasons all can share.",
        "against": "No reasons are free of contested beliefs; secular views are contested too. The demand singles out believers and excludes from politics the reasons many people find most compelling.",
        "read": f"{RAWLS97}; {RAWLS}; {AUDI}; {WOLTERSTORFF}",
    },
    "PUBLICBAR": {
        "for": "A theological reason rests on beliefs about God that many reasonable citizens reject. So a law supported by such a reason alone rests on reasons they cannot accept.",
        "against": "Some argue that some reasons from faith, such as the dignity of every person, can be stated in terms every reasonable citizen can accept, so they are public as well as theological.",
        "read": f"{RAWLS97}; {HABERMAS}",
    },
    "INTEGRITY": {
        "for": "For many believers, faith is not a private hobby but what shapes their whole life. Asking them to argue as though it did not matter asks them to split themselves in two.",
        "against": "Believers may hold their faith completely and still give reasons others can share when they ask the law to bind everyone. That is a courtesy owed to fellow citizens, not a loss of self.",
        "read": f"{WOLTERSTORFF}; {AUDI}; {HABERMAS}",
    },
    "INTEGRITYLAW": {
        "for": "If the demand for shared reasons wrongs believers, it cannot be a duty of citizens, and they may support laws for the reasons they hold.",
        "against": "A burden on some can be justified when it protects all from being forced by reasons they reject. Some propose that believers may speak from their faith while laws must still rest on reasons all can share.",
        "read": f"{EBERLE}; {HABERMAS}",
    },
    "NEUTRALITY": {
        "for": "Citizens differ deeply about God and how to live. A government that takes sides makes some citizens outsiders in their own country.",
        "against": "No government can be neutral: every law, from marriage to schooling, rests on some view of what is good. A government may promote what is valuable, as long as it respects freedom.",
        "read": f"{RAWLS}; {RAZ}; {GALSTON}",
    },
    "ESTABLISHMENT": {
        "for": "An established church can be part of a nation's history and ceremonies without giving its members more rights. Some argue that such a church can even shelter other faiths' place in public life.",
        "against": "An established church tells citizens of other faiths, and of none, that the nation is not wholly theirs. It also lets the government shape a church's life.",
        "read": f"{MODOOD}; {LABORDE}",
    },
    "NEUTRALBAR": {
        "for": "A church that the law recognizes as the nation's own is a clear case of the government favouring one faith over others.",
        "against": "Where the role is symbolic and every citizen has the same rights, an established church favours one faith only in name, much as a flag with a cross does.",
        "read": f"{LABORDE}; {MODOOD}",
    },
    "FAITHSCHOOLS": {
        "for": "Many parents wish their children to be taught in their faith, and many faith schools serve poor areas well. Funding them treats these families as equals of those who choose other schools.",
        "against": "Public money ought to pay for schools that bring children of every background together. Faith schools can divide children by their parents' faith, and some of their good exam marks come from whom they admit.",
        "read": f"{MACEDO}; {GUTMANN}; {FEINBERG}",
    },
    "PARENTSFAITH": {
        "for": "If only families who can pay fees can have their children taught in their faith, the parents' right holds only for the rich.",
        "against": "The right to raise one's children in a faith is met at home and in a place of worship. It does not oblige other taxpayers to fund teaching a faith as true.",
        "read": f"{UDHR}; {MACEDO}",
    },
    "NEUTRALSCHOOLS": {
        "for": "Teaching that a faith's beliefs are true is not neutral. Public money should not pay for it.",
        "against": "Funding only secular schools favours secular families. A government that funds the schools of every faith and of none on the same terms favours no one.",
        "read": f"{MACEDO}; {LABORDE}",
    },
})

# Social media and children (social_media)
REASONS.update({
    "ACCOUNTAGE": {
        "for": "We do not let children drive, drink or gamble. Platforms built to hold attention, with strangers and endless comparison, are no place for a child under sixteen.",
        "against": "A ban would cut teenagers off from friends, news and help, push them to worse corners of the internet, and make every user prove their age. Better design and teaching would help more.",
        "read": f"{HAIDT}; {ORBEN}; {ODGERS}",
    },
    "MEDIAHARM": {
        "for": "Those who hold it point out that teenage anxiety, depression and self-harm rose sharply in many countries from about 2012, just as smartphones and social media spread, most of all among girls; some experiments, mostly with adults and students, in which people stop using social media find they feel better.",
        "against": "Those who deny it say that studies of large samples find only a small connection between screen time and well-being, too small to explain the rise, and that other causes, such as school pressure and economic fears, fit the timing too. The evidence is disputed.",
        "read": f"{TWENGE}; {HAIDT}; {ORBEN}; {ODGERS}",
    },
    "CHILDPROTECT": {
        "for": "Children cannot protect themselves, and some parents cannot or do not. The law already protects children's health against their parents' wishes in many ways, for example by banning child labour.",
        "against": "Parents, not officials, know their own children best. A government that overrides parents whenever it judges a harm serious will reach far into family life.",
        "read": CRC,
    },
    "PROTECTLIMIT": {
        "for": "If social media is a main cause of a mental health crisis among teenagers, a duty to protect them calls for the same kind of age limit we set for alcohol and driving.",
        "against": "Even a real harm can be met in other ways: safer design, limits on features such as endless feeds, phone-free schools and teaching children to use social media well.",
        "read": HAIDT,
    },
    "PARENTSCAN": {
        "for": "Phones come with settings that limit apps and time, and many families set rules that work. Parents who care can manage this without the government.",
        "against": "Those who deny it say this is a trap: when all a child's friends are on social media, the one child kept off is left out. Only a rule for everyone frees parents to say no.",
        "read": HAIDT,
    },
    "PARENTSBAR": {
        "for": "If parents can manage their own children's use of social media, a ban takes from all parents a choice that is theirs.",
        "against": "The parents' right has limits, and the law sets ages for many things, such as alcohol, whatever parents think. An age limit is one such rule.",
        "read": f"{UDHR}; {HAIDT}",
    },
    "AGECHECKS": {
        "for": "A platform cannot tell a fifteen-year-old from an adult without checking everyone. Any check that works needs an identity document or a scan of the face.",
        "against": "Some propose that phones or app stores could check a child's age once, or that estimates from how people use a platform could find most children, without checking every adult.",
        "read": HAIDT,
    },
    "AGECHECKBAR": {
        "for": "Making every adult show an identity document or a face to use social media would end anonymous speech online and put much private data at risk.",
        "against": "Adults already prove their age to buy alcohol or to gamble online. A small cost to adults is worth the protection of children.",
        "read": HAIDT,
    },
    "CHILDVOICE": {
        "for": "Teenagers learn, make friends, find help and take part in public life online. Children have rights to speak, to learn and to meet others, and these now include life online.",
        "against": "Children's rights include rights to be protected. A right to take part in public life does not mean a right to an account on any platform at any age.",
        "read": CRC,
    },
    "VOICEBAR": {
        "for": "A ban on accounts would take from every teenager the place where much of their social life now happens. Isolated young people, who find support online, would lose most.",
        "against": "Teenagers can still use the internet, read, learn and talk to friends by message; an age limit only closes certain platforms until sixteen.",
        "read": f"{CRC}; {ODGERS}",
    },
})

# Marriage and family policy (family_policy)
REASONS.update({
    "MARRIAGEPREMIUM": {
        "for": "Marriage is a public promise that helps parents stay together, which is good for their children. Many tax systems already favour things that help others, such as saving or giving.",
        "against": "The tax system should not reward people for the form of their relationships. A premium for marriage takes money from unmarried parents and their children.",
        "read": f"{GALSTON}; {METZ}; {BRAKE}",
    },
    "MARRIAGECAUSE": {
        "for": "Those who hold it point out that married parents separate much less often than parents who live together without marrying, and that the public promise and the legal ties of marriage make leaving harder.",
        "against": "Those who deny it say that couples who marry already differ, for example in income, education and how committed they are; when studies take these differences into account, much of the gap disappears.",
        "read": f"{WAITE}; {MCLANAHAN}; {CRAWFORD}",
    },
    "MARRIAGEBRIDGE": {
        "for": "If marriage itself helps children, the government has good reason to make marriage easier and more attractive.",
        "against": "A good effect does not show that money is the right means, or that it would change anyone's choice. Help could go to all children whatever their parents' choices.",
        "read": f"{GALSTON}; {CRAWFORD}",
    },
    "NEUTRALMARRIAGE": {
        "for": "Marriage is one way among others for adults to live and love. A government that favours it takes a side on how people ought to live.",
        "against": "The reason for supporting marriage can be the good of children, a reason every citizen can accept, not a view of the good life.",
        "read": f"{METZ}; {BRAKE}; {GALSTON}",
    },
    "SMALLEFFECT": {
        "for": "Those who hold it point to studies of how taxes change marriage: the effects found are small, and few people choose whether to marry for a tax break.",
        "against": "Those who deny it say that some benefit systems pay couples more to live apart, and that such rules do change some choices at the margin, most of all among the poorest.",
        "read": "Alm & Whittington 1999, For Love or Money? The Impact of Income Taxes on Marriage",
    },
    "SMALLBAR": {
        "for": "A tax break that changes almost no one's choices only moves money to couples who would have married anyway, many of them better off.",
        "against": "Even a small effect on whether parents stay together can matter a great deal to the children concerned, and the advantage also says what a society values.",
        "read": f"{GALSTON}; {METZ}",
    },
    "CHILDBENEFIT": {
        "for": "A payment for every child is simple, reaches every family that needs it without forms or shame, and does not punish parents for earning more.",
        "against": "Paying the same to rich and poor families spends money on those who do not need it. The same money aimed at poorer families would do more.",
        "read": FOLBRE,
    },
    "SHAREDCOST": {
        "for": "Children grow up to be the workers, carers and taxpayers on whom everyone depends, including those who have no children. So the cost of raising them is fairly shared.",
        "against": "Having a child is a choice, and those who make it ought to carry its costs, just as they enjoy its joys; others should not pay for choices they did not make.",
        "read": f"{FOLBRE}; {RAKOWSKI}; {CASAL}",
    },
    "SHAREDBRIDGE": {
        "for": "If all citizens ought to share the cost of children, the simplest fair way is a payment for each child, paid to parents whatever their income or work.",
        "against": "A shared cost can be met in other ways: free schools and healthcare, or help aimed at poorer families. A payment to every family is one option, not the only one.",
        "read": FOLBRE,
    },
    "RECIPROCITYCHILD": {
        "for": "Benefits paid to parents who are able to work but do not ask nothing of them in return, which is unfair to the families who work and pay for it.",
        "against": "The payment is for the child, who owes nothing and cannot work. Making it depend on the parents' work punishes children for their parents' choices. Raising a child is itself a contribution. Some who hold the reciprocity principle, such as White 2003, count care work as one.",
        "read": f"{WHITE}; {FOLBRE}",
    },
})

# Cancel culture and accountability (cancel_culture)
REASONS.update({
    "PRESSFIRING": {
        "for": "Some lawful views, such as open contempt for a group of people, show that a person should not hold a job that serves the public or a platform that reaches millions. Asking an employer to act is how a public holds the powerful to account.",
        "against": "Losing one's living is a heavy punishment, often given in a day by an online crowd, for words taken out of context or said years ago. Lawful views should be answered by argument, not by firing.",
        "read": f"{RONSON}; {NORRIS}; {MILL}",
    },
    "HARMPRESS": {
        "for": "If hateful speech harms the people it targets, those who spread it from a public position harm many, and pressing their employer is a fair way to stop it.",
        "against": "Even harmful speech that the law allows should be answered by more speech. Once firing is used against views some judge harmful, it will be used against views that are only unpopular.",
        "read": f"{WALDRON}; {STROSSEN}",
    },
    "ASSOCIATION": {
        "for": "No one should be forced to work with, buy from or listen to people whose views they find hateful. Refusing to is itself a use of free speech.",
        "against": "Refusing to deal with people for their politics divides a society into camps. Anti-discrimination laws already forbid refusing people for their faith; political views may deserve the same respect.",
        "read": ANDERSON,
    },
    "ASSOCIATIONPRESS": {
        "for": "If each person may refuse to deal with someone for their views, asking others to do the same, in public, is only free speech about free association.",
        "against": "A campaign to get someone fired is not one person's choice; it uses public pressure, often from many strangers, against an employer who had no complaint.",
        "read": f"{RONSON}; {ANDERSON}",
    },
    "SELFCENSOR": {
        "for": "Those who hold it cite surveys in which a large and growing share of people say they are afraid to say what they think about politics, for fear of losing their job or friends.",
        "against": "Those who deny it say that such surveys measure feelings, not losses; that few people are ever fired for views; and that people have always kept quiet about some views in some company.",
        "read": f"{GIBSON}; {NORRIS}",
    },
    "CHILLBAR": {
        "for": "Debate finds the truth only if people can say what they think. Social punishment for views silences them as surely as the law, as Mill warned of the tyranny of opinion.",
        "against": "Some views deserve no hearing, and their speakers deserve to pay a cost. Silencing them does not harm the search for truth.",
        "read": MILL,
    },
    "JOBPROTECT": {
        "for": "Without such a law, a person's living depends on holding the views their employer, or an online crowd, approves. Some places already protect workers' political views.",
        "against": "Employers must be free to part with workers whose public words harm their business, their customers or their colleagues.",
        "read": ANDERSON,
    },
    "ASSOCIATIONBAR": {
        "for": "If people may refuse to work with someone for their views, the law may not force employers to keep workers whose views they reject.",
        "against": "An employer's power over a worker's living is not like a customer's choice of shop. The law already limits that power in many ways, such as bans on firing for one's faith.",
        "read": ANDERSON,
    },
    "LIVELIHOOD": {
        "for": "Work is how most people live. If jobs depend on holding the right views, only the rich and the self-employed are free to speak. To press for someone to be fired for their views is to press for the very thing that ought not happen.",
        "against": "Some views, held in public by people in some jobs, such as teachers or judges, make them unfit for the job. And that a rule ought to hold in general does not make every call for an exception wrong.",
        "read": f"{ANDERSON}; {MILL}",
    },
    "LIVELIHOODLAW": {
        "for": "If no job ought to depend on lawful political views, a law is the only way to make sure it does not.",
        "against": "Not every wrong should be against the law. Social norms of tolerance, not lawsuits, can protect workers' views best.",
        "read": ANDERSON,
    },
})
