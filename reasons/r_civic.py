"""Reasons for and against the claims of the everyday debates: war, giving, guns and affirmative
action."""

REASONS = {}

# War and pacifism (war)
REASONS.update({
    "WARPERMISSIBLE": {
        "for": "Some wars seem to have stopped far greater evils, such as conquest and genocide. Refusing to fight would have let those evils win.",
        "against": "War kills on a vast scale, mostly people who chose nothing. Nonviolent resistance has often succeeded where war seemed the only option.",
        "read": "Walzer 1977, Just and Unjust Wars; Holmes 1989, On War and Morality",
    },
    "SELFDEFENCE": {
        "for": "An attacker who threatens an innocent life makes himself liable to be stopped. The victim has no duty to let herself be killed.",
        "against": "Love of enemies and nonresistance forbid returning violence for violence. Every person keeps the right not to be killed, even while attacking.",
        "read": "Thomson 1991, Self-Defense; Tolstoy 1894, The Kingdom of God Is Within You",
    },
    "DOMESTICANALOGY": {
        "for": "A nation is its people. If each person may defend their life against an attacker, they may do so together, through their state.",
        "against": "Wars kill many people who pose no threat, such as conscripts and civilians. Defending a state's land or rule is not the same as defending a life.",
        "read": "Walzer 1977, Just and Unjust Wars; Rodin 2002, War and Self-Defense",
    },
    "CIVILIANS": {
        "for": "No modern war has been fought without civilian deaths. Bombs miss, targets are mistaken, and fighting destroys homes, food and medicine.",
        "against": "Some wars, such as battles at sea or in empty land, have been fought almost wholly between soldiers. Precise weapons make such wars more likely.",
        "read": "Lazar 2015, Sparing Civilians",
    },
    "NOCOLLATERAL": {
        "for": "A death that one foresees is still a death one causes. The victims are just as dead, and they never agreed to bear that cost. Armies also shift risk from their own soldiers onto enemy civilians, for example by bombing from a safe height.",
        "against": "If foreseen civilian deaths always forbade an act, no state could defend its people at all. Then aggressors would win whenever they fight among civilians.",
        "read": "Holmes 1989, On War and Morality; May 2015, Contingent Pacifism: Revisiting Just War Theory",
    },
    "LASTRESORT": {
        "for": "War does so much harm that any less harmful way that might work ought to come first.",
        "against": "Waiting for every option to fail can cost many lives. Peaceful means can also be used only to buy time for an attacker.",
        "read": "Walzer 2004, Arguing About War",
    },
    "PEACEFULMEANS": {
        "for": "One can always try another round of talks, another sanction or another offer. Organized nonviolent resistance has often succeeded.",
        "against": "Against an invasion already under way, talks do not stop the killing in time. Then no peaceful means is truly left.",
        "read": "Chenoweth & Stephan 2011, Why Civil Resistance Works; Walzer 2004, Arguing About War",
    },
    "RESCUEWAR": {
        "for": "If war may save one's own people from an attacker, the same reason applies to people across a border. Innocent lives count the same wherever they are.",
        "against": "A nation's war of defence rests on its people's consent and its own government's duty. Strangers abroad have not asked for rescue, and wars of rescue are easily abused.",
        "read": "Walzer 1977, Just and Unjust Wars; Mill 1859, A Few Words on Non-Intervention",
    },
    "NONINTERVENTION": {
        "for": "Peoples must win their own freedom. Outside wars of rescue often serve the interests of the stronger state, and they can make things worse.",
        "against": "Standing by during a genocide, as in Rwanda, seems wrong when force could stop it. A state that kills its own people loses its claim to be left alone.",
        "read": "Mill 1859, A Few Words on Non-Intervention; Walzer 1977, Just and Unjust Wars",
    },
    "NONCOMBATANT": {
        "for": "Civilians pose no threat, so nothing makes them liable to be killed. Killing them to frighten their government uses them as mere means: this is terrorism.",
        "against": "If bombing cities ends a war sooner, it may save more lives, civilian and military, than it costs. Then refusing may cause more deaths overall. Nuclear deterrence, which many states accept, also rests on a threat to destroy cities.",
        "read": "Anscombe 1956, Mr Truman's Degree; Nagel 1972, War and Massacre; Walzer 1977, Just and Unjust Wars",
    },
    "LESSEREVIL": {
        "for": "Once war is permitted, its aim is to win at the lowest cost in lives. When targeting civilians is needed to avoid a greater disaster, the same reasoning permits it.",
        "against": "Permitting war does not permit every means of fighting it. The rule against killing those who pose no threat holds even when it makes winning harder.",
        "read": "Stimson 1947, The Decision to Use the Atomic Bomb; Walzer 1977, Just and Unjust Wars",
    },
    "WARMEANS": {
        "for": "Allowing civilian deaths as a side effect, while forbidding them as a means, is the same harm judged two ways. That is exactly what the means principle says.",
        "against": "The difference may lie elsewhere than in means and side effects, for example in what the attacker could have known or in the number killed.",
        "read": "Anscombe 1961, War and Murder; Walzer 1977, Just and Unjust Wars",
    },
})

# Giving to the distant poor (giving)
REASONS.update({
    "POND": {
        "for": "A child's life matters far more than a pair of shoes or a suit. Walking past would be monstrous.",
        "against": "Almost no one denies this verdict. The question is what follows from it for people far away.",
        "read": "Singer 1972, Famine, Affluence, and Morality",
    },
    "AIDWORKS": {
        "for": "Careful trials show that bed nets, deworming and vitamin programmes save lives for a few thousand dollars each.",
        "against": "Aid can feed corruption, weaken the bond between governments and their citizens, and fail in ways that trials miss.",
        "read": "Singer 2009, The Life You Can Save; Deaton 2013, The Great Escape: Health, Wealth, and the Origins of Inequality",
    },
    "IMPARTIAL": {
        "for": "A child's suffering is just as bad whether it happens next door or on another continent. Mere location cannot change what a life is worth.",
        "against": "We stand in closer relations to those near us, and we can know and help them better. Many think that duties to rescue are stronger for those nearby.",
        "read": "Singer 1972, Famine, Affluence, and Morality; Kamm 2007, Intricate Ethics",
    },
    "NODISTANCE": {
        "for": "What made saving the child a duty was the great need and the small cost. If donations meet the same need at the same cost, the duty carries over.",
        "against": "The pond is a single emergency in which one person alone can help. Global poverty is a lasting problem that millions of others could also address.",
        "read": "Unger 1996, Living High and Letting Die: Our Illusion of Innocence; Kamm 2007, Intricate Ethics",
    },
    "CHARITY": {
        "for": "People have a right to what they have earned. Helping strangers is generous and good, but no one may demand it as a debt.",
        "against": "If a life can be saved for the price of a meal out, calling the gift optional seems to treat a death as a matter of taste.",
        "read": "Narveson 2003, We Don't Owe Them a Thing!",
    },
    "ITERATE": {
        "for": "After one gift, the next life can still be saved at the same small cost. The same reasoning applies again, until giving costs as much as it helps.",
        "against": "No one need do more than their fair share: what they would give if every well-off person gave. And one's own life and projects also matter.",
        "read": "Murphy 2000, Moral Demands in Nonideal Theory; Cullity 2004, The Moral Demands of Affluence",
    },
    "HARMPOOR": {
        "for": "Rich countries shape trade rules, protect their own farmers, and buy resources from rulers who seized them. These rules keep many people poor.",
        "against": "Global poverty has fallen sharply as trade grew. Poverty has many local causes, such as war and bad government.",
        "read": "Pogge 2002, World Poverty and Human Rights; Risse 2005, How Does the Global Order Harm the Poor?",
    },
    "RECTIFY": {
        "for": "Whoever shares in causing a harm owes its victims repair. That is a duty of justice, stronger than a duty to help strangers.",
        "against": "The fitting remedy for harmful rules is to change them. Giving money does not undo the harm and may let the rules stand.",
        "read": "Pogge 2002, World Poverty and Human Rights",
    },
    "EFFECTIVE": {
        "for": "If the point of giving is to help, then helping a hundred people instead of one, at the same cost, is better.",
        "against": "Ranking causes by measurable good can ignore what is hard to measure, such as justice or political change.",
        "read": "Singer 2015, The Most Good You Can Do; MacAskill 2015, Doing Good Better",
    },
    "PERSONALCAUSE": {
        "for": "Giving is partly an expression of what one loves and of the communities one belongs to. Others may not dictate it.",
        "against": "If a gift elsewhere would save a life, choosing a favourite cause instead lets someone die for the sake of one's taste.",
        "read": "Singer 2015, The Most Good You Can Do",
    },
})

# Guns and self-defence (guns)
REASONS.update({
    "MEANSRIGHT": {
        "for": "A right to defend one's life means little without the means to do it. For a small or old person facing a strong attacker, a gun may be the only effective means.",
        "against": "A right to self-defence does not give a right to every means of it. Guns are not needed for most defence, and they bring large risks to others.",
        "read": "Huemer 2003, Is There a Right to Own a Gun?; LaFollette 2000, Gun Control",
    },
    "TYRANNY": {
        "for": "Governments find it harder to oppress a people who can resist. Disarming the population has often come before oppression.",
        "against": "Private guns are no match for a modern army. Democracies guard against tyranny by courts, elections and a free press, not by arms.",
        "read": "Madison 1788, The Federalist No. 46; DeGrazia & Hunt 2016, Debating Gun Control: How Much Regulation Do We Need?",
    },
    "TYRANNYRIGHT": {
        "for": "If armed citizens guard against tyranny, each citizen needs to be free to own a gun, or the guard does not exist.",
        "against": "A safeguard for the people as a whole may be met by an organized militia under rules. It need not give each person a right to a gun.",
        "read": "DeGrazia & Hunt 2016, Debating Gun Control: How Much Regulation Do We Need?",
    },
    "MOREGUNS": {
        "for": "Places and homes with more guns have more gun suicides and more gun murders. A gun turns many quarrels and crises into deaths.",
        "against": "Some studies find that guns carried by law-abiding people deter crime. Rates of violence depend mostly on other factors, such as poverty, gangs and untreated mental illness: people kill, not guns.",
        "read": "Hemenway 2004, Private Guns, Public Health; Lott 1998, More Guns, Less Crime",
    },
    "SAFETYBAN": {
        "for": "Preventing many deaths is a strong reason for a law. The state already bans other things that are dangerous to the public.",
        "against": "A ban punishes the many who use guns safely for the acts of a few, and it leaves people without defence against those who keep guns illegally. More deaths may justify narrower limits, such as on some kinds of guns, not a ban on most guns.",
        "read": "LaFollette 2000, Gun Control; DeGrazia & Hunt 2016, Debating Gun Control: How Much Regulation Do We Need?",
    },
    "RIGHTBARSBAN": {
        "for": "A right protects a person even when its exercise has costs for others. Otherwise any right could be taken away for a small gain in safety.",
        "against": "Many rights, such as free movement or free speech, have limits when they put the public at serious risk. The right to a gun can be one of them.",
        "read": "Huemer 2003, Is There a Right to Own a Gun?",
    },
    "MONOPOLY": {
        "for": "In a lawful society the state takes over the use of force from private people. Police are trained, accountable and bound by rules; private gun owners are not.",
        "against": "The police often arrive too late to stop an attack. A person in danger cannot wait for them, and the state does not promise to protect any one person.",
        "read": "Weber 1919, Politics as a Vocation; Huemer 2003, Is There a Right to Own a Gun?",
    },
    "LICENSING": {
        "for": "A licence and a background check keep guns from people with violent records or serious mental illness, at small cost to everyone else.",
        "against": "Permission from the state turns a right into a privilege. Licence rules can be used to deny guns to unpopular groups.",
        "read": "DeGrazia & Hunt 2016, Debating Gun Control: How Much Regulation Do We Need?",
    },
    "NOLICENCE": {
        "for": "One needs no licence to speak or to pray. If owning a gun is a right, a licence rule treats it as a favour the state grants.",
        "against": "Many rights have conditions: one needs to register to vote. Checks that only screen out dangerous people do not deny the right to anyone else.",
        "read": "Huemer 2003, Is There a Right to Own a Gun?",
    },
})

# Affirmative action (affirmative)
REASONS.update({
    "COLOURBLIND": {
        "for": "Judging people by race was the core wrong of segregation. The cure is to stop doing it, for everyone, without exceptions.",
        "against": "Rules that ignore race can keep in place the unequal starting points that past racial rules created.",
        "read": "Goldman 1979, Justice and Reverse Discrimination; Cohen & Sterba 2003, Affirmative Action and Racial Preference: A Debate",
    },
    "BESTQUALIFIED": {
        "for": "Those who worked hardest and achieved most have earned the place. Taking it from them for another reason wrongs them.",
        "against": "Qualifications reflect luck in family, schooling and talent as well as effort. A place is not a prize: it goes to whoever best serves the institution's aims. Admissions already depart from merit, for example by favouring the children of former students.",
        "read": "Dworkin 1977, Taking Rights Seriously",
    },
    "MERITBAR": {
        "for": "If a person deserves a place, giving it to someone else for any reason, race included, is unjust to that person.",
        "against": "Even deserved claims can be outweighed by weighty aims, such as repairing a serious injustice.",
        "read": "Thomson 1973, Preferential Hiring",
    },
    "QUALBASES": {
        "for": "Qualifications grow from talents, and talents come from genes and upbringing. Deserving the fruit seems to need deserving the root.",
        "against": "One can deserve a reward for what one did with one's talents, even if one did not deserve the talents themselves.",
        "read": "Rawls 1971, A Theory of Justice; Nozick 1974, Anarchy, State, and Utopia",
    },
    "PASTWRONGS": {
        "for": "Gaps in wealth, housing and schooling between racial groups track slavery, segregation and discrimination in lending and housing.",
        "against": "On this view, today's gaps come from later causes, such as family structure, culture and the economy, not from past racial injustice. Groups with similar histories of injustice now stand far apart.",
        "read": "Boxill 1984, Blacks and Social Justice; Anderson 2010, The Imperative of Integration; Sowell 1981, Ethnic America: A History",
    },
    "COMPENSATE": {
        "for": "Those who still bear the effects of a wrong are owed repair. Weighing race is a way to repair effects that fell on people by race.",
        "against": "Repair is owed by those who did the wrong to those it harmed. Race-based preferences help people who were not harmed and burden people who did nothing wrong.",
        "read": "Thomson 1973, Preferential Hiring; Goldman 1979, Justice and Reverse Discrimination",
    },
    "EQUALCHANCES": {
        "for": "Two runners treated alike at the finish line are not equal if one started far behind. Opportunity needs a fair start, not only fair judging.",
        "against": "Equal opportunity means that each application is judged by the same standards. Making up for unequal starts is a different aim.",
        "read": "Rawls 1971, A Theory of Justice",
    },
    "RACEHELPS": {
        "for": "Studies of selective colleges found that students admitted with the help of race graduated at high rates and went on to good careers and civic leadership.",
        "against": "An applicant admitted with much lower scores than classmates may fall behind and drop out of a hard field, where a less selective school would have let them thrive (mismatch).",
        "read": "Bowen & Bok 1998, The Shape of the River; Sander 2004, A Systemic Analysis of Affirmative Action in American Law Schools",
    },
    "LEVELFIELD": {
        "for": "If race still shapes people's chances, weighing race in admissions corrects for what the measures of merit leave out.",
        "against": "Unequal chances can be widened by help that does not weigh race, such as outreach, aid for poor families, better schools and preference by class.",
        "read": "Boxill 1984, Blacks and Social Justice; Kahlenberg 1996, The Remedy: Class, Race, and Affirmative Action",
    },
    "DIVERSITY": {
        "for": "Students and workers learn more, and serve a diverse public better, when they meet people with different experiences.",
        "against": "Racial diversity is a poor proxy for diversity of views. The benefits that studies find are small or mixed.",
        "read": "Bowen & Bok 1998, The Shape of the River; Anderson 2010, The Imperative of Integration",
    },
    "DIVERSEPERMIT": {
        "for": "An institution may choose its members by what serves its aims. If diversity serves those aims, race may count like any other qualification.",
        "against": "Using race as a means to benefit others treats applicants as members of a group, not as individuals.",
        "read": "Dworkin 1977, Taking Rights Seriously",
    },
    "RACECATEGORIES": {
        "for": "One cannot give weight to a person's race without sorting people into racial groups.",
        "against": "Weight could go to the history of discrimination a person faced, without any fixed racial categories.",
        "read": "Appiah 1996, Race, Culture, Identity: Misunderstood Connections",
    },
})
