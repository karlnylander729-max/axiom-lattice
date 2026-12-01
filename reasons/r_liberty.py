"""Reasons for and against the claims of the everyday liberty debates: free speech, assisted dying, drug laws, immigration."""

REASONS = {}

STROSSEN = "Strossen 2018, HATE: Why We Should Resist It with Free Speech, Not Censorship"
WALDRON = "Waldron 2012, The Harm in Hate Speech"
MILL = "Mill 1859, On Liberty"
OCONNOR = "O'Connor & Weatherall 2019, The Misinformation Age: How False Beliefs Spread"
KLONICK = "Klonick 2018, The New Governors: The People, Rules, and Processes Governing Online Speech"
GILLESPIE = ("Gillespie 2018, Custodians of the Internet: Platforms, Content Moderation, and the "
             "Hidden Decisions That Shape Social Media")

# Free speech (free_speech)
REASONS.update({
    "BANHATE": {
        "for": "Many democracies, such as Germany, Canada and the UK, ban hate speech. Such laws protect groups that face discrimination and keep public life open to them. A society that tolerates the intolerant without any limit may lose its tolerance (the paradox of tolerance).",
        "against": "Threats and calls to violence are already against the law everywhere. A further ban adds little protection, and it takes from everyone the freedom to hear views and judge them for themselves.",
        "read": f"{WALDRON}; {STROSSEN}; Popper 1945, The Open Society and Its Enemies",
    },
    "HATEHARMS": {
        "for": "Hate speech tells members of a group that they are not equal members of society. It can cause fear and stress, and it makes discrimination and violence against them more likely.",
        "against": "Any further harm passes through the free choices of those who hear it. Speech that threatens no one and urges no violence hurts feelings, but it does not injure.",
        "read": "Matsuda 1989, Public Response to Racist Speech: Considering the Victim's Story; Delgado 1982, Words That Wound: A Tort Action for Racial Insults, Epithets, and Name-Calling",
    },
    "OFFENCEONLY": {
        "for": "Words alone, short of threats and calls to violence, leave the hearer's body, property and rights as they were. Being upset by a view is not being harmed by it.",
        "against": "A steady stream of hateful speech can lower a group's standing and lead others to treat its members worse. That is a harm, not only hurt feelings.",
        "read": f"Feinberg 1985, Offense to Others; {WALDRON}",
    },
    "HARMPRINCIPLE": {
        "for": "Adults are the best judges of their own lives. If the government may also limit liberty to protect people from themselves, or to stop what offends, almost any limit can be justified.",
        "against": "Most societies also limit some acts that harm only the agent, such as riding without a seat belt, or that only offend, such as public nudity. A test of harm to others alone seems too narrow.",
        "read": f"{MILL}; Feinberg 1984, Harm to Others",
    },
    "HARMONLY": {
        "for": "This is what the harm principle says about hate speech. If the only ground for a ban is harm to others, speech that harms no one may not be banned.",
        "against": "Hate speech may harm people other than those it targets: society as a whole loses the assurance that all are equal members. Then a ban could pass the harm test.",
        "read": f"{MILL}; {WALDRON}",
    },
    "MARKETPLACE": {
        "for": "When views meet objections, errors come to light. A view kept from challenge, even a true one, is held as a prejudice. Only open debate lets a society correct its errors.",
        "against": "False claims often spread further and faster than their corrections, above all online. Debate is no fair contest when some voices are far louder than others.",
        "read": f"{MILL}; Vosoughi, Roy & Aral 2018, The Spread of True and False News Online; {OCONNOR}",
    },
    "MOREHATE": {
        "for": "If hateful views are false, open debate will defeat them. Bans make their holders look like martyrs and push them out of sight, where no one can answer them.",
        "against": "Hate speech harms those it targets whether or not someone answers it. It can also silence them, so the debate that should answer it never happens.",
        "read": f"Brandeis 1927, Whitney v. California (concurring opinion); {STROSSEN}; Langton 1993, Speech Acts and Unspeakable Acts",
    },
    "MISUSE": {
        "for": "Hate speech has no sharp edges, so officials must judge where it starts. Laws against it have been used against minorities and dissenters, and fear of a vague law makes people hold back lawful views (the chilling effect).",
        "against": "A law can define hate speech narrowly and leave each case to independent courts. In Germany, Canada and the UK, such laws have not ended open political debate.",
        "read": f"{STROSSEN}; Schauer 1982, Free Speech: A Philosophical Enquiry; {WALDRON}",
    },
    "MISUSEBAN": {
        "for": "A power that will be turned against lawful speech costs more than the hate speech it stops. It is safer to leave hateful views to open debate than to give officials a tool against dissent.",
        "against": "Any law can be misused, from fraud laws to libel laws. The answer is to write and apply the law with care, not to leave the targets of hate speech without protection.",
        "read": f"{STROSSEN}; {WALDRON}",
    },
    "PLATFORMRULES": {
        "for": "Platforms are private companies. Like a newspaper or a shop, they may choose what they host, and forcing them to carry views they reject limits their own freedom.",
        "against": "A few platforms host most online debate. When they remove lawful views, those views lose much of their audience, much as if the government had banned them.",
        "read": f"{KLONICK}; {GILLESPIE}",
    },
    "PUBLICSQUARE": {
        "for": "Billions of people get their news and argue about politics on a few platforms. Candidates, governments and newspapers all speak through them.",
        "against": "People still debate in newspapers, on television, on smaller websites and face to face. No single platform is the only way to reach the public.",
        "read": f"{GILLESPIE}; {KLONICK}",
    },
    "SQUARERULE": {
        "for": "Free speech matters because people need to hear and test all views. If a few companies control where that happens, their power over speech is like a government's.",
        "against": "Free speech is a right against the government. A private owner who sets rules for its own space violates no one's rights, however large it is.",
        "read": KLONICK,
    },
})

KEOWN = "Keown 2002, Euthanasia, Ethics and Public Policy: An Argument against Legalisation"
GORSUCH = "Gorsuch 2006, The Future of Assisted Suicide and Euthanasia"
BROCK = "Brock 1992, Voluntary Active Euthanasia"
RACHELS = "Rachels 1975, Active and Passive Euthanasia"
BATTIN = ("Battin et al. 2007, Legal Physician-Assisted Dying in Oregon and the Netherlands: Evidence "
          "Concerning the Impact on Patients in 'Vulnerable' Groups")
KASS = "Kass 1989, Neither for Love nor Money: Why Doctors Must Not Kill"

# Assisted dying (assisted_dying)
REASONS.update({
    "LEGALDYING": {
        "for": "A dying person in pain who asks for help to die is spared suffering they do not want. Where it is legal, as in Oregon since 1997, most who use it are dying of cancer and want control over the end.",
        "against": "Once the law allows it, some may choose death because they fear being a burden. Doctors' role is to heal, and patients must be able to trust that their doctor will never try to end their life.",
        "read": f"{BROCK}; {KEOWN}; {KASS}",
    },
    "OWNLIFE": {
        "for": "Choosing the time of one's own death is as self-regarding as a choice can be. If the government may not protect adults from themselves, it may not stop them from getting help to die.",
        "against": "The law also affects people who do not choose: those under pressure, and doctors and families. So the choice may not harm only the one who makes it.",
        "read": f"{MILL}; Dworkin et al. 1997, Assisted Suicide: The Philosophers' Brief",
    },
    "MERCY": {
        "for": "Some pain, breathlessness and distress resist the best palliative care. For such patients, care can only dull their awareness, not end their suffering.",
        "against": "Good palliative care can relieve almost all physical suffering, and in the rare hard cases a dying patient can be sedated. In Oregon, most who ask to die give loss of control, not pain, as their reason.",
        "read": f"{BROCK}; Rachels 1986, The End of Life: Euthanasia and Morality; {KEOWN}",
    },
    "MERCYLAW": {
        "for": "Making a dying person bear suffering that nothing else can relieve is cruel. If they ask for help to die, mercy speaks for a law that lets a doctor give it.",
        "against": "A law written for the rare patient whom no care can help would apply to many others as well. Better palliative care for all may do more good than a law for a few.",
        "read": f"Rachels 1986, The End of Life: Euthanasia and Morality; {GORSUCH}",
    },
    "PRESSURE": {
        "for": "Old, disabled or poor people may feel a burden to others, and a legal option to die can turn into an expectation. Safeguards rely on doctors, who cannot always tell pressure from free choice, and some laws were later widened to people who are not dying.",
        "against": "Safeguards such as repeated requests, waiting periods and two doctors screen each request. Studies of Oregon and the Netherlands found no higher use among the old, the poor, the disabled or other vulnerable groups.",
        "read": f"Kamisar 1958, Some Non-Religious Views against Proposed 'Mercy-Killing' Legislation; {BATTIN}",
    },
    "PRESSUREBAN": {
        "for": "A death caused by pressure can never be undone. Protecting those at risk can justify denying an option to those who would choose it freely.",
        "against": "The law already lets patients refuse treatment and food, choices that can also be made under pressure. A ban leaves those who freely ask with suffering they reject.",
        "read": f"{KEOWN}; {BATTIN}",
    },
    "SANCTITY": {
        "for": "A human life has a worth that does not depend on how well it goes. Ending an innocent life on purpose treats that worth as something that can be lost.",
        "against": "When a life holds only suffering that its owner rejects, ending it at their request respects the person rather than wronging them.",
        "read": f"{KEOWN}; Rachels 1986, The End of Life: Euthanasia and Morality",
    },
    "SANCTITYLAW": {
        "for": "The law exists to protect innocent life. A law that lets some lives be ended on purpose says that some lives are not worth protecting.",
        "against": "People disagree deeply about what gives life its worth. The government should not impose one answer on how each person's life ends.",
        "read": f"{GORSUCH}; Dworkin 1993, Life's Dominion: An Argument about Abortion, Euthanasia, and Individual Freedom",
    },
    "EQUIVALENCE": {
        "for": "Compare a man who drowns a child for money with one who watches the child drown for the same reason and does nothing. Neither seems better than the other.",
        "against": "When a patient is let die, the disease is the cause of death; when a patient is killed, the agent is. That difference seems to matter morally.",
        "read": f"{RACHELS}; Callahan 1992, When Self-Determination Runs Amok",
    },
    "ACTIVEPASSIVE": {
        "for": "Stopping treatment at a dying patient's request is accepted everywhere, and the patient dies in both cases. A quick death can be kinder than a slow one.",
        "against": "Stopping a burdensome treatment need not aim at death: the doctor may aim only to end the burden. Killing aims at death itself.",
        "read": f"{RACHELS}; Foot 1977, Euthanasia",
    },
    "EQUIVALENCEDDA": {
        "for": "If killing one person is no worse than letting one person die, then killing one is far less bad than letting five die. A duty not to kill cannot then outweigh saving five.",
        "against": "Killing and letting die may be alike in themselves, while duties not to harm are still stronger than duties to help for other reasons, such as respect for persons.",
        "read": f"{RACHELS}; Foot 1977, Euthanasia",
    },
})

HUSAK = "Husak 2002, Legalize This! The Case for Decriminalizing Drugs"
FEINBERG86 = "Feinberg 1986, Harm to Self"

# Drug laws (drug_laws)
REASONS.update({
    "PUNISHUSE": {
        "for": "Hard drugs can wreck health, families and work. The threat of punishment keeps many people, above all the young, from starting, and so keeps use and addiction lower.",
        "against": "Punishment adds prison and a criminal record to the harm of drug use. Where use is no longer punished, as in Portugal since 2001, use did not rise much and deaths fell.",
        "read": f"Wilson 1990, Against the Legalization of Drugs; Hughes & Stevens 2010, What Can We Learn from the Portuguese Decriminalization of Illicit Drugs?",
    },
    "MAINLYUSER": {
        "for": "Most people who use drugs harm no one else. Much of the harm to others, such as crime and violence, comes from the illegal market, not from the drug itself.",
        "against": "Heavy drug use often harms others: children of addicted parents, victims of crimes committed to pay for drugs, and those who pay for treatment.",
        "read": f"Husak 1992, Drugs and Rights; Wilson 1990, Against the Legalization of Drugs",
    },
    "DRUGLIBERTY": {
        "for": "This is what the harm principle says about drugs. If the only ground for punishment is harm to others, and drug use harms mainly the user, punishing the user protects no one else.",
        "against": "Small harms to others, added up over many users, such as costs to health care and to public order, may be enough to justify a law.",
        "read": f"{MILL}; Husak 1992, Drugs and Rights",
    },
    "ADDICTION": {
        "for": "Addictive drugs change the brain's reward system, so that the craving overrides what the person wants on reflection. Many addicted people try to stop and fail.",
        "against": "Most addicted people stop in the end, often without treatment, and they use less when the costs of using rise. That suggests addiction leaves room for choice.",
        "read": "Leshner 1997, Addiction Is a Brain Disease, and It Matters; Heyman 2009, Addiction: A Disorder of Choice",
    },
    "ADDICTIONBAN": {
        "for": "Liberty matters because it protects future choice. A law that keeps people from losing their freedom to addiction protects liberty rather than limiting it, as a ban on selling oneself into slavery does.",
        "against": "Most people who use drugs never become addicted. Punishing all users, to protect the few who would become addicted, limits many free choices for the sake of a few.",
        "read": f"{MILL}; {FEINBERG86}",
    },
    "PROHIBITIONCOSTS": {
        "for": "Drug laws send many users to prison and give them criminal records that close off jobs. Fear of arrest makes users hide, use alone and avoid help. Where use is no longer punished, as in Portugal, these harms fell without much more use.",
        "against": "Without punishment more people would use drugs, and more would become addicted. The harm of that extra use could be larger than the costs of enforcement. Also, violent black markets and impure drugs come from the ban on selling drugs, so ending punishment of users does not end them; only legal sale, as for cannabis in Canada since 2018, does that.",
        "read": f"{HUSAK}; Hughes & Stevens 2010, What Can We Learn from the Portuguese Decriminalization of Illicit Drugs?; Miron & Zwiebel 1995, The Economic Case against Drug Prohibition; Kleiman, Caulkins & Hawken 2011, Drugs and Drug Policy: What Everyone Needs to Know",
    },
    "COSTSLAW": {
        "for": "A law whose harms outweigh the harms it prevents fails by its own aim. The law should then stop punishing drug use and turn to treatment and harm reduction.",
        "against": "Some laws are right even when costly, because they express a society's values or protect the young. Costs alone may not decide the matter.",
        "read": HUSAK,
    },
    "ALCOHOLLEGAL": {
        "for": "Most adults drink alcohol without harm. When the USA banned alcohol from 1920 to 1933, drinking went on and organized crime grew.",
        "against": "Alcohol causes much disease, violence and death on the roads. Its legal status may be an accident of history rather than a sign that it is safe.",
        "read": f"Nutt, King & Phillips 2010, Drug Harms in the UK: A Multicriteria Decision Analysis; Miron & Zwiebel 1995, The Economic Case against Drug Prohibition",
    },
    "ALCOHOLPARITY": {
        "for": "Experts who scored drugs by harm to users and to others ranked alcohol as the most harmful overall, above heroin and cocaine. Like harms call for like laws.",
        "against": "Alcohol is woven into social life, and a ban on it failed. Not adding new legal drugs to an old one may still be sensible.",
        "read": "Nutt, King & Phillips 2010, Drug Harms in the UK: A Multicriteria Decision Analysis",
    },
    "OWNBODY": {
        "for": "If anything is one's own, it is one's own body. Owners may use what they own as they choose, even unwisely, so long as they do not harm others.",
        "against": "Even owners may be stopped from destroying what they own when that harms others or takes away their future freedom, as addiction can.",
        "read": "Szasz 1992, Our Right to Drugs: The Case for a Free Market; Husak 1992, Drugs and Rights",
    },
})

CARENS = "Carens 2013, The Ethics of Immigration"
MILLER16 = "Miller 2016, Strangers in Our Midst: The Political Philosophy of Immigration"
WELLMAN = "Wellman 2008, Immigration and Freedom of Association"

# Immigration and borders (immigration)
REASONS.update({
    "RIGHTTOEXCLUDE": {
        "for": "Every state controls its borders, and most citizens expect it to. A community that cannot choose its members cannot plan its schools, housing and welfare, or keep its shared life.",
        "against": "Refusing to let them in keeps peaceful people, by force, from work, family and safety that others enjoy by luck of birth. Such force needs a justification that the right to exclude does not give.",
        "read": f"{WELLMAN}; {CARENS}; Abizadeh 2008, Democratic Theory and Border Coercion: No Right to Unilaterally Control Your Own Borders",
    },
    "MOVEWITHIN": {
        "for": "People need to move to find work, join family, follow a faith or escape trouble. Human rights law protects free movement within one's own country.",
        "against": "Few deny this right. Some say it holds only because citizens share one political community, which is why it stops at the border.",
        "read": CARENS,
    },
    "CANTILEVER": {
        "for": "The reasons people have to move within a country, for work, love or safety, are just as strong across borders. A right that rests on those reasons should not stop at a line on the map.",
        "against": "Within a country, those who move join a community whose members already share laws and duties. Moving between countries changes who belongs to a self-governing people.",
        "read": f"{CARENS}; {MILLER16}",
    },
    "BIRTHLUCK": {
        "for": "No one chooses or earns the country they are born in. Yet birth in a rich country rather than a poor one shapes a person's chances more than almost anything they do.",
        "against": "The wealth of a rich country was built by the work and institutions of its people and their forebears. Those who inherit it may have a claim to it, even if they did not earn it.",
        "read": "Carens 1987, Aliens and Citizens: The Case for Open Borders; Shachar 2009, The Birthright Lottery: Citizenship and Global Inequality",
    },
    "BIRTHRIGHT": {
        "for": "Keeping poor foreigners out, so that citizens can keep advantages none of them earned, is like a feudal privilege of birth. Undeserved advantages cannot justify using force on others.",
        "against": "Many undeserved advantages, such as a loving family or a talent, may still be kept. Being undeserved does not make an advantage unjust to keep.",
        "read": "Carens 1987, Aliens and Citizens: The Case for Open Borders; Nozick 1974, Anarchy, State, and Utopia",
    },
    "SELFDETERMINATION": {
        "for": "A self-governing people shapes its own laws, language and public culture. Deciding who joins is part of that, as a club or a family chooses its members.",
        "against": "A country is not a club: it rules over people, including those it keeps out. Its culture is also always changing, with or without immigrants.",
        "read": f"Walzer 1983, Spheres of Justice; {WELLMAN}; {MILLER16}",
    },
    "SELFDETEXCLUDE": {
        "for": "A right to choose who joins is a right to say no. Without the power to refuse to let people in, a people cannot choose its members.",
        "against": "Choosing who becomes a citizen is different from refusing to let in visitors and workers. A people can keep control of citizenship while letting people in.",
        "read": WELLMAN,
    },
    "CITIZENSFIRST": {
        "for": "Fellow citizens share a common life, pay for each other's schools and pensions, and give the state its authority. Like a family, they may care for each other first.",
        "against": "Every person's interests count equally. A border does not make a poor foreigner's need matter less than a citizen's wish for a higher wage.",
        "read": "Miller 1995, On Nationality; Goodin 1988, What Is So Special about Our Fellow Countrymen?",
    },
    "WAGES": {
        "for": "More workers competing for low-skilled jobs push down the wages of the citizens who do those jobs. Rapid arrivals also raise rents and crowd schools and clinics in the places where the poorest citizens live.",
        "against": "Most studies find small or no effects on wages, since immigrants also spend money, start firms and fill jobs that create others. Immigrants pay taxes that fund public services, and many work in them. A sudden arrival of workers in Miami in 1980 left local wages largely unchanged.",
        "read": "Borjas 2016, We Wanted Workers: Unraveling the Immigration Narrative; Card 1990, The Impact of the Mariel Boatlift on the Miami Labor Market; Saiz 2007, Immigration and Housing Rents in American Cities",
    },
    "WAGEBRIDGE": {
        "for": "If a country owes its poorest citizens special concern, it may not let in so many people that those citizens become worse off.",
        "against": "The losses to some citizens are small next to the gains to immigrants, who are often much poorer. Taxes, transfers and new housing can make up for the losses of the citizens who lose.",
        "read": "Macedo 2007, The Moral Dilemma of U.S. Immigration Policy: Open Borders versus Social Justice?",
    },
    "OWNLABOUR": {
        "for": "If citizens own their own labour and property, they may hire, house or trade with whom they choose. A border that stops a foreign worker also limits the citizen who wants to employ him.",
        "against": "Self-owners may still form a state that controls its territory together. On some views the citizens own the territory in common, so together they may refuse to let others in.",
        "read": "Kukathas 2021, Immigration and Freedom; Huemer 2010, Is There a Right to Immigrate?",
    },
})
