"""Reasons for and against the claims of the economics debates of batch 2A: inheritance tax,
billionaires and desert, rent control and housing, automation and jobs. For an empirical claim,
the reasons give the evidence each side cites; they do not decide it."""

REASONS = {}

MILL = "Mill 1848, Principles of Political Economy"
RAWLS = "Rawls 1971, A Theory of Justice"
NOZICK = "Nozick 1974, Anarchy, State, and Utopia"
PIKETTY = "Piketty 2014, Capital in the Twenty-First Century"
EEW = ("Elinder, Erixson & Waldenström 2018, Inheritance and Wealth Inequality: Evidence from "
       "Population Registers")
MCCAFFERY = "McCaffery 1994, The Uneasy Case for Wealth Transfer Taxation"
KS = ("Kopczuk & Slemrod 2001, The Impact of the Estate Tax on Wealth Accumulation and Avoidance "
      "Behavior of Donors")
PS = "Piketty & Saez 2013, A Theory of Optimal Inheritance Taxation"
HJR = "Holtz-Eakin, Joulfaian & Rosen 1993, The Carnegie Conjecture: Some Empirical Evidence"
KR = "Kaplan & Rauh 2013, It's the Market: The Broad-Based Rise in the Return to Top Talent"
STIGLITZ = "Stiglitz 2012, The Price of Inequality"
FRANK = "Frank 2016, Success and Luck: Good Fortune and the Myth of Meritocracy"
SADURSKI = "Sadurski 1985, Giving Desert Its Due: Social Justice and Legal Theory"
MILLER = "Miller 1999, Principles of Social Justice"
NORDHAUS = "Nordhaus 2004, Schumpeterian Profits in the American Economy: Theory and Measurement"
DWORKIN = "Dworkin 2000, Sovereign Virtue"
DMQ = ("Diamond, McQuade & Qian 2019, The Effects of Rent Control Expansion on Tenants, Landlords, and "
       "Inequality: Evidence from San Francisco")
GL = "Glaeser & Luttmer 2003, The Misallocation of Housing Under Rent Control"
ARNOTT = "Arnott 1995, Time for Revisionism on Rent Control?"
GG = "Glaeser & Gyourko 2018, The Economic Implications of Housing Supply"
FS = "Friedman & Stigler 1946, Roofs or Ceilings? The Current Housing Problem"
RPS = ("Rodríguez-Pose & Storper 2020, Housing, Urban Growth and Inequalities: The Limits to "
       "Deregulation and Upzoning in Reducing Economic and Spatial Inequality")
CESCR = "CESCR 1991, General Comment No. 4: The Right to Adequate Housing"
UN = "UN 1948, Universal Declaration of Human Rights"
AUTOR = "Autor 2015, Why Are There Still So Many Jobs? The History and Future of Workplace Automation"
AR19 = "Acemoglu & Restrepo 2019, Automation and New Tasks: How Technology Displaces and Reinstates Labor"
AR20 = "Acemoglu & Restrepo 2020, Robots and Jobs: Evidence from US Labor Markets"
AMR20 = "Acemoglu, Manera & Restrepo 2020, Does the US Tax Code Favor Automation?"
JLS = "Jacobson, LaLonde & Sullivan 1993, Earnings Losses of Displaced Workers"
AB = "Abbott & Bogenschneider 2018, Should Robots Pay Taxes? Tax Policy in the Age of Automation"
FORD = "Ford 2015, Rise of the Robots: Technology and the Threat of a Jobless Future"
BM = ("Brynjolfsson & McAfee 2014, The Second Machine Age: Work, Progress, and Prosperity in a Time of "
      "Brilliant Technologies")

# Inheritance tax (inheritance)
REASONS.update({
    "INHERITANCETAX": {
        "for": "An heir did nothing to earn an inheritance, so taxing it takes nothing anyone worked for. Supporters say that of all taxes it does least harm to the will to work, and it slows the build-up of great family fortunes.",
        "against": "People work and save to provide for their children. A high tax at death punishes that, falls on family firms and farms, and leads the rich to spend or hide their wealth before they die.",
        "read": f"{MILL}; {RAWLS}; {MCCAFFERY}",
    },
    "DYNASTICWEALTH": {
        "for": "Where the return on wealth is higher than the growth of the economy, inherited fortunes grow faster than what people can earn. The children of rich families start far ahead and stay there.",
        "against": "Studies of whole populations find that inheritances are large next to what poorer heirs already own, so that they lower the differences in wealth measured as shares. Fortunes are also split among heirs and spent over time.",
        "read": f"{PIKETTY}; {EEW}",
    },
    "OPPORTUNITYTAX": {
        "for": "Wealth buys schooling, safety and the freedom to take risks. If chances in life ought not depend on the family one is born into, great inherited fortunes must be limited.",
        "against": "Most heirs get their inheritance late in life, when their chances have long been fixed. Good schools and help for poor children do more for equal chances than a tax on what the old leave.",
        "read": f"{RAWLS}; {MILL}",
    },
    "BEQUESTFREE": {
        "for": "If I may give what is mine to my child while I live, I may give it when I die. A tax that falls only on gifts at death punishes a free transfer like any other.",
        "against": "Rights over property are made by law, and the law may limit them at death, when the owner no longer needs it. Some who defend free transfer accept taxes on bequests that pass down many generations.",
        "read": f"{NOZICK}; Nozick 1989, The Examined Life: Philosophical Meditations",
    },
    "LESSSAVING": {
        "for": "Many people save to leave something to their children. A high tax at death lowers that reward, so the rich save and invest less, or spend more in old age, and studies find that estates shrink where the tax is higher.",
        "against": "Smaller estates under a high tax may show that the rich avoid the tax, not that they save less. Heirs who get large sums also tend to work less, so a tax on what they get can raise the work done in a country.",
        "read": f"{KS}; {HJR}; {PS}",
    },
    "SAVINGBAR": {
        "for": "Slower growth makes everyone poorer in time, the heirs of the poor too. A tax that shrinks the economy harms the people it means to help.",
        "against": "The aim of the tax is a fairer start in life, not the most growth. A small loss of growth can be worth a society in which fortunes do not pass down without limit.",
        "read": f"{MCCAFFERY}; {PS}",
    },
    "NODEATHTAX": {
        "for": "The money was taxed when it was earned. Taxing it again when its owner dies punishes those who save for their families rather than spend.",
        "against": "For the heir, an inheritance is new money, like any other income, and is taxed as such. Many taxes fall on money that was taxed before, such as sales taxes.",
        "read": MCCAFFERY,
    },
    "TAXEDINLIFE": {
        "for": "Great estates are built from pay and profits that were taxed when they were earned, and firms pay tax on their profits before their shares rise in value.",
        "against": "Much of the wealth in the largest estates is a rise in the value of shares, land or firms that were never sold. In some countries such gains are never taxed as income if the owner keeps them until death.",
        "read": f"{PIKETTY}; {MCCAFFERY}",
    },
    "DEATHTAXBAR": {
        "for": "If the money was taxed once and taxing it again is wrong, a tax on it at death is wrong.",
        "against": "A tax on what an heir gets is a tax on the heir's gain, not a second tax on the giver's income. The heir has paid no tax on it.",
        "read": "Murphy & Nagel 2002, The Myth of Ownership: Taxes and Justice",
    },
})

# Billionaires and desert (billionaires)
REASONS.update({
    "BILLIONDESERVED": {
        "for": "Some founders built firms that changed how billions of people live, work and talk. A reward of that size can fit a gift of that size to others. Studies suggest that innovators keep only a small part of the value their innovations create (Nordhaus 2004).",
        "against": "No one works thousands of times harder than a nurse or a teacher. Great fortunes owe much to luck, to the work of others and to what society provides.",
        "read": f"{MILLER}; {FRANK}; {NORDHAUS}",
    },
    "BUILTFORTUNES": {
        "for": "Lists of the richest people show that ever more of them founded their own firms, often in new industries, rather than inheriting their wealth.",
        "against": "Many great fortunes come from firms that face few rivals, from rights to natural resources or from favours bought with political power. Others are inherited, and many self-made founders began with family wealth.",
        "read": f"{KR}; {STIGLITZ}",
    },
    "EARNEDFORTUNE": {
        "for": "A firm grows only as people choose to buy what it sells. If market income is deserved, the fortune that comes from many such choices is deserved too.",
        "against": "Most of a founder's fortune is the rise in value of the shares they own, not income paid for their work. That rise reflects what others expect from the firm's future and the work of its staff.",
        "read": KR,
    },
    "LUCKYFORTUNES": {
        "for": "Many people work as hard and as well as those who become billionaires. Which firm wins often turns on timing, chance meetings and the luck of being first.",
        "against": "Luck alone rarely builds a great firm: those who succeed often failed before and kept trying. Talent and judgment show in the repeated success of some founders.",
        "read": FRANK,
    },
    "LUCKUNDESERVED": {
        "for": "What happens by chance is no one's doing, so no one can take credit for it. That is why many think the gains of pure luck may fairly be shared.",
        "against": "A person who chooses to take a risk may deserve its gains, as they would bear its losses. Luck one chose to face differs from luck that simply happens to one.",
        "read": f"{RAWLS}; {DWORKIN}",
    },
    "LUCKBAR": {
        "for": "If most of a fortune is luck and luck is not deserved, then most of the fortune is not deserved, and no one deserves the whole of it.",
        "against": "Even if luck explains most of the difference, what a founder deserves for the rest can still be very large. Undeserved luck does not cancel desert for what one did.",
        "read": FRANK,
    },
    "EFFORTDESERT": {
        "for": "Effort and the costs a person bears are under their control, while talent and the value of their work depend on luck and on others. So only effort and costs can ground desert.",
        "against": "We judge a surgeon or an athlete by what they achieve, not only by how hard they try. Desert follows the value one's work gives to others.",
        "read": f"{SADURSKI}; {MILLER}",
    },
    "EFFORTBAR": {
        "for": "No one's effort, risk and cost is thousands of times greater than that of another hard worker. So desert by effort cannot reach a billion dollars.",
        "against": "Founding a firm can take decades of work and the risk of losing everything. Some say no one can judge from outside what reward such effort and risk deserve.",
        "read": SADURSKI,
    },
})

# Rent control and housing (rent_control)
REASONS.update({
    "RENTCONTROL": {
        "for": "When rents rise fast, tenants lose their homes, schools and neighbours. Limits on rent rises let families plan their lives and keep communities together.",
        "against": "Limits on rent make landlords less willing to rent out or keep up their housing, and they keep tenants in homes that no longer fit their needs. The supply of housing, not the law, sets rents in the long run.",
        "read": f"{ARNOTT}; {DMQ}; {FS}",
    },
    "HOUSINGRIGHT": {
        "for": "A home is needed for health, work, school and family life. Many human rights texts include a right to housing that is secure and affordable.",
        "against": "A right to a home at a price one can afford would bind someone to supply it. Housing is a good like food, and help for those in need is better than a right against owners.",
        "read": f"{UN}; {CESCR}",
    },
    "TENANTSREMAIN": {
        "for": "A study of San Francisco found that tenants covered by rent control were more likely to remain at their address years later than tenants who were not.",
        "against": "Some covered tenants are rich and would stay anyway. And landlords may force tenants out in other ways, for instance by selling the homes or by converting them.",
        "read": DMQ,
    },
    "SECUREHOME": {
        "for": "If people have a right to a secure home, and limits on rent rises keep people in their homes, the law ought to set such limits.",
        "against": "The same right can be met by building more homes and by help with rent, which do not reduce the housing for rent. A right to housing does not fix the means.",
        "read": f"{CESCR}; {GG}",
    },
    "LESSHOUSING": {
        "for": "In San Francisco, landlords whose buildings came under rent control cut the housing they offered for rent by about a sixth, which, by the study's estimate, raised rents across the city by about 5% (Diamond, McQuade & Qian 2019). The San Francisco controls limited only rent rises and left newer buildings out; the loss came from landlords converting or selling existing homes. Rent control also keeps people in homes that no longer fit them.",
        "against": "Limits only on rent rises, with new buildings exempt, leave the reward for building new homes in place. Some economists find that such moderate controls do little harm.",
        "read": f"{DMQ}; {GL}; {FS}; {ARNOTT}",
    },
    "HOUSINGBAR": {
        "for": "A policy that helps today's tenants by raising the rents of tomorrow's tenants does not help tenants as a whole. Less housing for rent harms the young and newcomers most.",
        "against": "The tenants who remain gain much, and their gain may be worth a higher rent for others, above all if new building is exempt.",
        "read": DMQ,
    },
    "LETTINGFREE": {
        "for": "A lease is a free exchange: the owner offers a home and the tenant agrees to the rent. A law that fixes the price takes from the owner what was theirs to trade.",
        "against": "Housing is not like other goods: moving is costly, so tenants have little power to refuse a rent rise. Many laws already limit the terms of a lease.",
        "read": NOZICK,
    },
    "TOOFEWHOMES": {
        "for": "Where rules on land use are strict, housing costs far more than it costs to build. Cities that build many homes keep rents lower.",
        "against": "Rents are high in cities where many people want jobs, and new building there may serve mainly the rich. Letting more be built may not make homes affordable for the poor.",
        "read": f"{GG}; {RPS}",
    },
    "BUILDINSTEAD": {
        "for": "If a shortage drives rents up, the cure is more homes. Limits on rents treat the sign, not the cause, and slow the building that would end the shortage.",
        "against": "Building takes years. Limits on rent rises can protect tenants now, while new building catches up, and new homes can be exempt.",
        "read": GG,
    },
})

# Automation and jobs (automation)
REASONS.update({
    "SLOWMACHINES": {
        "for": "Change that comes too fast leaves whole towns without work. A tax on machines that replace workers would slow the change and raise money for those who lose.",
        "against": "Machines that do work at a lower cost make goods cheaper and the country richer. Slowing them would make a country fall behind others that do not.",
        "read": f"{AB}; {AR19}",
    },
    "RIGHTTOWORK": {
        "for": "Work gives people self-respect and a place in society, not only an income. Human rights texts include a right to work.",
        "against": "No one is owed a job by others. What people need is enough to live on, and that can be secured without paid work.",
        "read": UN,
    },
    "WORKSLOW": {
        "for": "If people need work and machines will take it away, slowing the machines is the way to keep work for people.",
        "against": "A chance to earn by work can be kept in other ways: shorter hours, training, or jobs the government pays for. Slowing machines makes everyone poorer.",
        "read": f"{FORD}; {AUTOR}",
    },
    "DISPLACEDOWED": {
        "for": "Those who gain from a change that harms others ought to make up the harm. A society that takes the gains of machines and leaves the losers alone is unjust.",
        "against": "Markets change all the time, and no one is owed protection from every loss that change brings. Help for those in need is right, but it is not a debt to every worker who loses a job.",
        "read": f"{AR20}; {JLS}",
    },
    "LASTINGLOSS": {
        "for": "Workers who lose stable jobs in mass layoffs still earn much less many years later. In places where firms bought many robots, jobs and wages fell, and the help paid to those who lose their jobs is small.",
        "against": "Many displaced workers find new jobs within months, and the losses fall over time. Programmes of training and pay while one looks for work can help.",
        "read": f"{JLS}; {AR20}",
    },
    "OWEDSLOW": {
        "for": "If those who lose are owed help and do not get it, the only sure protection is to slow the change that harms them.",
        "against": "The answer to too little help is more help, paid from the gains of the machines, not fewer machines. Slowing the machines also takes away the gains that could pay for that help.",
        "read": f"{AR20}; {FORD}; {BM}",
    },
    "MACHINEGAINS": {
        "for": "For two hundred years, machines that replaced workers made goods cheaper, created new kinds of work and raised the incomes of most people.",
        "against": "Much automation replaces workers without making the country richer as a whole. Firms may buy machines that cost only a little less than the workers they replace, so output hardly rises. Where tax rules favour machines over workers, firms also buy machines that save them money only because of the tax, and the country as a whole gains nothing from them.",
        "read": f"{AUTOR}; {AR19}; {AMR20}",
    },
    "GAINSNOSLOW": {
        "for": "If the whole country gains, the gains can pay for help to those who lose. Slowing the machines throws the gains away.",
        "against": "A richer country as a whole does not help those who lose if the gains go to others. The losses of some can count for more than the gains of many.",
        "read": AUTOR,
    },
    "NOJOBRIGHT": {
        "for": "A job is an agreement between a worker and an employer, not a piece of property. No one has a right that others go on buying what they sell.",
        "against": "Workers give years to a firm and build their lives around a job. Many laws already protect them from losing it without cause or notice.",
        "read": NOZICK,
    },
    "JOBRIGHTBAR": {
        "for": "If no one has a right to keep a job against a cheaper way to do the work, slowing the machines protects something no one has a right to.",
        "against": "The government may slow machines for other reasons than a right to a job, for instance to protect towns or to give people time to adapt.",
        "read": NOZICK,
    },
})
