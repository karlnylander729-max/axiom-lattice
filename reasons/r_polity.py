"""Reasons for and against the claims of the batch 2B debates: price gouging, experts or voters,
compulsory voting, nationalism and globalism. For an empirical claim, the reasons give the evidence
each side cites; they do not decide it."""

REASONS = {}

ZWOLINSKI = "Zwolinski 2008, The Ethics of Price Gouging"
SNYDER = "Snyder 2009, What's the Matter with Price Gouging?"
SANDEL = "Sandel 2009, Justice: What's the Right Thing to Do?"
GIBERSON = "Giberson 2011, The Problem with Price Gouging Laws"
NOZICK = "Nozick 1974, Anarchy, State, and Utopia"
WERTHEIMER = "Wertheimer 1996, Exploitation"
BRENNAN = "Brennan 2016, Against Democracy"
COMPETENT = "Brennan 2011, The Right to a Competent Electorate"
ETHICSVOTING = "Brennan 2011, The Ethics of Voting"
CONVERSE = "Converse 1964, The Nature of Belief Systems in Mass Publics"
SOMIN = "Somin 2013, Democracy and Political Ignorance: Why Smaller Government Is Smarter"
LUPIA = ("Lupia 1994, Shortcuts versus Encyclopedias: Information and Voting Behavior in California "
         "Insurance Reform Elections")
CAPLAN = "Caplan 2007, The Myth of the Rational Voter: Why Democracies Choose Bad Policies"
LANDEMORE = "Landemore 2012, Democratic Reason: Politics, Collective Intelligence, and the Rule of the Many"
ARNESON = "Arneson 2003, Defending the Purely Instrumental Account of Democratic Legitimacy"
CHRISTIANO = "Christiano 2008, The Constitution of Equality: Democratic Authority and Its Limits"
WALDRON = "Waldron 1999, Law and Disagreement"
ESTLUND = "Estlund 2008, Democratic Authority: A Philosophical Framework"
ALTHAUS = "Althaus 2003, Collective Preferences in Democratic Politics"
LIJPHART = "Lijphart 1997, Unequal Participation: Democracy's Unresolved Dilemma"
FOWLER = ("Fowler 2013, Electoral and Policy Consequences of Voter Turnout: Evidence from Compulsory "
          "Voting in Australia")
CITRIN = ("Citrin, Schickler & Sides 2003, What if Everyone Voted? Simulating the Impact of Increased "
          "Turnout in Senate Elections")
LEVER = "Lever 2010, Compulsory Voting: A Critical Perspective"
MASKIVKER = "Maskivker 2019, The Duty to Vote"
BRENNANHILL = "Brennan & Hill 2014, Compulsory Voting: For and Against"
HILL = "Hill 2014, Compulsory Voting: For and Against (Hill's part: the case for)"
BIRCH = "Birch 2009, Full Participation: A Comparative Study of Compulsory Voting"
MILLER = "Miller 1995, On Nationality"
TAMIR = "Tamir 1993, Liberal Nationalism"
HAZONY = "Hazony 2018, The Virtue of Nationalism"
KANT = "Kant 1795, Toward Perpetual Peace"
HELD = "Held 1995, Democracy and the Global Order: From the Modern State to Cosmopolitan Governance"
POGGE = "Pogge 1992, Cosmopolitanism and Sovereignty"
NUSSBAUM = "Nussbaum 1994, Patriotism and Cosmopolitanism"
GOODIN = "Goodin 1988, What Is So Special about Our Fellow Countrymen?"
MACINTYRE = "MacIntyre 1984, Is Patriotism a Virtue?"
BANTING = ("Banting & Kymlicka 2006, Multiculturalism and the Welfare State: Recognition and "
           "Redistribution in Contemporary Democracies")

# Price gouging (gouging)
REASONS.update({
    "GOUGINGBAN": {
        "for": "Without a ban, sellers can charge desperate people many times the ordinary price for water, fuel or a generator. A ban keeps necessities within reach of ordinary families when they need them most.",
        "against": "A ban keeps prices low, so people buy more than they need, and sellers from far away have less reason to bring more in. The shelves empty, and those who come later get nothing at any price.",
        "read": f"{SNYDER}; {ZWOLINSKI}; {GIBERSON}",
    },
    "GOUGINGWRONG": {
        "for": "A seller who charges a flood victim ten times the price of water takes unfair advantage of their need. Decent people help their neighbours in a disaster; they do not profit from it.",
        "against": "A high price tells buyers to take only what they most need and tells sellers to bring more. A seller who does this serves the people in need, even if they also earn a profit.",
        "read": f"{SANDEL}; {SNYDER}; {ZWOLINSKI}",
    },
    "WRONGBAN": {
        "for": "The law rightly forbids taking unfair advantage of people who cannot say no, as with loan sharks. A law against gouging also says what a community will not accept in hard times.",
        "against": "Many wrongs, such as unkindness or greed, are not crimes. A law ought to forbid a wrong only if forbidding it does more good than harm.",
        "read": SANDEL,
    },
    "SHORTAGES": {
        "for": "Economists who back this cite basic supply and demand: when prices may not rise, the first buyers take everything, and sellers from outside have less reason to rush supplies in. Fuel shortages after hurricanes in places with gouging laws are cited as cases.",
        "against": "Those who deny it say that in the first days of a disaster, supplies cannot rise much whatever the price, and that rationing, such as a limit per customer, keeps the first buyers from taking everything. Evidence from real emergencies is thin on both sides.",
        "read": f"{ZWOLINSKI}; {GIBERSON}; {SNYDER}",
    },
    "SHORTAGEBAR": {
        "for": "A ban meant to help the people hit by a disaster fails if it leaves them with empty shelves. Help that harms those it aims at is no help.",
        "against": "Shortages under a ban fall on rich and poor alike, while high prices fall on the poor. Fair shares of less may be better than more for those who can pay.",
        "read": ZWOLINSKI,
    },
    "FEWMORE": {
        "for": "Those who hold it say that roads are blocked and stores are empty in a disaster, so high prices cannot bring much more in quickly. All they change is who gets what is there: the richest.",
        "against": "Those who deny it point to people who drive generators, water and chainsaws into disaster areas because they can sell them at a high price. High prices also lead buyers to save what they have and share it.",
        "read": f"{SNYDER}; {ZWOLINSKI}",
    },
    "NEEDFIRST": {
        "for": "A family with a sick child needs clean water more than a family filling a pool. In an emergency, need, not money, ought to choose who gets what is scarce.",
        "against": "No one can know everyone's needs; a price lets each person judge their own. Rationing by need also needs officials, queues and rules, which bring their own unfairness.",
        "read": SNYDER,
    },
    "NEEDBAN": {
        "for": "If necessities ought to go to those in need, and high prices give them to those who can pay, the law ought to stop high prices.",
        "against": "There are better ways to help those in need than a ban: give them money or vouchers, and let prices bring in more supplies.",
        "read": f"{SNYDER}; {ZWOLINSKI}",
    },
    "FREEPRICE": {
        "for": "A seller owns their goods, and a buyer owns their money. If both agree to a price, no one else may forbid the deal.",
        "against": "Agreement under the pressure of a disaster is not truly free. A right to sell is not a right to take unfair advantage of others' need.",
        "read": NOZICK,
    },
    "NONWORSE": {
        "for": "A seller who drives water into a disaster area and sells it at a high price helps the buyers more than one who stays at home. It is odd to blame the one who helps more than the one who does nothing.",
        "against": "Once one deals with someone, one must deal fairly. A rescuer who demands a fortune to pull someone out of the water does a wrong that one who walks past does not.",
        "read": f"{ZWOLINSKI}; {WERTHEIMER}",
    },
    "NONWORSEBAR": {
        "for": "Not selling in a disaster area is not wrong. So if selling at a high price is no worse than not selling, it is not wrong either.",
        "against": "Some hold that a seller who does not come at all may also do wrong, when they could help at little cost. Then being no worse than that is not being in the clear.",
        "read": ZWOLINSKI,
    },
})

# Experts or voters (epistocracy)
REASONS.update({
    "EPISTOCRACY": {
        "for": "We let doctors, judges and central bankers make choices that most people could not make well. On some political questions, those who know most will choose better for everyone.",
        "against": "Political choices are not only about facts; they are also about values, on which no one is an expert. Those who know most are not free of their own interests and biases.",
        "read": f"{BRENNAN}; {ESTLUND}; Mill 1861, Considerations on Representative Government",
    },
    "COMPETENCE": {
        "for": "We would not accept a jury that ignored the evidence or a doctor who did not know medicine. Those who use power over others owe them choices made with knowledge and in good faith.",
        "against": "There is no agreed test of political competence, since what counts as a good political choice is itself in dispute. Voters do not act on others alone: they are themselves among those governed.",
        "read": f"{COMPETENT}; {BRENNAN}",
    },
    "IGNORANCE": {
        "for": "Surveys find that most voters cannot name their representatives, do not know basic facts about the budget, and hold views that do not fit together. Their views on policy change with how a question is asked.",
        "against": "Voters can use shortcuts, such as party, the advice of groups they trust or how things have gone, to vote much as better informed voters would. Errors spread at random may cancel out across millions of votes.",
        "read": f"{CONVERSE}; {SOMIN}; {LUPIA}",
    },
    "COMPETENCERULE": {
        "for": "If people have a right to competent government, and most voters cannot judge policies well, the electorate as it is does not give them that right. Giving more say to those who know more would.",
        "against": "Rule by those who know most has its own risks: they may misuse power and serve their own interests. A right to competent government can be met by other means, such as courts, experts who advise and limits on what governments may do.",
        "read": BRENNAN,
    },
    "BETTERPOLICY": {
        "for": "Studies that estimate what voters would choose if they knew more find that they would choose different policies, for example on trade and the budget. Economists and voters differ in ways that suggest voters err.",
        "against": "Large groups with many different views can solve problems better than small groups of experts, and experts share blind spots. Those who know most about politics may also be more partisan, not wiser.",
        "read": f"{CAPLAN}; {ALTHAUS}; {LANDEMORE}; Hong & Page 2004, Groups of Diverse Problem Solvers Can Outperform Groups of High-Ability Problem Solvers",
    },
    "RESULTSONLY": {
        "for": "We judge a hammer by how well it drives nails. Likewise, a way of sharing power is good if it leads to good government and bad if it does not.",
        "against": "An equal say expresses the equal standing of citizens: no one is placed above others. That has value even when it leads to worse policies.",
        "read": f"{ARNESON}; {CHRISTIANO}",
    },
    "RESULTSRULE": {
        "for": "If only the results matter, and some way of sharing power gives better results, it is the way to choose.",
        "against": "Knowing better does not give a right to rule over others (the expert is not thereby the boss). Even if only results matter, the costs of choosing who counts as knowing most may outweigh the gains.",
        "read": f"{BRENNAN}; {ESTLUND}",
    },
    "EQUALSAY": {
        "for": "Each citizen's life is shaped by the laws, and each has an equal stake in them. To give some more say than others treats them as less than equals.",
        "against": "We treat people as equals in rights without giving them equal power in every choice. Equal respect does not need equal power over others' lives.",
        "read": f"{WALDRON}; {CHRISTIANO}",
    },
    "EQUALSAYBAR": {
        "for": "If each citizen ought to have an equal say, giving some the final choice on any political question denies the others their equal say.",
        "against": "Equal citizens may choose, by an equal vote, to leave some questions to experts, as many countries do with central banks. Then the equal say comes first, and expert rule follows from it.",
        "read": CHRISTIANO,
    },
    "DEMOGRAPHIC": {
        "for": "Studies find that knowledge of politics is greater among the richer, the more educated, men and the old. A test of knowledge would give these groups more power, and people tend to vote their own interests.",
        "against": "Those who know more do not vote only for their own group; studies find better informed voters of every group choose more alike. A test could be made fairer, or knowledge could be taught to all.",
        "read": f"{ESTLUND}; {BRENNAN}",
    },
    "DEMOGRAPHICBAR": {
        "for": "If rule by those who know most would in fact be rule by the richer and more educated for their own ends, it would be unjust, whatever its aims.",
        "against": "If the better informed would still choose better for everyone, the bias of the test matters less. Unequal knowledge is a reason to fix the test, not to give up on knowledge.",
        "read": ESTLUND,
    },
})

# Compulsory voting (compulsory_voting)
REASONS.update({
    "COMPULSORYVOTING": {
        "for": "Where voting is compulsory, as in Australia, nearly everyone votes, and the result reflects the whole people. The duty is small: turn up once every few years, and one may still vote for no one.",
        "against": "Fining people for not voting forces them to take part in something they may have good reasons to stay out of. A free society does not make its citizens speak or vote.",
        "read": f"{LIJPHART}; {LEVER}; {BRENNANHILL}",
    },
    "DUTYTOVOTE": {
        "for": "A democracy depends on its citizens taking part. Each citizen benefits from good government and owes a small share of the effort it takes.",
        "against": "One can serve the common good in many ways other than voting. A citizen who knows little about politics may do more good by not voting at all.",
        "read": f"{MASKIVKER}; {ETHICSVOTING}",
    },
    "ENFORCEDUTY": {
        "for": "The law enforces other civic duties, such as jury service and paying taxes. A duty to vote is no different.",
        "against": "Not every moral duty ought to be enforced by law, as with the duty to keep a promise to a friend. Voting is valued because it is freely given.",
        "read": BRENNANHILL,
    },
    "TURNOUTPOLICY": {
        "for": "Those who hold it cite studies of Australia, where compulsory voting raised the vote for the party of workers and led to more spending on pensions. Where voting is voluntary, the poor and the young vote much less than the rich and the old.",
        "against": "Those who deny it cite studies that find most elections would have had the same winner if everyone had voted, since those who do not vote often have views like those who do.",
        "read": f"{FOWLER}; {LIJPHART}; {CITRIN}; {BIRCH}",
    },
    "EQUALTURNOUT": {
        "for": "An equal vote means little if poor citizens use it far less than rich ones. Compulsory voting makes the equal say real for everyone.",
        "against": "An equal say means an equal chance to vote, which every citizen already has. Not using a chance is not being denied it.",
        "read": LIJPHART,
    },
    "NOHARMVOTE": {
        "for": "A person who stays home on election day takes nothing from anyone. If the government may limit liberty only to prevent harm, it may not punish this.",
        "against": "Not voting lets others carry the work of choosing a government that serves all, and tilts policy away from those who stay home. That is a harm to others, or at least unfair to them.",
        "read": f"{LEVER}; {HILL}; Mill 1859, On Liberty",
    },
    "KNOWLESS": {
        "for": "Those who do not vote unless made to tend to know less about candidates and issues than those who vote freely. Adding them to the electorate lowers how much it knows on average.",
        "against": "Being made to vote may lead people to learn more about politics. Studies find only small differences in what voters and those who do not vote know.",
        "read": f"{BRENNANHILL}; {BIRCH}",
    },
    "COMPETENCEBAR": {
        "for": "If people have a right to competent government, it is wrong to fill the electorate with voters who know less. Compulsory voting does just that.",
        "against": "A small loss in how much voters know on average may be outweighed by a fairer electorate. And the competence of the whole electorate is not lowered much if the new voters choose much like the old.",
        "read": f"{COMPETENT}; {BRENNANHILL}",
    },
})

# Nationalism and globalism (nationalism)
REASONS.update({
    "SOVEREIGNTY": {
        "for": "Laws made far away, by bodies that voters cannot remove, are hard to change and easy to resent. A country whose people make their own laws can be held to account by them.",
        "against": "Many problems cross borders, and a country that keeps every choice to itself cannot solve them alone. Countries already accept binding treaties and courts and gain from them.",
        "read": f"{HAZONY}; {HELD}",
    },
    "SELFGOVERNMENT": {
        "for": "A people that shares a history and a public life can rightly make its own laws, instead of being ruled by others. Peoples under foreign or colonial rule have long claimed this right.",
        "against": "Rights belong to persons, not to groups: what matters is that each person has a fair say in the laws they live under, at whatever level the laws are made. Who counts as «a people» is itself often in dispute.",
        "read": f"{MILLER}; {HELD}",
    },
    "SELFRULE": {
        "for": "A people that must obey laws it did not make and cannot change does not govern itself. Self-government means the final say stays at home.",
        "against": "A people that governs itself may choose to share some of its power with others, as a person may sign a contract. Sharing power by choice is a use of self-rule, not a loss of it.",
        "read": f"{MILLER}; {HELD}",
    },
    "SOLIDARITY": {
        "for": "Those who hold it say that people pay for a welfare state and trust one another more when they feel part of one nation, and cite studies that find less trust in more diverse places.",
        "against": "Those who deny it cite studies of rich countries that find no fall in support for the welfare state where many cultures live together, and note that a shared civic life can bind people without a shared nation.",
        "read": f"{MILLER}; {TAMIR}; {BANTING}; Putnam 2007, E Pluribus Unum: Diversity and Community in the Twenty-first Century",
    },
    "SOLIDARITYRULE": {
        "for": "If people help one another mainly as members of a nation, the nation is the place where help for those in need can be built. Laws made above the nation weaken that bond.",
        "against": "Help for those in need can be kept at home while other laws, such as those on trade or on the climate, are made together with other countries.",
        "read": MILLER,
    },
    "GLOBALDANGERS": {
        "for": "Those who hold it say that a country that cuts its emissions or controls a disease alone gains little if others do not, and that only rules that bind all can stop each from leaving the cost to the rest.",
        "against": "Those who deny it point to treaties among free countries that have met dangers, such as the treaty that saved the ozone layer, without a body that can bind countries against their will.",
        "read": f"{HELD}; {KANT}",
    },
    "GLOBALRULE": {
        "for": "If a great danger can be met only by binding laws above countries, the right of each country to the final say must give way to the survival of all.",
        "against": "A body with power over all countries could become a tyranny that no one could escape. Self-rule is worth some risk.",
        "read": f"{HELD}; {KANT}",
    },
    "ATTACHMENTDUTY": {
        "for": "If our ties to our nation help make us who we are, we owe our fellow members more, as we owe our families more. A country that serves its own people first honours those ties.",
        "against": "Ties that make up who we are may explain why we care more for our own; they do not show that a country may count foreigners for less in its laws.",
        "read": f"{MACINTYRE}; {MILLER}",
    },
    "EQUALWORTH": {
        "for": "Where a person happens to be born is an accident. A child abroad matters as much as a child at home.",
        "against": "Morality is not seen from nowhere: we learn it as members of families and nations, and the worth we see in others rests on those bonds. On this view, there is no standpoint from which every person counts the same.",
        "read": f"Beitz 1979, Political Theory and International Relations; {POGGE}; {NUSSBAUM}",
    },
    "EQUALWORTHBAR": {
        "for": "If everyone has the same moral worth, a country may not count its own citizens for more. Putting citizens first is a kind of favouritism.",
        "against": "Even if everyone has the same moral worth, the world may be best served if each country looks after its own citizens first, as parents look after their own children.",
        "read": f"{NUSSBAUM}; {GOODIN}",
    },
})
