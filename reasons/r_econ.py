"""Reasons for and against the claims of the economics debates: minimum wage, wealth tax, universal
basic income, free trade and protection. For an empirical claim, the reasons give the evidence each
side cites; they do not decide it."""

REASONS = {}

CARD = "Card & Krueger 1995, Myth and Measurement: The New Economics of the Minimum Wage"
NEUMARK = "Neumark & Wascher 2008, Minimum Wages"
CBO = "CBO 2019, The Effects on Employment and Family Income of Increasing the Federal Minimum Wage"
MACURDY = "MaCurdy 2015, How Effective Is the Minimum Wage at Supporting the Poor?"
NOZICK = "Nozick 1974, Anarchy, State, and Utopia"
PIKETTY = "Piketty 2014, Capital in the Twenty-First Century"
SAEZ = "Saez & Zucman 2019, The Triumph of Injustice: How the Rich Dodge Taxes and How to Make Them Pay"
OECD = "OECD 2018, The Role and Design of Net Wealth Taxes in the OECD"
SCHEUER = "Scheuer & Slemrod 2021, Taxing Our Wealth"
MURPHY = "Murphy & Nagel 2002, The Myth of Ownership: Taxes and Justice"
VANPARIJS = "Van Parijs 1995, Real Freedom for All: What (if Anything) Can Justify Capitalism?"
VPV = ("Van Parijs & Vanderborght 2017, Basic Income: A Radical Proposal for a Free Society and a Sane "
       "Economy")
WHITE = "White 2003, The Civic Minimum: On the Rights and Obligations of Economic Citizenship"
HOYNES = "Hoynes & Rothstein 2019, Universal Basic Income in the United States and Advanced Countries"
ADH = ("Autor, Dorn & Hanson 2013, The China Syndrome: Local Labor Market Effects of Import Competition "
       "in the United States")
RICARDO = "Ricardo 1817, On the Principles of Political Economy and Taxation"
RODRIK = "Rodrik 2011, The Globalization Paradox: Democracy and the Future of the World Economy"
CHANG = "Chang 2002, Kicking Away the Ladder: Development Strategy in Historical Perspective"
LIST = "List 1841, The National System of Political Economy"

# Minimum wage (minimum_wage)
REASONS.update({
    "LIVINGWAGE": {
        "for": "Many people who work all week still cannot pay for housing and food. A wage floor makes employers, not taxpayers, pay the cost of the work they buy.",
        "against": "A living wage differs from city to city and from family to family, so one wage floor fits few of them. Employers may answer a high floor with fewer jobs, fewer hours or higher prices.",
        "read": "Pollin & Luce 1998, The Living Wage: Building a Fair Economy; " + NEUMARK,
    },
    "DECENTPAY": {
        "for": "A person who gives most of their waking week to work has done their part. A society that lets such a person stay poor treats work as worth little.",
        "against": "What a person needs depends on their family, their city and their choices, not only on their work. Pay reflects what work is worth to others, and need is better met by other means.",
        "read": WHITE,
    },
    "LIFTPOVERTY": {
        "for": "Studies of the effect of a large rise in the wage floor find that it would raise the pay of millions of workers and lift many families out of poverty.",
        "against": "Many workers on the minimum wage are young people or second earners in families that are not poor, and many poor families have no one in work. So a higher wage floor reaches the poor only in part.",
        "read": f"{CBO}; {MACURDY}",
    },
    "DECENTPAYLAW": {
        "for": "If workers ought to have enough to live on and a wage floor gets it to them, the law is the direct way to secure it. Tax credits let employers pay too little and pass the cost to taxpayers.",
        "against": "The same goal can be reached by tax credits or wage subsidies. They target poor families better and do not make it costly to hire the least skilled workers.",
        "read": "Phelps 1997, Rewarding Work: How to Restore Participation and Self-Support to Free Enterprise",
    },
    "JOBLOSS": {
        "for": "When labour costs more, employers buy less of it: they cut hours, hire fewer people or use machines. Some studies of rises in the wage floor find such losses, and official estimates for a large rise predict many lost jobs, though with a wide range that includes almost none (CBO 2019). The studies that find little loss looked at moderate rises; a living wage may be well above them in many places, so their results may not carry over.",
        "against": "Many studies of past rises find little or no loss of jobs. Where few employers compete for workers, they can pay less than a worker's work is worth, and a wage floor can then raise pay without cutting jobs. Cengiz et al. cover rises up to about 59% of the state's median wage, and the argument from few employers holds only until pay reaches what a competitive market would pay.",
        "read": f"{CARD}; {NEUMARK}; Cengiz, Dube, Lindner & Zipperer 2019, The Effect of Minimum Wages on Low-Wage Jobs; Manning 2003, Monopsony in Motion: Imperfect Competition in Labor Markets",
    },
    "JOBLOSSBAR": {
        "for": "A worker who loses a job gets nothing from a higher wage floor. A policy meant to help the low-paid ought not to make many of them worse off.",
        "against": "Most low-paid workers would keep their jobs and gain. If those who lose are helped in other ways, the total gain to the low-paid can be worth the losses.",
        "read": f"{NEUMARK}; {CBO}",
    },
    "OWNWAGE": {
        "for": "If my labour is mine, I may sell it on any terms I accept. A law that forbids me to work for less than a set wage takes away my right to choose, and may leave me with no job at all.",
        "against": "Self-ownership does not fix what contracts the law must enforce. Workers with little choice do not really agree to low pay, and the law limits many contracts that people might accept.",
        "read": NOZICK,
    },
})

# Wealth tax (wealth_tax)
REASONS.update({
    "WEALTHTAX": {
        "for": "Income taxes miss much of what the very rich gain, since their fortunes grow by rises in the value of what they own. A small yearly tax on great fortunes reaches that wealth and slows its growth. An OECD review found that a wealth tax can be justified where income from capital and inheritances are taxed lightly.",
        "against": "Most countries that had a wealth tax have ended it. It is hard to value what the rich own, it raises little, and it can drive capital and people away.",
        "read": f"{SAEZ}; {SCHEUER}; {OECD}",
    },
    "WEALTHPOWER": {
        "for": "The very rich fund campaigns, parties, think tanks and media. Studies find that laws follow the wishes of the rich far more often than those of other citizens.",
        "against": "Money does not reliably buy elections: many big spenders lose. The rich also disagree with one another, and voters still choose who governs. The policies the rich favour most are mostly also those the middle class favours most, so laws that follow the rich often follow the middle class too (Enns 2015).",
        "read": "Gilens & Page 2014, Testing Theories of American Politics: Elites, Interest Groups, and Average Citizens; Enns 2015, Relative Policy Support and Coincidental Representation",
    },
    "POWERTAX": {
        "for": "If great fortunes buy power, democracy needs fewer of them. A yearly tax on great wealth limits the power at its source.",
        "against": "Political power can be limited directly, by rules on money in elections and in lobbying. A tax on wealth is a blunt tool for that end.",
        "read": SAEZ,
    },
    "GROWINGSHARE": {
        "for": "When the return on wealth is higher than the growth of the economy, wealth grows faster than incomes. Data for many countries show the share of the richest rising since about 1980.",
        "against": "The rise in the share of income that goes to capital is mostly housing (Rognlie 2015). Newer estimates that allow the richest a higher return on their savings find a smaller rise in their share of wealth than earlier estimates, though still a rise (Smith, Zidar & Zwick 2023). Fortunes are also spread out by heirs, spending and falling returns.",
        "read": f"{PIKETTY}; Rognlie 2015, Deciphering the Fall and Rise in the Net Capital Share: Accumulation or Scarcity?; Smith, Zidar & Zwick 2023, Top Wealth in America: New Estimates under Heterogeneous Returns",
    },
    "GROWINGTAX": {
        "for": "A society in which a few own ever more of everything is unjust and unstable. A wealth tax is the direct way to stop the growth of great fortunes.",
        "against": "A growing share for the rich is no harm if the poor are also better off. What matters is that others are not worse off, not how much the rich own.",
        "read": PIKETTY,
    },
    "FLIGHT": {
        "for": "Many European countries ended their wealth taxes after they raised little. The rich moved abroad or put their wealth in forms that are hard to value or to find.",
        "against": "The old European taxes had many exemptions and let people escape by moving. A tax with few exemptions, an exit tax and the sharing of bank records between countries would raise much more.",
        "read": f"{OECD}; {SAEZ}; {SCHEUER}",
    },
    "FLIGHTBAR": {
        "for": "A tax that raises little but costs much to run, and drives capital away, does more harm than good.",
        "against": "The point of a wealth tax may be to check great fortunes, not to raise money. A tax that leads the rich to hold less wealth would then do its job.",
        "read": SCHEUER,
    },
    "NODOUBLETAX": {
        "for": "Taxing income and then taxing what is saved from it punishes saving. It treats someone who saves more harshly than someone who spends the same income.",
        "against": "Many taxes fall on money that was already taxed: sales taxes, taxes on property and on inheritance. What matters is the fairness of the whole tax system.",
        "read": MURPHY,
    },
    "TAXEDBEFORE": {
        "for": "Fortunes are built from pay and profits that were taxed when earned. Firms also pay tax on their profits before the value of their shares rises.",
        "against": "The largest fortunes are mostly rises in the value of shares that were never sold, and such gains are not taxed as income. Much wealth is also inherited.",
        "read": SAEZ,
    },
    "DOUBLETAXBAR": {
        "for": "If the money was taxed once and taxing it again is wrong, a yearly wealth tax on it is wrong.",
        "against": "A wealth tax is a tax on holding wealth, as a property tax is a tax on holding a house. It does not tax the same income twice, even if that income was taxed before.",
        "read": MURPHY,
    },
    "OWNWEALTH": {
        "for": "What people make by their own work and by free exchange is theirs. Taking part of it every year treats them as if others owned part of them.",
        "against": "What people own depends on laws, including the tax laws, so there is no untaxed property to take from. Self-ownership also says nothing about luck and inheritance.",
        "read": f"{NOZICK}; {MURPHY}",
    },
})

# Universal basic income (basic_income)
REASONS.update({
    "UNIVERSALINCOME": {
        "for": "A basic income ends the poverty trap of benefits that are lost when people earn more. It reaches everyone without forms or tests, and it gives each person a secure floor.",
        "against": "Paying everyone, the rich too, costs a great deal. The same money could do more for those most in need.",
        "read": f"{VPV}; {HOYNES}",
    },
    "REALFREEDOM": {
        "for": "Formal freedom means little to a person who must take any job to eat. Real freedom to choose how to live needs the means to say no.",
        "against": "No one is owed a living without effort. A society owes help to those who cannot work, not to those who choose not to.",
        "read": f"{VANPARIJS}; Mead 1986, Beyond Entitlement: The Social Obligations of Citizenship",
    },
    "FREEDOMINCOME": {
        "for": "Only a payment with no conditions gives everyone the means to refuse bad work. Means-tested help comes with conditions that take that freedom away again.",
        "against": "The freedom to refuse bad work can be secured by help for those in need, or by a guaranteed job at a decent wage, at much less cost.",
        "read": f"{VANPARIJS}; {WHITE}",
    },
    "AUTOMATION": {
        "for": "Machines and software can now do many tasks that once needed people, from driving to writing. Past waves of machines took jobs; this one may take them faster than new ones appear.",
        "against": "For two centuries machines have taken over tasks, and new work has always appeared. Many jobs change with new machines instead of disappearing.",
        "read": "Ford 2015, Rise of the Robots: Technology and the Threat of a Jobless Future; Autor 2015, Why Are There Still So Many Jobs? The History and Future of Workplace Automation",
    },
    "AUTOMATIONINCOME": {
        "for": "If work no longer gives enough people an income, a society must share the wealth that machines produce in another way. A basic income is the simplest way.",
        "against": "Retraining, a shorter working week or public jobs could share the gains from machines without paying everyone.",
        "read": VPV,
    },
    "STOPWORK": {
        "for": "Trials of a guaranteed income in the US in the 1970s found that people worked somewhat less. A recent trial of a monthly cash payment found the same, though the drop was small.",
        "against": "Trials of cash payments, such as those in Finland and the yearly payment to everyone in Alaska, found little or no drop in work. These payments were smaller than a basic income enough to live on.",
        "read": "Robins 1985, A Comparison of the Labor Supply Findings from the Four Negative Income Tax Experiments; Jones & Marinescu 2022, The Labor Market Impacts of Universal and Permanent Cash Transfers: Evidence from the Alaska Permanent Fund; Vivalt, Rhodes, Bartik, Broockman & Miller 2024, The Employment Effects of a Guaranteed Income: Experimental Evidence from Two U.S. States",
    },
    "STOPWORKBAR": {
        "for": "Those who keep working would pay for those who stop. A basic income that many live on without working would lose the support of those who pay for it.",
        "against": "Some who work less would care for children or the old, study or start a business. Those are worth more than a few hours of paid work.",
        "read": WHITE,
    },
    "RECIPROCITY": {
        "for": "Those who take a share of what others produce ought to do their part in return, if they are able. Someone who surfs all day ought not live on others' work.",
        "against": "Many people already give back in ways that are not paid, such as care for family. And the rich who live on inherited wealth are asked for nothing in return.",
        "read": f"Rawls 1988, The Priority of Right and Ideas of the Good; {WHITE}",
    },
    "RECIPROCITYBAR": {
        "for": "A basic income pays those who could work but choose not to. That breaks the duty to contribute, so it treats those who work unfairly.",
        "against": "A duty to contribute need not be enforced by the state with money. Unpaid care and other work count as contributions, and a basic income makes them possible. Some also reply that jobs, like land, are scarce, so those who hold them gain more than a fair share; a basic income gives the others their share (Van Parijs 1991).",
        "read": f"{WHITE}; {VANPARIJS}; Van Parijs 1991, Why Surfers Should Be Fed: The Liberal Case for an Unconditional Basic Income",
    },
    "COST": {
        "for": "Paying every adult enough to live on would cost a large part of a country's income each year. The taxes needed would be far higher than any country now raises.",
        "against": "Much of the cost comes back in taxes from those who earn, and a basic income would replace many benefits. The net cost is far lower than the total paid out.",
        "read": f"{HOYNES}; {VPV}",
    },
    "COSTBAR": {
        "for": "A policy that would harm the economy that pays for it cannot last. It would leave the poor worse off in the end.",
        "against": "A smaller basic income can grow over time as a country can afford it. Great costs may be worth paying for the freedom and security it gives.",
        "read": HOYNES,
    },
})

# Free trade and protection (trade)
REASONS.update({
    "PROTECTION": {
        "for": "Tariffs and limits on imports keep factories and jobs at home and give young industries a chance to grow. Supporters point out that most rich countries grew rich behind such walls. Duties on goods sold below cost or backed by foreign subsidies answer unfair trade.",
        "against": "Tariffs raise prices for everyone who buys, and other countries answer with tariffs of their own. Shielded industries have less reason to improve.",
        "read": f"{LIST}; {CHANG}; Amiti, Redding & Weinstein 2019, The Impact of the 2018 Tariffs on Prices and Welfare",
    },
    "TRADEJOBS": {
        "for": "Studies of towns that faced a sudden rise in imports from China find that many factory jobs were lost there for good, with lower pay and more people out of work for years.",
        "against": "Many workers who lose their jobs to imports find other work, and trade creates jobs in exports and in the firms that use cheaper parts, so losses in some towns need not be losses for good. As context, imports explain only part of the fall in factory jobs: many economists put most of it down to machines, though the estimate is disputed (Autor, Dorn & Hanson put about a quarter of the 1990–2007 US fall on imports from China). And workers who lose their jobs to imports can be helped to move into other work, by training and support while they look.",
        "read": ADH,
    },
    "JOBSBRIDGE": {
        "for": "A country owes its own workers more than it owes foreign producers. If imports destroy whole towns, shielding the industries they depend on is the country's duty.",
        "against": "Help for those who lose their jobs, such as training and support while they move, helps them more than tariffs do. Tariffs also cost the other citizens who pay higher prices.",
        "read": "Lighthizer 2023, No Trade Is Free: Changing Course, Taking on China, and Helping America's Workers",
    },
    "INFANTINDUSTRY": {
        "for": "New firms cannot match the costs of rivals with long experience. The US in the 1800s and Korea in the 1900s built their industries behind tariffs.",
        "against": "Studies find that many shielded industries never grow up. They stay weak and keep asking for more protection.",
        "read": f"{LIST}; {CHANG}; Krueger & Tuncer 1982, An Empirical Test of the Infant Industry Argument; Juhász 2018, Temporary Protection and Technology Adoption: Evidence from the Napoleonic Blockade",
    },
    "INFANTBRIDGE": {
        "for": "If shelter for a time lets an industry grow strong, the long-run gains are worth the short-run costs.",
        "against": "Officials cannot pick which industries will grow up, and shielded industries lobby to keep their shelter. The cure is often worse than the problem.",
        "read": "Hamilton 1791, Report on the Subject of Manufactures; " + LIST,
    },
    "TRADEGAINS": {
        "for": "Each country gains by making what it makes best and buying the rest (comparative advantage). Buyers get cheaper goods and firms get cheaper parts.",
        "against": "The gains can be small and go mostly to a few, while the losses fall heavily on some towns and workers. Some poor countries that opened fast did not grow richer.",
        "read": f"{RICARDO}; Krugman 1993, What Do Undergrads Need to Know about Trade?; {RODRIK}",
    },
    "GAINSBRIDGE": {
        "for": "If the gains are greater than the losses, the winners could pay the losers and all would be better off. Protection throws those gains away.",
        "against": "The winners seldom do pay the losers. A gain on average does not make it right to wreck the lives of some for the benefit of others.",
        "read": "Bhagwati 2002, Free Trade Today; " + RODRIK,
    },
    "FREEEXCHANGE": {
        "for": "If I may buy from a seller in the next town, I may buy from one in the next country. A border does not change what is mine to spend.",
        "against": "Trade between countries happens under rules that governments make, and buyers in a country share its common life. A right to buy can be limited for the common good.",
        "read": "Friedman 1962, Capitalism and Freedom",
    },
    "EXCHANGEBRIDGE": {
        "for": "A tariff is a tax on a free choice to buy. If the choice is a right, the state needs a strong reason to tax or forbid it.",
        "against": "Rights to buy are limited in many ways, by taxes, safety rules and bans. A right to trade can be weighed against other goods, such as jobs at home.",
        "read": "Friedman 1962, Capitalism and Freedom",
    },
})
