"""Reasons for and against the claims of the policy debates with disputed facts: universal
healthcare, climate policy, surveillance and privacy, policing and prisons. Where a claim is a
fact, the reasons give the evidence each side points to, not a verdict."""

REASONS = {}

# Universal healthcare (healthcare)
REASONS.update({
    "PUBLICHEALTH": {
        "for": "Illness strikes without regard to wealth, and no one can plan for a cancer or a car crash. Paying from taxes spreads the cost over everyone, so no one is ruined by being ill.",
        "against": "People differ in the care they want and the risks they take. A government that pays must also decide what care people get, and taxes high enough to pay for it take a large share of everyone's earnings.",
        "read": "Daniels 1985, Just Health Care; Williams 1962, The Idea of Equality",
    },
    "HEALTHRIGHT": {
        "for": "Without healthcare a person may die, suffer or lose the ability to work, however hard they try. A good this basic should not depend on what one can pay. The right is to a decent minimum, not to every treatment that could help: no society can pay for all of them.",
        "against": "A right to healthcare is a right to the work of doctors and nurses, and to the money of those who pay for it. No one has a right to the labour of others; healthcare is a service that people may buy or give.",
        "read": "Sade 1971, Medical Care as a Right: A Refutation; Buchanan 1984, The Right to a Decent Minimum of Health Care; Dworkin 2000, Sovereign Virtue",
    },
    "RIGHTTAXES": {
        "for": "A right that depends on buying insurance fails those who cannot afford it or are refused cover. Only payment from taxes makes sure that the right reaches everyone.",
        "against": "Several countries cover everyone by making people buy private insurance and paying for those who cannot. A right to healthcare says what everyone must get, not who must pay for it.",
        "read": "Buchanan 1984, The Right to a Decent Minimum of Health Care",
    },
    "FAIROPPORTUNITY": {
        "for": "Where one is born, and to whom, should not decide one's chances in life. A society is fair only if people with like talents and effort have like chances.",
        "against": "Justice is about not wronging people: not stealing, not cheating, not harming. Unequal chances that no one caused are bad luck, not injustice.",
        "read": "Rawls 1971, A Theory of Justice; Nozick 1974, Anarchy, State, and Utopia",
    },
    "OPPORTUNITYCARE": {
        "for": "Disease and disability shrink the range of lives a person can live, as poor schooling does. If justice protects the same chances for the same talents and effort, it must protect health too.",
        "against": "Fair chances may need schools and fair rules for jobs more than healthcare. Much healthcare, for example near the end of life, has little to do with chances in life.",
        "read": "Daniels 1985, Just Health Care",
    },
    "TAXCARE": {
        "for": "Taking part of what a person earns to pay for others' care makes them work part of their time for others, without their consent. Help for the sick is good, but it should be given freely.",
        "against": "Owning oneself does not mean owning everything one earns in a market that the law and other people make possible. Taxes for shared needs are part of the fair terms of living in a society.",
        "read": "Nozick 1974, Anarchy, State, and Utopia; Cohen 1995, Self-Ownership, Freedom, and Equality",
    },
    "PUBLICCHEAPER": {
        "for": "Rich countries where the government pays for everyone's healthcare spend much less per person than the United States, and their people live as long or longer. One payer can bargain prices down and spends less on paperwork.",
        "against": "Health depends on much more than healthcare: diet, guns, cars and poverty all differ between countries. Comparisons of whole countries do not show what a change of system would do in any one of them.",
        "read": "Papanicolas, Woskie & Jha 2018, Health Care Spending in the United States and Other High-Income Countries; Anderson, Reinhardt, Hussey & Petrosyan 2003, It's the Prices, Stupid: Why the United States Is So Different from Other Countries",
    },
    "CHEAPERDUTY": {
        "for": "A government ought not to waste its people's money. If one system gives the same health for less, choosing it is simply good government.",
        "against": "A lower total cost does not make it the government's duty to pay. Freedom to choose one's own insurance and care may be worth some extra cost.",
        "read": "Papanicolas, Woskie & Jha 2018, Health Care Spending in the United States and Other High-Income Countries",
    },
    "PUBLICWAITS": {
        "for": "Patients in some government-paid systems wait months for operations and to see specialists. Government payers also refuse some costly new drugs, and a large share of new drugs is first developed and sold where prices are free.",
        "against": "Many government-paid systems have short waits, and in market systems the uninsured often go without care. New drugs reach patients in most rich countries, and much of the research behind them is paid for by governments.",
        "read": "Cannon & Tanner 2007, Healthy Competition: What's Holding Back Health Care and How to Free It",
    },
    "WAITSDUTY": {
        "for": "A duty to pay for everyone's basic healthcare cannot hold if the system it brings makes the sick wait and keeps new drugs from them. People would be better served by markets, with help for those who cannot pay.",
        "against": "Every system rations healthcare somehow: by waiting or by price. Waiting longer is better than going without healthcare because one cannot pay.",
        "read": "Cannon & Tanner 2007, Healthy Competition: What's Holding Back Health Care and How to Free It",
    },
})

# Climate policy (climate)
REASONS.update({
    "CUTBY2050": {
        "for": "Warming goes on as long as emissions do, and much of the harm cannot be undone. Net zero carbon dioxide by about 2050 is what limiting warming to 1.5 degrees calls for; keeping it below two degrees calls for net zero by about 2070 (IPCC 2018).",
        "against": "Cutting so fast would raise energy prices and cost jobs now, hitting the poor hardest. Slower cuts, with new technology and adaptation, could avoid most of the harm at a much lower cost. Some who want quick cuts also deny that they must cost the present much: the cost can be passed to later, richer people by borrowing (Broome 2012).",
        "read": "IPCC 2018, Global Warming of 1.5°C: An IPCC Special Report; Stern 2007, The Economics of Climate Change: The Stern Review; Nordhaus 2008, A Question of Balance: Weighing the Options on Global Warming Policies; Broome 2012, Climate Matters: Ethics in a Warming World",
    },
    "NODISCOUNT": {
        "for": "A child born in 2100 will suffer as much from a flood as a child born today. Counting someone's well-being for less only because they live later is like counting it for less because they live far away.",
        "against": "People do in fact value the present more than the future, and interest rates show it. Using a lower rate than people themselves use would ask the present to save far more than anyone chooses to.",
        "read": "Ramsey 1928, A Mathematical Theory of Saving; Nordhaus 2007, A Review of the Stern Review on the Economics of Climate Change",
    },
    "GREATHARM": {
        "for": "Studies of heat, crops and growth find large losses from warming, and a real chance of disaster beyond any estimate. The Stern Review put the cost of holding greenhouse gases at 500 to 550 parts per million, a goal less strict than near zero by 2050, at about one per cent of world income a year (Stern 2007).",
        "against": "Many estimates of the harm from moderate warming are a few per cent of world income by 2100, and people will adapt as they always have. Quick cuts could cost more than the harm they avoid.",
        "read": "Stern 2007, The Economics of Climate Change: The Stern Review; Burke, Hsiang & Miguel 2015, Global Non-linear Effect of Temperature on Economic Production; Tol 2009, The Economic Effects of Climate Change; Weitzman 2009, On Modeling and Interpreting the Economics of Catastrophic Climate Change",
    },
    "FUTUREDUTY": {
        "for": "If later people count as much as we do and the harm to them is far greater, then making them bear it to spare ourselves a smaller cost is plainly unfair.",
        "against": "Duties to people who do not yet exist are weaker than duties to people alive now. Which people will exist depends on what we do, so slow cuts may leave no future person worse off than they would otherwise have been.",
        "read": "Gardiner 2011, A Perfect Moral Storm; Parfit 1984, Reasons and Persons",
    },
    "RICHERLATER": {
        "for": "World income per person has grown for two centuries, and forecasts show it growing much more by 2100 even after the harm from warming is subtracted.",
        "against": "Forecasts a century ahead are guesses. Warming may slow growth, the poorest countries may not grow much, and a disaster could leave people poorer.",
        "read": "Schelling 1995, Intergenerational Discounting; Burke, Hsiang & Miguel 2015, Global Non-linear Effect of Temperature on Economic Production",
    },
    "ABILITYTOPAY": {
        "for": "A shared problem must be paid for by someone, and a cost is easier to bear for those who have more. Asking the poor to pay the same as the rich would take from them what they need to live.",
        "against": "Who caused a problem, and who gains from it, matter for who should pay. Ability to pay alone would make the rich pay for problems they had no part in.",
        "read": "Shue 1999, Global Environment and International Inequality; Caney 2010, Climate Change and the Duties of the Advantaged",
    },
    "RICHERPAY": {
        "for": "If people in 2100 will be much richer, a large cost now asks poorer people to help richer ones. By the rule that those most able should pay, more of the cost should fall later.",
        "against": "Future wealth cannot undo harm that only cuts now can prevent: emissions stay in the air for centuries. The poorest people later may also not share in the general rise in wealth.",
        "read": "Schelling 1995, Intergenerational Discounting; Broome 2012, Climate Matters: Ethics in a Warming World",
    },
    "EACHOWN": {
        "for": "Poor and middle-income countries now emit most of the world's greenhouse gas each year. A fair deal asks each country to cut its own emissions, not to send money abroad.",
        "against": "Rich countries grew rich by burning fuel for two centuries and are best able to pay. Asking poor countries to bear the same cost would keep their people poor.",
        "read": "Posner & Weisbach 2010, Climate Change Justice",
    },
    "POLLUTERPAYS": {
        "for": "Whoever makes a mess should clean it up. This is the rule for factories that pollute rivers, and the same rule applies to emissions.",
        "against": "Emissions come from billions of ordinary acts, such as heating a home, none of which harms anyone alone. Charging each person for the harm of all emissions is not like charging a factory.",
        "read": "Shue 1999, Global Environment and International Inequality; Caney 2005, Cosmopolitan Justice, Responsibility, and Global Climate Change",
    },
    "PASTEMISSIONS": {
        "for": "Records of fuel use since 1850 show that the countries of Europe and North America, with Japan and Australia, emitted most of the carbon dioxide from burning fuel.",
        "against": "Counting land cleared for farming, and the fast growth of emissions in China and India, makes the share of today's rich countries smaller, and it falls each year.",
        "read": "Shue 1999, Global Environment and International Inequality",
    },
    "POLLUTERRICH": {
        "for": "If emitters ought to pay, and the rich countries emitted most, then they ought to pay most. Their wealth was built on the emissions that now harm others. Even if early emitters did not know the harm, those who still gain from past emissions may owe the cost (beneficiary pays: Page 2012).",
        "against": "Most past emissions were made before anyone knew they caused harm, and by people now dead. People alive now should not pay for what earlier generations could not have known.",
        "read": "Caney 2005, Cosmopolitan Justice, Responsibility, and Global Climate Change; Page 2012, Give It Up for Climate Change: A Defence of the Beneficiary Pays Principle",
    },
    "ABILITYRICH": {
        "for": "Rich countries are, by far, the most able to pay. If the cost of a shared problem falls on those most able, it falls mostly on them.",
        "against": "Many people in rich countries are poor, and many in poor countries are rich. Ability to pay speaks of people, not countries.",
        "read": "Caney 2010, Climate Change and the Duties of the Advantaged",
    },
})

# Surveillance and privacy (surveillance)
REASONS.update({
    "BULKRECORDS": {
        "for": "Terrorists hide among ordinary people, and no one knows in advance whom to watch. Keeping everyone's records lets officials trace a suspect's contacts once one is found.",
        "against": "Recording everyone treats every citizen as a suspect. It gives the government a power over people's lives that no free society should give it.",
        "read": "Posner & Vermeule 2007, Terror in the Balance: Security, Liberty, and the Courts; Solove 2011, Nothing to Hide: The False Tradeoff between Privacy and Security",
    },
    "PRIVACYRIGHT": {
        "for": "People need a private life, out of sight of the state, to think, talk freely and be themselves. Free societies have long required a good reason, approved by a judge, before officials may search a person.",
        "against": "Calls and messages pass through companies and networks that already keep records of them. What one shares with others in this way is not private in the old sense.",
        "read": "Warren & Brandeis 1890, The Right to Privacy; Brandeis 1928, Olmstead v. United States (dissenting opinion); Blackmun 1979, Smith v. Maryland (opinion of the Court)",
    },
    "PRIVACYBARS": {
        "for": "A right that gives way whenever officials say it is needed for security protects nothing. Rights exist to limit what governments may do even for good ends.",
        "against": "Rights are not absolute. A right to privacy may give way when many lives are at stake, as a right to move freely gives way in a quarantine.",
        "read": "Solove 2011, Nothing to Hide: The False Tradeoff between Privacy and Security",
    },
    "PREVENTSATTACKS": {
        "for": "Officials say that searching everyone's records has helped to find plots and contacts that watching known suspects alone would have missed.",
        "against": "Reviews of one large programme of this kind found no case in which it made the difference in stopping an attack; leads came from watching known suspects.",
        "read": "PCLOB 2014, Report on the Telephone Records Program Conducted under Section 215 of the USA PATRIOT Act (evidence against); Bergen, Sterman, Schneider & Cahall 2014, Do NSA's Bulk Surveillance Programs Stop Terrorists? (evidence against)",
    },
    "PREVENTPERMITS": {
        "for": "Saving lives from attack is one of a government's first duties. If collecting records saves many lives, the loss of privacy is a small price.",
        "against": "Many things that would prevent attacks, such as searching every home, are still wrong. That a policy prevents harm does not show that it is permissible.",
        "read": "Posner & Vermeule 2007, Terror in the Balance: Security, Liberty, and the Courts; Solove 2011, Nothing to Hide: The False Tradeoff between Privacy and Security",
    },
    "NOTHINGTOHIDE": {
        "for": "If you have nothing to hide, you have nothing to fear. Records of an honest person's life will never be used against them.",
        "against": "Privacy protects more than secrets: people speak and act differently when watched, and records joined together reveal a whole life. Even an honest person loses freedom by being recorded.",
        "read": "Solove 2007, 'I've Got Nothing to Hide' and Other Misunderstandings of Privacy",
    },
    "HIDENORIGHT": {
        "for": "A right protects something of value. If being recorded costs an honest person nothing, there is nothing for a right to privacy to protect.",
        "against": "A right can protect a person's control over their life even when no harm follows. Being watched without consent wrongs a person, whether or not it harms them.",
        "read": "Solove 2007, 'I've Got Nothing to Hide' and Other Misunderstandings of Privacy",
    },
    "MISUSERECORDS": {
        "for": "Governments have often used their powers of watching against critics, journalists and protest movements. Records kept today will be in the hands of whoever governs tomorrow.",
        "against": "Courts, laws and oversight bodies can limit who may see such records and for what. Misuse in the past led to rules that now prevent it.",
        "read": "Church Committee 1976, Intelligence Activities and the Rights of Americans",
    },
    "MISUSEWRONG": {
        "for": "If the records will in time harm innocent people, collecting them puts those people at risk for no fault of their own.",
        "against": "Almost any power can be misused. The risk of misuse calls for safeguards, not for giving up a tool that saves lives.",
        "read": "Church Committee 1976, Intelligence Activities and the Rights of Americans",
    },
})

# Policing and prisons (policing)
REASONS.update({
    "REHABILITATE": {
        "for": "Almost every prisoner is released one day. Prisons that teach skills and treat addiction send back people less likely to harm again, which protects everyone.",
        "against": "Prison is first a punishment for a wrong done. Making rehabilitation the main aim can mean harsher terms for those thought hard to change and lighter ones for serious crimes.",
        "read": "Cullen & Gilbert 1982, Reaffirming Rehabilitation; Duff 2001, Punishment, Communication, and Community",
    },
    "RETRIBUTION": {
        "for": "Those who do wrong deserve to suffer for it, in proportion to what they did. Punishing them gives them their due and treats them as responsible agents.",
        "against": "Making someone suffer only because they deserve it adds harm to the world without preventing any. Desert also depends on free will, which may be an illusion.",
        "read": "Moore 1997, Placing Blame; Kant 1797, The Metaphysics of Morals",
    },
    "RETRIBUTIONAIM": {
        "for": "If punishment is justified because the offender deserves it, the measure of a prison is whether it gives that punishment, not whether it changes the offender.",
        "against": "Deserved punishment can still aim to bring the offender to see the wrong and to change: penance is both deserved and reforming.",
        "read": "Duff 2001, Punishment, Communication, and Community",
    },
    "HARSHWORKS": {
        "for": "Large studies of prison programmes in the 1970s found little effect on reoffending. Harsh prisons deter some crime, and they keep offenders away from the public as rehabilitative prisons do.",
        "against": "Reviews of many studies find that education, work training and therapy lower reoffending, while harsher prison terms do not lower it and may raise it.",
        "read": "Martinson 1974, What Works? Questions and Answers about Prison Reform; Lipsey & Cullen 2007, The Effectiveness of Correctional Rehabilitation: A Review of Systematic Reviews; Nagin, Cullen & Jonson 2009, Imprisonment and Reoffending",
    },
    "DETERAIM": {
        "for": "If punishment is justified by what it prevents, prisons should aim at whatever prevents the most crime. If harsh prisons prevent as much, rehabilitation has no special claim.",
        "against": "Even when crime is equal, rehabilitation does less harm to prisoners and their families. A consequentialist counts that harm too.",
        "read": "Nagin 2013, Deterrence in the Twenty-First Century",
    },
    "DEFUND": {
        "for": "Police are sent to deal with mental illness, homelessness and addiction, which they are not trained for and where force can turn deadly. Black and poor people are stopped, arrested and killed by police far more often than others. That money would do more in services built for these needs.",
        "against": "When violence happens, people need someone who can come at once and stop it. The poor neighbourhoods with the most crime are the ones that lose most when police are cut.",
        "read": "Vitale 2017, The End of Policing; Sharkey 2018, Uneasy Peace",
    },
    "SERVICESPREVENT": {
        "for": "Programmes such as summer jobs for young people and local groups that clean up streets have lowered violence in careful studies, at low cost.",
        "against": "The evidence for social services is promising but small. No study has shown that moving money from police to such services lowers violent crime overall.",
        "read": "Heller 2014, Summer Jobs Reduce Violence among Disadvantaged Youth; Sharkey 2018, Uneasy Peace",
    },
    "SERVICESMOVE": {
        "for": "If the same money prevents more violent crime in social services, spending it on police means more victims than needed.",
        "against": "Police do more than prevent crime: they answer emergencies, find criminals and serve justice for victims. Comparing only crime prevented leaves these out.",
        "read": "Vitale 2017, The End of Policing",
    },
    "MOREPOLICE": {
        "for": "Studies of cities that hired more police find fewer murders and robberies afterwards.",
        "against": "Police mostly arrive after crimes have happened. Cities hire more police when crime rises, so simple comparisons cannot tell cause from effect. Studies built to separate the two find effects, mainly on murder and robbery. They say little about the harms of more stops and arrests, and the effect of moving money away from the police has not been tested.",
        "read": "Chalfin & McCrary 2018, Are U.S. Cities Underpoliced? Theory and Evidence; Vitale 2017, The End of Policing",
    },
    "POLICEKEEP": {
        "for": "If police lower violent crime, cutting them costs lives. Services should be added, not paid for by taking money from the police.",
        "against": "Police may lower crime and still do more harm, through force and wrongful arrests, than the same money would do elsewhere. More police also mean more stops and arrests for minor offences, which harm the same neighbourhoods.",
        "read": "Chalfin & McCrary 2018, Are U.S. Cities Underpoliced? Theory and Evidence",
    },
})
