"""Reasons for and against the claims of the batch 3A debates: civil disobedience, political
violence and protest, term and age limits for leaders, reparations. For an empirical claim, the
reasons give the evidence each side cites; they do not decide it."""

REASONS = {}

THOREAU = "Thoreau 1849, Resistance to Civil Government"
KING = "King 1963, Letter from Birmingham Jail"
RAWLS = "Rawls 1971, A Theory of Justice"
SIMMONS = "Simmons 1979, Moral Principles and Political Obligations"
BROWNLEE = "Brownlee 2012, Conscience and Conviction: The Case for Civil Disobedience"
DELMAS = "Delmas 2018, A Duty to Resist: When Disobedience Should Be Uncivil"
MORRIS = "Morris 1984, The Origins of the Civil Rights Movement: Black Communities Organizing for Change"
ARENDT = "Arendt 1972, Crises of the Republic"
RAZ = "Raz 1979, The Authority of Law"
HART = "Hart 1955, Are There Any Natural Rights?"
CRITO = "Plato, Crito 50a-54d"
WASOW = "Wasow 2020, Agenda Seeding: How 1960s Black Protests Moved Elites, Public Opinion and Voting"
ENOS = ("Enos, Kaufman & Sands 2019, Can Violent Protest Change Local Policy Support? Evidence from "
        "the Aftermath of the 1992 Los Angeles Riot")
CHENOWETH = "Chenoweth & Stephan 2011, Why Civil Resistance Works"
PIVEN = "Piven & Cloward 1977, Poor People's Movements: Why They Succeed, How They Fail"
MALM = "Malm 2021, How to Blow Up a Pipeline"
PASTERNAK = "Pasternak 2018, Political Rioting: A Moral Assessment"
CHRISTIANO = "Christiano 2008, The Constitution of Equality: Democratic Authority and Its Limits"
TOLSTOY = "Tolstoy 1894, The Kingdom of God Is Within You"
HAMILTON = "Hamilton 1788, The Federalist No. 72"
JEFFERSON = "Jefferson 1787, Letter to James Madison, 20 December 1787"
POSNER = "Posner 1995, Aging and Old Age"
SALTHOUSE = "Salthouse 2010, Major Issues in Cognitive Aging"
COMPETENT = "Brennan 2011, The Right to a Competent Electorate"
GINSBURG = "Ginsburg, Melton & Elkins 2011, On the Evasion of Executive Term Limits"
BOXILL = "Boxill 1972, The Morality of Reparation"
THOMPSON = "Thompson 2002, Taking Responsibility for the Past: Reparation and Historical Injustice"
COATES = "Coates 2014, The Case for Reparations"
DARITY = ("Darity & Mullen 2020, From Here to Equality: Reparations for Black Americans in the "
          "Twenty-First Century")
WILLIAMS = "Williams 1944, Capitalism and Slavery"
ELTIS = ("Eltis & Engerman 2000, The Importance of Slavery and the Slave Trade to Industrializing "
         "Britain")
WILSON = "Wilson 1987, The Truly Disadvantaged: The Inner City, the Underclass, and Public Policy"
WALDRON = "Waldron 1992, Superseding Historic Injustice"
AJR = ("Acemoglu, Johnson & Robinson 2005, The Rise of Europe: Atlantic Trade, Institutional Change, "
       "and Economic Growth")
HOROWITZ = "Horowitz 2002, Uncivil Wars: The Controversy over Reparations for Slavery"
NOZICK = "Nozick 1974, Anarchy, State, and Utopia"

# Civil disobedience (disobedience)
REASONS.update({
    "DISOBEDIENCE": {
        "for": "Sit-ins at lunch counters and marches without a permit broke laws, and they are now honoured. When a law is gravely unjust and lawful protest has failed for years, breaking it in public can be the most honest way to say so.",
        "against": "In a democracy, every citizen can vote, speak, go to court and campaign. Those who break a law because they judge it unjust put their own judgment above the law that all others must obey.",
        "read": f"{THOREAU}; {KING}; {RAWLS}; {ARENDT}",
    },
    "DUTYTOOBEY": {
        "for": "A citizen who enjoys the protection of the laws, and has a say in making them, owes it to fellow citizens to obey them all, not only the laws they like. A duty that ended wherever a citizen judged a law seriously unjust would make each citizen the judge of their own case, so the duty covers those laws too, though it may be outweighed.",
        "against": "No general duty to obey every law has been shown: most citizens never agreed to one, and benefits they did not ask for do not create one. A law that commands a grave wrong gives no reason to obey it.",
        "read": f"{CRITO}; {RAWLS}; {SIMMONS}; {RAZ}",
    },
    "OBEYBAR": {
        "for": "If one ought to obey every law, then breaking one is a wrong, whatever the cause. The right reply to an unjust law is to persuade others to change it.",
        "against": "A duty to obey can be real and still be outweighed, as a promise can be outweighed by the need to save a life. Lawful means can take generations while people suffer now.",
        "read": f"{CRITO}; {KING}; {RAWLS}",
    },
    "OBEYAUTHORITY": {
        "for": "Legitimate authority is a right to be obeyed. So a duty to obey every law of a democracy is a duty to obey its government, and that government has legitimate authority.",
        "against": "A duty to obey the law may be owed to fellow citizens, out of fairness, and not to the government. Then the duty need not mean that the government has a right to be obeyed.",
        "read": f"{SIMMONS}; {RAZ}; {HART}",
    },
    "UNJUSTLAW": {
        "for": "A law that commands people to do grave wrong, or that denies some people their basic rights, has no moral force. Some add the natural-law thesis that an unjust law is no true law at all.",
        "against": "Citizens disagree about which laws are unjust. If each may treat the laws they judge unjust as void, the law binds no one who disagrees with it.",
        "read": f"{KING}; Aquinas c. 1270, Summa Theologiae; {RAWLS}",
    },
    "UNJUSTBREAK": {
        "for": "If there is no duty to obey a seriously unjust law, then breaking it, or breaking another law to protest it, wrongs no one by the mere fact of breaking the law.",
        "against": "Even without a duty to obey, breaking a law can be wrong for other reasons: it can harm others or set an example that others follow.",
        "read": f"{KING}; {BROWNLEE}",
    },
    "PROTESTWORKS": {
        "for": "Historians of the civil rights movement find that sit-ins, freedom rides and marches without permits built the pressure that led to the laws of 1964 and 1965, after decades of lawful effort had changed little.",
        "against": "Others give more weight to court cases, elections and changes in the economy and the parties. Whether the same changes would have come as soon without lawbreaking cannot be tested directly.",
        "read": f"{MORRIS}; {CHENOWETH}",
    },
    "WORKSPERMIT": {
        "for": "If breaking a law in protest is what it takes to end a serious injustice sooner, the suffering it spares can justify it.",
        "against": "That a means works does not make it right. Some who succeeded by breaking the law did wrong in doing so, and others with worse causes can use the same means.",
        "read": f"{BROWNLEE}; {RAWLS}",
    },
    "LAWLESSNESS": {
        "for": "Those who hold it say that every public break with the law teaches that laws bind only those who agree with them. Others who see protesters break the law learn that they may do the same for causes of their own.",
        "against": "Those who deny it say that open lawbreaking that accepts the punishment shows respect for the law, not contempt. Democracies with long traditions of civil disobedience have not fallen into lawlessness. There is little direct evidence either way.",
        "read": f"{CRITO}; {RAWLS}; {ARENDT}",
    },
    "LAWLESSBAR": {
        "for": "If each act of civil disobedience weakens respect for the law, the harm falls on everyone, and the cause of one group cannot justify it.",
        "against": "A small loss of respect for the law can be worth less than ending a grave injustice. The harm of an unjust law can also weaken respect for the law.",
        "read": f"{CRITO}; {RAWLS}",
    },
    "FIDELITYTOLAW": {
        "for": "Breaking a law in public and accepting the punishment shows that the protester respects the law as a whole, and speaks to the conscience of fellow citizens. Secret lawbreaking does neither.",
        "against": "Those who hid people escaping slavery, or who help people escape persecution today, had to act in secret, or they could not have helped. Accepting an unjust punishment is not always a duty. King and Rawls make openness a condition of civil disobedience, not a ban on all secret resistance to grave injustice. King wrote that he would have aided and comforted Jews in Hitler's Germany, though the law forbade it.",
        "read": f"{KING}; {RAWLS}; {DELMAS}",
    },
    "UNJUSTCOVERT": {
        "for": "If an unjust law gives no duty to obey it, there is no duty to accept its punishment either. Accepting the punishment would treat the unjust law as binding.",
        "against": "One can accept the punishment not because the law binds, but to show respect for the legal order as a whole and to win over others. King and Rawls ask this of civil disobedience; neither bans all secret resistance to grave injustice.",
        "read": f"{DELMAS}; {KING}",
    },
})

# Political violence and protest (political_violence)
REASONS.update({
    "PROTESTVIOLENCE": {
        "for": "Some injustices put lives in danger now, while peaceful protest is ignored. Those who suffer violence from the state, or from others the state does not stop, may sometimes answer with force.",
        "against": "In a democracy, there are peaceful ways to seek change. Violence hurts people who may be innocent, invites more violence, and lets the side with the most force win.",
        "read": f"{PASTERNAK}; {DELMAS}; {KING}",
    },
    "PROPERTYDAMAGE": {
        "for": "Things can be replaced; people cannot. Breaking a window or putting a machine out of use, when no one is put in danger, can draw attention to a grave injustice or stop a harm.",
        "against": "Damage falls on owners who may have done nothing wrong, such as a small shop owner. It frightens people, and it turns many against the cause.",
        "read": f"{MALM}; {PASTERNAK}",
    },
    "PROPERTYVIOLENCE": {
        "for": "Burning a family's shop can ruin their life, and a crowd that breaks windows frightens those nearby. Whoever rejects violence against people has the same reasons to reject damage to what they own.",
        "against": "Hurting a person and breaking a thing are different in kind. One can hold that violence against people is never permissible in protest while damage to things, when no one is put in danger, sometimes is.",
        "read": f"{MALM}; {KING}",
    },
    "DEFENCEPROTEST": {
        "for": "If one may kill to save an innocent life, one may sometimes use force to stop an injustice that kills, when nothing else will stop it in time.",
        "against": "Self-defence answers a single attacker in the moment. Violence in protest is planned, aims at a whole system, and often hurts people who are not attacking anyone.",
        "read": f"{PASTERNAK}; {DELMAS}",
    },
    "EQUALNOVIOLENCE": {
        "for": "In a democracy, each citizen has one vote. Those who use force to get their way take a greater say for themselves than other citizens have.",
        "against": "When an injustice already denies some citizens an equal say, force that restores it does not take more than an equal share.",
        "read": f"{CHRISTIANO}; {DELMAS}",
    },
    "BACKLASH": {
        "for": "Those who hold it cite studies of the 1960s in the United States, which find that peaceful protests drew support for civil rights, while protests in which protesters used violence moved voters towards candidates who promised law and order. Studies of campaigns for regime change or independence around the world, 1900–2006, find that nonviolent ones succeeded more often, though few of these campaigns took place in democracies.",
        "against": "Those who deny it cite a study of Los Angeles after the riot of 1992, which found more support for spending on the poor among those nearby. They say that peaceful protest is often ignored until unrest makes those in power listen. The evidence is mixed.",
        "read": f"{WASOW}; {CHENOWETH}; {ENOS}",
    },
    "BACKLASHBAR": {
        "for": "Protest aims to win change. If a kind of protest makes change less likely, it hurts the cause and harms people for nothing.",
        "against": "Whether a protest is right depends on more than its effects on public opinion: a protest can be right even if many dislike it, as many disliked the civil rights marches.",
        "read": WASOW,
    },
    "CONCESSIONS": {
        "for": "Those who hold it point to cases where those in power gave poor people more help after riots, and argue that the poor win most when they disrupt. A study of Los Angeles found that, after the riot of 1992, voters near it gave more support to public spending in later ballot measures.",
        "against": "Those who deny it say that change after riots came from other causes, or would have come anyway, and that riots more often led to harsher policing. The evidence is mixed.",
        "read": f"{PIVEN}; {ENOS}; {WASOW}",
    },
    "WINSPERMIT": {
        "for": "If damage to things, with no one hurt, has won changes that peaceful protest could not, the good it does can outweigh the harm to what was damaged.",
        "against": "That a means sometimes works does not make it right: those whose things are damaged did not agree to pay for the change.",
        "read": f"{MALM}; {PIVEN}",
    },
})

# Term and age limits (term_limits)
REASONS.update({
    "TERMLIMITS": {
        "for": "No one should hold the highest office for too long. A fixed number of terms keeps power from becoming personal and opens the way to new leaders.",
        "against": "If voters want to keep a leader who serves well, a limit forces them to lose that leader. A limit takes a choice away from the voters.",
        "read": f"{HAMILTON}; {JEFFERSON}; {GINSBURG}",
    },
    "AGELIMIT": {
        "for": "Many jobs with great responsibility have a fixed age at which one must stop. Leading a country is among the hardest jobs there are.",
        "against": "People age at very different rates. An age limit would bar some able leaders and is unfair to older people as a group.",
        "read": POSNER,
    },
    "ENTRENCH": {
        "for": "Those who hold it point to leaders in many countries who, with no limit on their terms, filled the courts with allies, silenced the press and won one election after another until they could not be removed.",
        "against": "Those who deny it point to long-serving leaders in stable democracies who left office when they lost an election. Where courts and press are strong, voters can remove a leader without a limit. Leaders who face a limit also try to change the rules to stay.",
        "read": GINSBURG,
    },
    "ENTRENCHLIMIT": {
        "for": "If leaders with no limit tend to make themselves impossible to remove, a fixed limit protects the elections that let voters remove them.",
        "against": "A limit is a weak guard: leaders who mean to stay can change the law, and strong courts, a free press and fair elections guard better.",
        "read": GINSBURG,
    },
    "AGEDECLINE": {
        "for": "Those who hold it point out that memory and speed of thought decline, on average, with age, and that the risk of diseases of the mind rises steeply after seventy-five.",
        "against": "Those who deny it point out that people differ greatly: many people over seventy-five think as well as most younger people, and experience and judgment can make up for slower thought.",
        "read": f"{SALTHOUSE}; {POSNER}",
    },
    "DECLINELIMIT": {
        "for": "If people have a right not to be governed by those who choose incompetently, and old age makes most people less able to lead, a fixed age limit protects that right.",
        "against": "Being less able than one was is not being incompetent. Each candidate can be judged on their own abilities, by voters or by tests of health.",
        "read": f"{COMPETENT}; {POSNER}",
    },
    "LEADEREXPERIENCE": {
        "for": "A leader learns the job over years. A limit forces out leaders just when they know most, and in their last term they no longer face the voters, so they have less reason to serve them.",
        "against": "Those who deny it say that new leaders bring new ideas, and that leaders in their last term can act for the long run without fear of losing an election. There is little evidence that limits make government worse.",
        "read": HAMILTON,
    },
    "EXPERIENCEBAR": {
        "for": "If limits make government worse, they defeat their own purpose: good government.",
        "against": "Some loss of experience can be a fair price for keeping power from becoming fixed in one person.",
        "read": f"{HAMILTON}; {JEFFERSON}",
    },
    "VOTERSJUDGE": {
        "for": "In a democracy, the people choose who governs them. Rules that bar some candidates take that choice away and put the judgment of the law in place of the judgment of the voters.",
        "against": "Democracies already set rules for who may stand, such as a lowest age. Voters can be misled, and some limits protect the voters of the future.",
        "read": HAMILTON,
    },
    "VOTERSTERMBAR": {
        "for": "A term limit tells voters that a leader they would choose is unfit because of time in office. That is the voters' judgment to make.",
        "against": "A term limit does not judge whether a person is fit. It is a rule that keeps elections free and fair, like rules on spending.",
        "read": f"{HAMILTON}; {GINSBURG}",
    },
    "VOTERSAGEBAR": {
        "for": "An age limit tells voters that a candidate they would choose is unfit because of age. Voters can judge for themselves whether a candidate is still able.",
        "against": "Voters may not see the decline that doctors can see, and parties may hide it. A clear rule protects everyone.",
        "read": POSNER,
    },
})

# Reparations (reparations)
REASONS.update({
    "REPARATIONS": {
        "for": "Slavery and colonial rule took the labour, land and lives of millions, and the countries that did this never repaired it. A wrong that is not repaired is still owed.",
        "against": "Those who held slaves and those who were enslaved are dead. Paying now takes money from people who did nothing wrong and gives it to people chosen by their ancestry.",
        "read": f"{BOXILL}; {COATES}; {DARITY}; {HOROWITZ}",
    },
    "LASTINGREPAIR": {
        "for": "If the harm of slavery and of the laws that followed it still lasts, in lower wealth and fewer chances, it is still there to be repaired.",
        "against": "A lasting harm calls for help to those who suffer it, but not for reparations: help can be given by need, without tying it to a wrong done long ago. The harm that lasts may come from later wrongs, such as segregation, not from slavery or colonial rule, so the repair, if any, may be owed for those.",
        "read": f"{COATES}; {WALDRON}",
    },
    "STATEDEBT": {
        "for": "A country keeps its treaties and pays its old debts, though those who made them have died. The same country owes repair for the wrongs it did.",
        "against": "A debt is an agreement the country made and that others relied on. Wrongs done long ago may be superseded: so much has changed that the old claims no longer hold.",
        "read": f"{THOMPSON}; {BOXILL}; {WALDRON}",
    },
    "STATEDEBTREPAIR": {
        "for": "Slavery and colonial rule were grave wrongs done by countries that still exist, under the same governments' laws. If any wrongs are still owed, these are.",
        "against": "Even if a country owes something for its old wrongs, that need not take the form of reparations: an apology, a memorial or teaching the history may be what is owed.",
        "read": THOMPSON,
    },
    "NOINHERITEDGUILT": {
        "for": "No one chooses their ancestors. To make someone pay for a wrong done before they were born is to blame them for something they could not have prevented.",
        "against": "Owing repair is not the same as being guilty. Someone who inherits a stolen house owes it back, though they stole nothing.",
        "read": f"{HOROWITZ}; {THOMPSON}",
    },
    "TAXPAYERSBAR": {
        "for": "Reparations would be paid from taxes, and so by citizens, including recent immigrants and the descendants of those who fought against slavery. None of them did this wrong.",
        "against": "Citizens pay a country's old debts through taxes too, though they did not borrow the money. The debt is the government's, not any person's guilt.",
        "read": f"{HOROWITZ}; {COATES}",
    },
    "ENRICHED": {
        "for": "Those who hold it point out that profits from slave labour and the trade in enslaved people helped pay for the growth of banks, ports and industry, and that colonies supplied land, goods and taxes to the countries that ruled them.",
        "against": "Those who deny it say that the profits of the slave trade were small beside the whole economy, and that the wealth of rich countries came mainly from industry, trade and new ways of working. Economic historians still dispute how much.",
        "read": f"{WILLIAMS}; {ELTIS}; {AJR}",
    },
    "ENRICHEDREPAY": {
        "for": "Wealth gained by injustice does not become rightly held because it was passed on. Those who hold it owe it to those it was taken from, or their heirs.",
        "against": "After centuries, the wealth gained from these wrongs is mixed with all other wealth, and cannot be traced to those who hold it now or to those it was taken from.",
        "read": f"{NOZICK}; {WALDRON}",
    },
    "NEEDINSTEAD": {
        "for": "Those who hold it say that help to all who are poor, whatever their ancestry, reaches most of those still harmed, wins wider support and divides people less.",
        "against": "Those who deny it point out that the gap in wealth between Black and white families in the United States is large even at the same income, so help by income alone leaves most of it in place.",
        "read": f"{WILSON}; {DARITY}",
    },
    "NEEDBAR": {
        "for": "If help by need would repair the harm as well, there is no reason to choose a policy that divides people by their ancestry.",
        "against": "Reparations repair a wrong, not only a harm: they say who did it and that it was wrong. Help by need says nothing of this.",
        "read": f"{WILSON}; {BOXILL}",
    },
})
