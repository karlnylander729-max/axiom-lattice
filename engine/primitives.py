"""The predicate inventory: every base word of vocabulary.PRIMITIVES is
either the source of a predicate or listed in NOT_PREDICATES with a reason.

The logic is single-sorted first-order logic over "things". Agents,
events, acts, propositions, worlds and times are all things. Unary
predicates in KINDS tell them apart (person(x), event(x), world(x), ...).

Design choices:
- Equality is built into the logic. "same", "identical", "identity",
  "differ" are not predicates.
- Modality is Kripke-style, inside the object language:
  world(w), accessible(w, v), holds_at(p, w), actual(w), exists_at(x, w).
  "possibly p" at w = some v with accessible(w, v) and holds_at(p, v);
  "necessarily p" = every such v. The words "possible", "necessary",
  "possibility" are therefore defined, not primitive.
- true(p) is truth simpliciter: holds_at(p, w) for the actual world w.
- free(x): agent x is free (the gloss "able to act of one's own will"
  is about the agent). wills(x, a): agent x wills act a; its source
  word is "volition" (the faculty sense; "will" itself is the auxiliary).
- ought(x, a): agent x ought to do act a. It pairs with able(x, a)
  (ought-implies-can) and does(x, a). "It ought to be that p" is not
  primitive; build it from good/better over worlds if needed.
- right(a), wrong(a), permissible(a) take acts.

Function terms (FUNCTIONS) are uninterpreted and single-sorted: their
values are things. The set is kept small: each one is there because an
atlas atom needs a term for one thing. The that_* functions name the
proposition that a relation holds, so it can hold at a world:
holds_at(that_knows(we, p), w) says that we know p at w. Each has a
meaning postulate (in the defs_* module that uses it): it is true
exactly when its predicate holds.

Each line of _TABLE reads: name arity word[,word...] | template.
The first word is the source word (its gloss is the predicate's gloss);
the others are inflections or synonyms in the same sense.

Run: uv run python -c "import engine.primitives as p; print(p.problems() or 'ok', len(p.PREDICATES))"
"""
import re
import string

import vocabulary

_TABLE = """
able 2 able,ability,power | {0} is able to do {1}
abstract 1 abstract | {0} is abstract
accept 2 accept,acceptance | {0} accepts {1}
access 2 access | {0} has access to {1}
achievement 1 achievement | {0} is an achievement
act 1 act | {0} is an act
does 2 act,done,commit,carry | {0} does {1}
activity 1 activity | {0} is an activity
actual 1 actual | {0} is actual
add 3 add | {0} adds {1} to {2}
admire 2 admire,admiration | {0} admires {1}
adult 1 adult | {0} is an adult
aesthetic 1 aesthetic | {0} is aesthetic
affect 2 affect | {0} affects {1}
agent 1 agent | {0} is an agent
agree 2 agree | {0} agrees with {1}
agreement 1 agreement | {0} is an agreement
aim 2 aim,goal | {0} aims at {1}
alive 1 alive,live | {0} is alive
option 2 option,alternative | {0} is an option for {1}
analyse 2 analyse | {0} analyses {1}
ancestor 2 ancestry | {0} is an ancestor of {1}
animal 1 animal | {0} is an animal
answer 2 answer | {0} answers {1}
appears 2 appear,look,seem | it appears to {0} that {1}
applies 2 apply | {0} applies to {1}
arises 1 arise | {0} arises
arrives 1 arrive | {0} arrives
argument 1 argument | {0} is an argument
art 1 art | {0} is a work of art
ascribes 3 ascribe | {0} ascribes {1} to {2}
asserts 2 assert | {0} asserts {1}
assesses 2 assess | {0} assesses {1}
assigns 3 assign | {0} assigns {1} to {2}
associates 3 associate | {0} associates {1} with {2}
assumes 2 assume | {0} assumes {1}
attached 2 attachment | {0} is attached to {1}
attends 2 attend,attention | {0} attends to {1}
attitude 1 attitude | {0} is an attitude
author 2 author | {0} is the author of {1}
available 2 available | {0} is available to {1}
axiom 1 axiom | {0} is an axiom
backup 2 backup | {0} is a backup for {1}
bad 1 bad | {0} is bad
ball 1 ball | {0} is a ball
bank 1 bank | {0} is a bank
barn 1 barn | {0} is a barn
basic 1 basic,fundamental | {0} is basic
battle 1 battle | {0} is a battle
beats 2 beat | {0} beats {1}
behaviour 2 behaviour,behave | {0} is the behaviour of {1}
believes 2 believe,belief | {0} believes {1}
benefits 2 benefit | {0} benefits {1}
better 2 better,greater | {0} is better than {1}
biological 1 biological | {0} is biological
birth 2 birth | {0} is the birth of {1}
blames 3 blame | {0} blames {1} for {2}
body 1 body | {0} is a body
duty 2 duty,obligation,bound | {0} has a duty to do {1}
boundary 1 boundary | {0} is a boundary
box 1 box | {0} is a box
brain 1 brain | {0} is a brain
bridge 1 bridge | {0} is a bridge
causes 2 cause,bring,brought,make,made,produce | {0} causes {1}
brute 1 brute | {0} is brute
builds 2 build,built | {0} builds {1}
buys 2 buy | {0} buys {1}
bystander 2 bystander | {0} is a bystander to {1}
describes 2 describe,description,call | {0} describes {1}
cares 2 care | {0} cares about {1}
carries 2 carrier | {0} carries {1}
case 1 case | {0} is a case
cat 1 cat | {0} is a cat
category 1 category | {0} is a category
cell 1 cell | {0} is a cell
chain 1 chain | {0} is a chain
chance 2 chance | the chance of {0} is {1}
changes 1 change | {0} changes
trait 2 trait,character | {0} is a trait of {1}
tests 2 test,check | {0} tests {1}
chemical 1 chemical | {0} is a chemical
child 1 child,children | {0} is a child
chooses 2 choose,choice,chose,chosen | {0} chooses {1}
circumstance 1 circumstance | {0} is a circumstance
citizen 2 citizen | {0} is a citizen of {1}
clairvoyant 1 clairvoyant | {0} is clairvoyant
clay 1 clay | {0} is clay
clear 1 clear | {0} is clear
climber 1 climber | {0} is a climber
close 2 close | {0} is close to {1}
coin 1 coin | {0} is a coin
group 1 group,collection | {0} is a group
colour 1 colour | {0} is a colour
connected 2 connect,connection,combine,plug | {0} is connected to {1}
commands 3 command | {0} commands {1} to do {2}
community 1 community | {0} is a community
competes 2 compete | {0} competes with {1}
complete 1 complete | {0} is complete
complies 2 comply | {0} complies with {1}
composes 2 compose,composition | {0} composes {1}
computer 1 computer | {0} is a computer
conception 2 conception,conceive | {0} is the conception of {1}
concept 1 concept | {0} is a concept
about 2 concern | {0} is about {1}
conclusion 2 conclusion | {0} is the conclusion of {1}
condition 2 condition | {0} is a condition for {1}
conditional 1 conditional | {0} is a conditional
credence 3 confidence | {0} has confidence {2} in {1}
conscious 1 conscious,consciousness | {0} is conscious
consequence 2 consequence,follow | {0} is a consequence of {1}
constitutes 2 constitute,constitutive | {0} constitutes {1}
constrains 2 constraint | {0} constrains {1}
consults 2 consult | {0} consults {1}
content 2 content | {0} is the content of {1}
context 2 context | {0} is the context of {1}
continent 1 continent | {0} is a continent
continual 1 continual | {0} is continual
persists 1 persist,continue,remain | {0} persists
continuous 2 continuous | {0} is continuous with {1}
contraception 1 contraception | {0} is contraception
contributes 2 contribute | {0} contributes to {1}
convention 1 convention | {0} is a convention
conveys 3 convey | {0} conveys {1} to {2}
copy 2 copy,duplicate | {0} is a copy of {1}
corresponds 2 correspond,match,fit | {0} corresponds to {1}
cortex 1 cortex | {0} is a cortex
cost 2 cost | {0} is a cost of {1}
reason 2 reason,count,favour | {0} is a reason for {1}
coupled 2 coupled | {0} is coupled with {1}
courage 1 courage | {0} has courage
court 1 court | {0} is a court
creates 2 create,creation | {0} creates {1}
creature 1 creature | {0} is a creature
crime 1 crime | {0} is a crime
culture 1 culture | {0} is a culture
cures 2 cure | {0} cures {1}
curves 1 curve | {0} curves
dairy 1 dairy | {0} is dairy
danger 2 danger | {0} is a danger to {1}
day 1 day | {0} is a day
dies 1 die,death | {0} dies
deceives 2 deceive | {0} deceives {1}
defines 2 define,definition | {0} defines {1}
demon 1 demon | {0} is a demon
denies 2 deny | {0} denies {1}
depends 2 depend,rely,rest | {0} depends on {1}
depicts 2 depict,picture | {0} depicts {1}
deprives 3 deprive | {0} deprives {1} of {2}
derives 2 derive,issue | {0} derives from {1}
deserves 2 deserve,desert | {0} deserves {1}
designs 2 design | {0} designs {1}
desires 2 desire | {0} desires {1}
destroys 2 destroy | {0} destroys {1}
deters 2 deter | {0} deters {1}
determinate 1 determinate | {0} is determinate
determines 2 determine,fix,guarantee | {0} determines {1}
dimension 1 dimension | {0} is a dimension
direct 1 direct | {0} is direct
disagrees 2 disagree,disagreement | {0} disagrees with {1}
disease 1 disease | {0} is a disease
disposition 2 disposition,disposed | {1} is a disposition of {0}
distribution 1 distribution | {0} is a distribution
division 1 division | {0} is a division
doubts 2 doubt | {0} doubts {1}
driver 1 driver | {0} is a driver
drops 2 drop | {0} drops {1}
before 2 earlier | {0} is earlier than {1}
earthquake 1 earthquake | {0} is an earthquake
eats 2 eat | {0} eats {1}
economic 1 economic | {0} is economic
economy 1 economy | {0} is an economy
education 1 education | {0} is education
egg 1 egg | {0} is an egg
electron 1 electron | {0} is an electron
embryo 1 embryo | {0} is an embryo
empirical 1 empirical | {0} is empirical
ends 1 end,stop | {0} ends
engages 2 engage,engagement | {0} engages {1}
entails 2 entail,entailment | {0} entails {1}
entry 1 entry | {0} is an entry
environment 2 environment | {0} is the environment of {1}
epistemic 1 epistemic | {0} is epistemic
equal 2 equal,equality | {0} is equal to {1}
erases 2 erase | {0} erases {1}
error 1 error | {0} is an error
event 1 event | {0} is an event
supports 2 support,evidence | {0} supports {1}
exact 1 exact,sharp | {0} is exact
excellent 1 excellent,great | {0} is excellent
exchanges 3 exchange,trade | {0} exchanges {1} for {2}
executes 2 execute | {0} executes {1}
exists_at 2 existence | {0} exists at {1}
expects 2 expect | {0} expects {1}
experience 2 experience | {0} is an experience of {1}
explains 2 explain,explanation | {0} explains {1}
explicit 1 explicit | {0} is explicit
expresses 2 express | {0} expresses {1}
expression 1 expression,term | {0} is an expression
external 1 external | {0} is external
fact 1 fact | {0} is a fact
fails 1 fail | {0} fails
fair 1 fair | {0} is fair
fake 1 fake | {0} is fake
family 1 family | {0} is a family
farm 1 farm | {0} is a farm
father 2 father | {0} is the father of {1}
helps 2 help,favourable | {0} helps {1}
fears 2 fear | {0} fears {1}
property 1 property,feature,quality | {0} is a property
feels 2 feel | {0} feels {1}
female 1 female | {0} is female
fetus 1 fetus | {0} is a fetus
fights 2 fight | {0} fights {1}
fills 2 fill | {0} fills {1}
learns 2 learn,find,tell,told | {0} learns {1}
finite 1 finite | {0} is finite
fish 1 fish | {0} is a fish
floats 1 float | {0} floats
forbids 2 forbid | {0} forbids {1}
force 1 force | {0} is a force
foreknows 2 foreknow | {0} foreknows {1}
form 2 form | {0} is the form of {1}
formal 1 formal | {0} is formal
free 1 free | {0} is free
friends 2 friendship | {0} is a friend of {1}
functional 1 functional | {0} is functional
gains 2 gain | {0} gains {1}
gender 2 gender | {0} is the gender of {1}
gene 1 gene | {0} is a gene
general 1 general | {0} is general
generation 1 generation | {0} is a generation
real 1 real,genuine | {0} is real
gift 1 gift | {0} is a gift
gives 3 give,transfer | {0} gives {1} to {2}
good 1 good | {0} is good
governs 2 govern | {0} governs {1}
government 2 government | {0} is the government of {1}
grain 1 grain | {0} is a grain
grandfather 2 grandfather | {0} is a grandfather of {1}
green 1 green | {0} is green
guides 2 guide | {0} guides {1}
happens 1 happen | {0} happens
happy 1 happy | {0} is happy
hard 1 hard | {0} is hard
harms 2 harm | {0} harms {1}
heads 1 heads | {0} is heads
healthy 1 healthy,health | {0} is healthy
heap 1 heap | {0} is a heap
heart 1 heart | {0} is a heart
hemisphere 1 hemisphere | {0} is a hemisphere
higher_level 1 higher-level | {0} is higher-level
hill 1 hill | {0} is a hill
hires 2 hire | {0} hires {1}
history 2 history | {0} is the history of {1}
holds_at 2 hold | {0} holds at {1}
honest 1 honesty | {0} is honest
horn 2 horn | {0} is a horn of {1}
human 1 human | {0} is human
hypothesis 1 hypothesis,hypotheses | {0} is a hypothesis
idea 1 idea | {0} is an idea
image 1 image | {0} is an image
imagines 2 imagine | {0} imagines {1}
imprisonment 1 imprisonment | {0} is imprisonment
improves 2 improve | {0} improves {1}
income 2 income | {0} is income of {1}
indistinguishable 2 indistinguishable | {0} is indistinguishable from {1}
individual 1 individual,particular | {0} is an individual
infant 1 infant | {0} is an infant
infers 3 infer | {0} infers {1} from {2}
inference 1 inference | {0} is an inference
information 1 information | {0} is information
inherits 3 inherit | {0} inherits {1} from {2}
injury 1 injury | {0} is an injury
innate 1 innate | {0} is innate
inner 1 inner | {0} is inner
innocent 1 innocent | {0} is innocent
inquiry 1 inquiry | {0} is an inquiry
insect 1 insect | {0} is an insect
instance 2 instance | {0} is an instance of {1}
intends 2 intend,intention | {0} intends {1}
interferes 2 interference | {0} interferes with {1}
internal 2 internal | {0} is inside {1}
interprets 2 interpretation | {0} is an interpretation of {1}
intrinsic 2 intrinsic | {0} is intrinsic to {1}
introspects 2 introspection | {0} introspects {1}
island 1 island | {0} is an island
travels 2 travel,journey | {0} travels to {1}
judges 2 judge,judgment | {0} judges {1}
just 1 justice | {0} is just
justifies 2 justify,justification | {0} justifies {1}
keeps 2 keep,kept | {0} keeps {1}
kidney 1 kidney | {0} is a kidney
kills 2 kill | {0} kills {1}
kind 1 kind,type | {0} is a kind
kindness 1 kindness | {0} has kindness
knows 2 know,knowledge,known | {0} knows {1}
labour 1 labour | {0} is labour
land 1 land | {0} is land
language 1 language | {0} is a language
large 1 large,largeness | {0} is large
larger 2 larger | {0} is larger than {1}
law 1 law | {0} is a law
legal 1 legal | {0} is legal
leaves 2 leave | {0} leaves {1}
legitimate 1 legitimate | {0} is legitimate
life 2 life,lives | {0} is the life of {1}
resembles 2 resemble,likeness,similar | {0} resembles {1}
linguistic 1 linguistic | {0} is linguistic
list 1 list | {0} is a list
literal 1 literal | {0} is literal
located 2 locate,location,occupy | {0} is located at {1}
loop 1 loop | {0} loops
loses 2 lose | {0} loses {1}
loves 2 love | {0} loves {1}
lowers 2 lower | {0} lowers {1}
lower_level 1 lower-level | {0} is lower-level
lucky 1 lucky,luck | {0} is lucky
machine 1 machine | {0} is a machine
male 1 male | {0} is male
man 1 man,men | {0} is a man
manipulates 2 manipulate | {0} manipulates {1}
mark 1 mark | {0} is a mark
market 1 market | {0} is a market
masters 2 mastery | {0} has mastery of {1}
material 1 material | {0} is material
mathematical 1 mathematical | {0} is mathematical
matters 1 matter | {0} matters
maximizes 2 maximize | {0} maximizes {1}
means 2 mean,meaning | {0} means {1}
measures 2 measure,measurement | {0} measures {1}
meat 1 meat | {0} is meat
mechanical 1 mechanical | {0} is mechanical
mechanism 1 mechanism | {0} is a mechanism
meets 2 meet | {0} meets {1}
member 2 member | {0} is a member of {1}
remembers 2 memory,remember | {0} remembers {1}
mental 1 mental,psychological | {0} is mental
merit 2 merit | {0} is a merit of {1}
method 1 method | {0} is a method
mind 1 mind | {0} is a mind
accessible 2 modal | {1} is possible relative to {0}
month 1 month | {0} is a month
moral 1 moral,morality | {0} is moral
motivates 2 motivation | {0} motivates {1}
moves 2 move,push | {0} moves {1}
murder 1 murder | {0} is a murder
name_of 2 name | {0} is a name of {1}
nation 1 nation | {0} is a nation
natural 1 natural | {0} is natural
nature 2 nature | {0} is the nature of {1}
necessitates 2 necessitate | {0} necessitates {1}
needs 2 need | {0} needs {1}
neuron 1 neuron | {0} is a neuron
new 1 new | {0} is new
newborn 1 newborn | {0} is newborn
normative 1 normative | {0} is normative
notebook 1 notebook | {0} is a notebook
novel 1 novel | {0} is a novel
number 1 number | {0} is a number
obeys 2 obey | {0} obeys {1}
objective 1 objective | {0} is objective
observes 2 observe,observation | {0} observes {1}
obvious 1 obvious | {0} is obvious
offender 1 offender | {0} is an offender
open 1 open | {0} is open
opposite 2 opposite | {0} is the opposite of {1}
order 1 order,ordered | {0} is an order
ordinary 1 ordinary,typical | {0} is ordinary
organism 1 organism | {0} is an organism
organization 1 organization | {0} is an organization
original 1 original | {0} is original
ought 2 ought | {0} ought to do {1}
outcome 1 outcome | {0} is an outcome
output 2 output | {0} is an output of {1}
outweighs 2 outweigh | {0} outweighs {1}
overcomes 2 overcome | {0} overcomes {1}
overlaps 2 overlap | {0} overlaps {1}
owns 2 owner,possess | {0} owns {1}
pain 1 pain | {0} is a pain
painkiller 1 painkiller | {0} is a painkiller
paralysed 1 paralysed | {0} is paralysed
parent 2 parent | {0} is a parent of {1}
part_of 2 part | {0} is part of {1}
particle 1 particle | {0} is a particle
partner 2 partner | {0} is a partner of {1}
party 2 party | {0} is a party to {1}
passes 1 pass | {0} passes
path 1 path | {0} is a path
pattern 1 pattern | {0} is a pattern
pays 3 pay | {0} pays {1} for {2}
peer 2 peer | {0} is a peer of {1}
perceives 2 perceive,perception,see,seen | {0} perceives {1}
perfect 1 perfect | {0} is perfect
permissible 1 permissible | {0} is permissible
person 1 person,people | {0} is a person
personal 1 personal | {0} is personal
philosophical 1 philosophical | {0} is philosophical
physical 1 physical | {0} is physical
place 1 place,region | {0} is a place
plant 1 plant | {0} is a plant
plays 2 play,role,work | {0} plays a role in {1}
pleasant 1 pleasant | {0} is pleasant
pleasure 1 pleasure | {0} is a pleasure
point 1 point | {0} is a point
population 1 population | {0} is a population
position 1 position | {0} is a position
positive 1 positive | {0} is positive
practical 1 practical | {0} is practical
practice 1 practice | {0} is a practice
predicate 1 predicate | {0} is a predicate
predicts 2 predict,prediction | {0} predicts {1}
prefers 3 prefer | {0} prefers {1} to {2}
pregnant 1 pregnant,pregnancy | {0} is pregnant
premise 2 premise | {0} is a premise of {1}
prevents 2 prevent | {0} prevents {1}
principle 1 principle | {0} is a principle
privileged 1 privileged | {0} is privileged
probability 2 probability | the probability of {0} is {1}
problem 1 problem | {0} is a problem
procedure 1 procedure | {0} is a procedure
process 1 process | {0} is a process
program 1 program | {0} is a program
project 1 project | {0} is a project
promises 2 promise | {0} promises {1}
proves 2 prove,proof | {0} proves {1}
proposition 1 proposition | {0} is a proposition
public 1 public | {0} is public
punishes 3 punish,punishment | {0} punishes {1} for {2}
quantity 1 quantity | {0} is a quantity
queen 1 queen | {0} is a queen
question 1 question | {0} is a question
quotation 1 quotation | {0} is a quotation
race 2 race | {0} is the race of {1}
rape 1 rape | {0} is a rape
rational 1 rational | {0} is rational
realizes 2 realize | {0} realizes {1}
reasoning 1 reasoning | {0} is reasoning
recovers 1 recover | {0} recovers
red 1 red | {0} is red
reduces 2 reduce | {0} reduces to {1}
refers 2 refer,reference,referent | {0} refers to {1}
reflection 1 reflection | {0} is reflection
reform 1 reform | {0} is a reform
refrains 2 refrain | {0} refrains from {1}
rejects 2 reject | {0} rejects {1}
relation 1 relation | {0} is a relation
relationship 2 relationship | {0} has a relationship with {1}
relevant 2 relevant | {0} is relevant to {1}
reliable 1 reliable | {0} is reliable
relief 1 relief | {0} is relief
repeats 1 repeat | {0} repeats
replaces 2 replace | {0} replaces {1}
reports 2 report | {0} reports {1}
represents 2 represent,representation | {0} represents {1}
research 1 research | {0} is research
resists 2 resistance,resist | {0} resists {1}
undoes 2 undo | {0} undoes {1}
plan 2 plan | {0} is a plan of {1}
upbringing 2 upbringing | {0} is the upbringing of {1}
questions 2 question | {0} questions {1}
resource 1 resource | {0} is a resource
responds 2 respond | {0} responds to {1}
responsible 2 responsible,responsibility | {0} is responsible for {1}
returned 1 return | {0} is a return
reveals 2 reveal | {0} reveals {1}
revises 2 revise | {0} revises {1}
reward 1 reward | {0} is a reward
rich 1 rich | {0} is rich
richer 2 richer | {0} is richer than {1}
right 1 right | {0} is right
rise 1 rise | {0} is a rise
rolls 1 roll | {0} rolls
rose 1 rose | {0} is a rose
rotates 1 rotate | {0} rotates
rule 1 rule | {0} is a rule
runs 2 run | {0} runs {1}
sacrifices 2 sacrifice | {0} sacrifices {1}
safe 1 safe | {0} is safe
satisfied 1 satisfaction | {0} is satisfied
saves 2 save | {0} saves {1}
says 2 say | {0} says {1}
scans 2 scan | {0} scans {1}
scientific 1 scientific | {0} is scientific
scientist 1 scientist | {0} is a scientist
sea 1 sea | {0} is a sea
seeks 2 seek | {0} seeks {1}
sensation 1 sensation,sense | {0} is a sensation
sentence 1 sentence | {0} is a sentence
separates 2 separate | {0} separates {1}
serves 2 serve | {0} serves {1}
set 1 set | {0} is a set
sex 1 sex | {0} is sex
shape 2 shape | {0} is the shape of {1}
shares 3 share,shared | {0} shares {1} with {2}
shows 2 show | {0} shows {1}
sign 1 sign | {0} is a sign
significant 1 significant,significance | {0} is significant
simple 1 simple | {0} is simple
sincere 1 sincere | {0} is sincere
situation 1 situation | {0} is a situation
skill 2 skill,talent | {0} is a skill of {1}
asleep 1 sleep | {0} is asleep
wakes 1 wake,woken | {0} wakes
slow 1 slow | {0} is slow
smooth 1 smooth | {0} is smooth
snow 1 snow | {0} is snow
social 1 social | {0} is social
society 1 society | {0} is a society
sorts 2 sort | {0} sorts {1}
sound 1 sound | {0} is a sound
source 2 source | {0} is the source of {1}
speaks 2 speak,talk | {0} speaks {1}
species 1 species | {0} is a species
spreads 1 spread | {0} spreads
squashes 2 squash | {0} squashes {1}
stable 1 stable | {0} is stable
stage 2 stage | {0} is a stage of {1}
starts 1 start | {0} starts
state 1 state | {0} is a state
statement 1 statement | {0} is a statement
statistical 1 statistical | {0} is statistical
statue 1 statue | {0} is a statue
stone 1 stone | {0} is a stone
stores 2 store | {0} stores {1}
stranger 2 stranger | {0} is a stranger to {1}
structure 1 structure | {0} is a structure
subject 1 subject | {0} is a subject
subordinates 2 subordinate | {0} subordinates {1}
substance 1 substance | {0} is a substance
substantive 1 substantive | {0} is substantive
successful 1 successful | {0} is successful
sudden 1 sudden | {0} is sudden
suffers 1 suffer | {0} suffers
sufficient 2 sufficient,suffice | {0} is sufficient for {1}
suitable 2 suitable,suit | {0} is suitable for {1}
summarizes 2 summarize | {0} summarizes {1}
survives 2 survive,survival | {0} survives {1}
symbol 1 symbol | {0} is a symbol
system 1 system | {0} is a system
table 1 table | {0} is a table
tacit 1 tacit | {0} is tacit
tails 1 tails | {0} is tails
takes 3 take,taken | {0} takes {1} from {2}
tank 1 tank,vat | {0} is a tank
taste 1 taste | {0} has taste
teaches 2 taught,teach | {0} teaches {1}
teacher 1 teacher | {0} is a teacher
taxes 2 tax | {0} taxes {1}
theorem 1 theorem | {0} is a theorem
theorizes 1 theorize | {0} theorizes
theory 1 theory | {0} is a theory
thinks 1 think | {0} thinks
thought 1 thought | {0} is a thought
threat 1 threat | {0} is a threat
threshold 1 threshold | {0} is a threshold
time 1 time | {0} is a time
tosses 2 toss | {0} tosses {1}
track 1 track | {0} is a track
tragedy 1 tragedy | {0} is a tragedy
training 1 training | {0} is training
transparent 1 transparent | {0} is transparent
transplants 3 transplant | {0} transplants {1} into {2}
treats 2 treat,treatment | {0} treats {1}
trivial 1 trivial | {0} is trivial
trolley 1 trolley | {0} is a trolley
trusts 2 trust | {0} trusts {1}
true 1 truth | {0} is true
tries 2 try | {0} tries to do {1}
turns 1 turn | {0} turns
twin_water 1 twin-water | {0} is twin-water
understands 2 understand | {0} understands {1}
unfolds 1 unfold | {0} unfolds
unicorn 1 unicorn | {0} is a unicorn
unnerves 2 unnerve | {0} unnerves {1}
uses 2 use,using | {0} uses {1}
value 1 value,valuable | {0} has value
vice 1 vice | {0} is a vice
victim 2 victim | {0} is a victim of {1}
view 1 view | {0} is a view
violates 2 violate,violation | {0} violates {1}
grounds 2 virtue | {1} holds in virtue of {0}
voluntary 1 voluntary | {0} is voluntary
wage 1 wage | {0} is a wage
water 1 water | {0} is water
weakness 1 weakness | {0} is a weakness
better_off 2 well-being | {0} is better off than {1}
white 1 white | {0} is white
whole 1 whole | {0} is a whole
wills 2 volition | {0} wills {1}
wise 1 wise | {0} is wise
woman 1 woman,women | {0} is a woman
wins 2 won,win | {0} wins {1}
word 1 word | {0} is a word
worker 1 worker | {0} is a worker
world 1 world | {0} is a world
worth 2 worth | {0} is worth {1}
wrong 1 wrong | {0} is wrong
young 1 young | {0} is young
allows 2 allow | {0} allows {1}
approves 2 approve | {0} approves of {1}
endorses 2 endorse | {0} endorses {1}
would_endorse_on_reflection 2 reflective | {0} would endorse {1} on reflection
concrete 1 concrete | {0} is concrete
extends 2 extend | {0} extends {1}
praises 3 praise | {0} praises {1} for {2}
reproduction 1 reproduction | {0} is reproduction
lump 1 lump | {0} is a lump
limited 1 limited | {0} is limited
cognitive 1 cognitive | {0} is cognitive
game 1 game | {0} is a game
mother 2 mother | {0} is the mother of {1}
grandmother 2 grandmother | {0} is a grandmother of {1}
offspring 2 offspring | {0} is an offspring of {1}
dead 1 dead | {0} is dead
negative 1 negative | {0} is negative
unpleasant 1 unpleasant | {0} is unpleasant
supernatural 1 supernatural | {0} is supernatural
disapproves 2 disapprove | {0} disapproves of {1}
guilty 1 guilty | {0} is guilty
effect_of 2 effect | {0} is an effect of {1}
leads 2 lead | {0} leads to {1}
includes 2 include | {0} includes {1}
belongs 2 belong | {0} belongs to {1}
later 2 later | {0} is later than {1}
worse 2 worse | {0} is worse than {1}
smaller 2 smaller | {0} is smaller than {1}
limits 2 limit | {0} limits {1}
liberty 2 liberty | {0} has liberty to do {1}
bans 2 ban | {0} bans {1}
speech 1 speech | {0} is speech
targets 2 target | {0} targets {1}
offends 2 offend,offence | {0} offends {1}
debate 1 debate | {0} is a debate
election 1 election | {0} is an election
risk 2 risk | {0} puts {1} at risk
removes 2 remove | {0} removes {1}
lawful 1 lawful | {0} is lawful
post 1 post | {0} is a post
website 1 website | {0} is a website
demeans 2 demean | {0} demeans {1}
hates 2 hatred | {0} hates {1}
faith 1 faith | {0} is a faith
sexuality 2 sexuality | {0} is the sexuality of {1}
violence 1 violence | {0} is violence
video 1 video | {0} is a video
company 1 company | {0} is a company
private 1 private | {0} is private
goods 1 goods | {0} is goods
protects 3 protect | {0} protects {1} from {2}
stirs 3 stir | {0} stirs {1} in {2}
side 2 side | {0} is a side in {1}
reads 2 read | {0} reads {1}
asks 3 ask | {0} asks {1} for {2}
vulnerable 1 vulnerable | {0} is vulnerable
old 1 old | {0} is old
disabled 1 disabled | {0} is disabled
poor 1 poor | {0} is poor
pressure 2 pressure | {0} is under pressure to do {1}
doctor 1 doctor | {0} is a doctor
patient 2 patient | {0} is a patient of {1}
lets 2 let | {0} lets {1} happen
medicine 1 medicine | {0} is medicine
drug 1 drug | {0} is a drug
prescribes 3 prescribe | {0} prescribes {1} for {2}
money 1 money | {0} is money
practises 2 practise | {0} practises {1}
trained 1 trained | {0} is trained
cannabis 1 cannabis | {0} is cannabis
cocaine 1 cocaine | {0} is cocaine
heroin 1 heroin | {0} is heroin
addicted 2 addicted | {0} is addicted to {1}
drinks 2 drink | {0} drinks {1}
alcohol 1 alcohol | {0} is alcohol
craves 2 craving | {0} craves {1}
sells 3 sell | {0} sells {1} to {2}
penalty 1 penalty | {0} is a penalty
advantage 2 advantage | {0} is an advantage for {1}
born 2 born | {0} is born in {1}
country 1 country | {0} is a country
flees 2 flee | {0} flees {1}
foreigner 2 foreigner | {0} is a foreigner in {1}
freedom 2 freedom | {0} has freedom to do {1}
interest 2 interest | {0} is in the interest of {1}
joins 2 join | {0} joins {1}
lowest_paid 1 lowest-paid | {0} is among the lowest-paid
peaceful 1 peaceful | {0} is peaceful
refuses 2 refuse | {0} refuses {1}
border 2 border | {0} is a border of {1}
silences 2 silence | {0} silences {1}
unpopular 1 unpopular | {0} is unpopular
safeguard 2 safeguard | {0} is a safeguard against {1}
relieves 2 relieve | {0} relieves {1}
refugee 1 refugee | {0} is a refugee
war 1 war | {0} is a war
civilian 1 civilian | {0} is a civilian
attacker 1 attacker | {0} is an attacker
poverty 1 poverty | {0} is poverty
drowns 1 drown | {0} drowns
pond 1 pond | {0} is a pond
expensive 1 expensive | {0} is expensive
clothes 1 clothes | {0} is clothing
effective 1 effective | {0} is effective
aid 1 aid | {0} is aid
charity 1 charity | {0} is a charity
global 1 global | {0} is global
institution 1 institution | {0} is an institution
gun 1 gun | {0} is a gun
armed 1 armed | {0} is armed
tyrannical 1 tyrannical | {0} is tyrannical
licence 1 licence | {0} is a licence
applicant 1 applicant | {0} is an applicant
university 1 university | {0} is a university
admits 2 admission | {0} admits {1}
student 1 student | {0} is a student
workforce 1 workforce | {0} is a workforce
diverse 1 diverse | {0} is diverse
develops 2 develop | {0} develops {1}
opportunity 2 opportunity | {0} is an opportunity for {1}
foreign 1 foreign | {0} is foreign
imported 1 import | {0} is an import
industry 1 industry | {0} is an industry
competition 1 competition | {0} is a competition
rival 2 rival | {0} is a rival of {1}
seller 1 seller | {0} is a seller
job 1 job | {0} is a job
low_paid 1 low-paid | {0} is low-paid
earns 2 earn | {0} earns {1}
raises 3 raise | {0} raises {1} from {2}
lifts 3 lift | {0} lifts {1} out of {2}
politics 1 politics | {0} is politics
hides 2 hide | {0} hides {1}
grows 1 grow | {0} grows
strong 1 strong | {0} is strong
offers 3 offer | {0} offers {1} to {2}
food 1 food | {0} is food
housing 1 housing | {0} is housing
price 2 price | {0} is the price of {1}
emergency 1 emergency | {0} is an emergency
fuel 1 fuel | {0} is fuel
votes 2 vote | {0} votes in {1}
policy 1 policy | {0} is a policy
final 1 final | {0} is final
incompetent 1 incompetent | {0} is incompetent
dishonest 1 dishonest | {0} is dishonest
fines 2 fine | {0} fines {1}
educated 1 educated | {0} is educated
nuclear 1 nuclear | {0} is nuclear
school 1 school | {0} is a school
pupil 2 pupil | {0} is a pupil of {1}
fee 2 fee | {0} is a fee for {1}
spends 3 spend | {0} spends {1} on {2}
stays 2 stay | {0} stays in {1}
serious 1 serious | {0} is serious
church 1 church | {0} is a church
sacred 1 sacred | {0} is sacred
text 1 text | {0} is a text
ceremony 1 ceremony | {0} is a ceremony
recognizes 2 recognize | {0} recognizes {1}
lawmaker 1 lawmaker | {0} is a lawmaker
binds 2 bind | {0} binds {1}
funds 2 fund | {0} funds {1}
ready 2 ready | {0} is ready to do {1}
grants 2 grant | {0} grants {1}
account 2 account | {0} is an account of {1}
user 2 user | {0} is a user of {1}
online 1 online | {0} is online
phone 1 phone | {0} is a phone
setting 2 setting | {0} is a setting of {1}
teenager 1 teenager | {0} is a teenager
anxiety 1 anxiety | {0} has anxiety
depression 1 depression | {0} has depression
enforces 2 enforce | {0} enforces {1}
document 1 document | {0} is a document
face 2 face | {0} is the face of {1}
friend 2 friend | {0} is a friend of {1}
marries 2 marry | {0} marries {1}
married 2 marriage | {0} is married to {1}
couple 1 couple | {0} is a couple
presses 3 press | {0} presses {1} to do {2}
fires 2 fire | {0} fires {1}
publisher 1 publisher | {0} is a publisher
listens 2 listen | {0} listens to {1}
heat 1 heat | {0} is heat
clothing 1 clothing | {0} is clothing
employer 2 employer | {0} is an employer of {1}
owes 3 owe | {0} owes {1} to {2}
charges 3 charge | {0} charges {1} to {2}
regular 1 regular | {0} is regular
payment 1 payment | {0} is a payment
shields 3 shield | {0} shields {1} from {2}
national 1 national | {0} is national
defence 1 defence | {0} is a defence
insurance 1 insurance | {0} is insurance
waits 2 wait | {0} waits for {1}
gas 1 gas | {0} is a gas
warms 2 warm | {0} warms {1}
traps 2 trap | {0} traps {1}
weather 1 weather | {0} is weather
cuts 2 cut | {0} cuts {1}
burns 2 burn | {0} burns {1}
coal 1 coal | {0} is coal
oil 1 oil | {0} is oil
adapts 1 adapt | {0} adapts
records 2 record | {0} records {1}
message 1 message | {0} is a message
collects 2 collect | {0} collects {1}
suspects 2 suspect | {0} suspects {1}
watches 2 watch | {0} watches {1}
misses 2 miss | {0} misses {1}
misuses 2 misuse | {0} misuses {1}
attack 1 attack | {0} is an attack
journalist 1 journalist | {0} is a journalist
protester 1 protester | {0} is a protester
opponent 2 opponent | {0} is an opponent of {1}
political 1 political | {0} is political
police 1 police | {0} is police
prison 1 prison | {0} is a prison
releases 2 release | {0} releases {1}
harsh 1 harsh | {0} is harsh
invests 3 invest | {0} invests {1} in {2}
firm 1 firm | {0} is a firm
service 1 service | {0} is a service
effort 2 effort | {0} is an effort of {1}
rent 3 rent | {0} is rent paid by {1} for {2}
home 2 home | {0} is a home of {1}
secure 1 secure | {0} is secure
affords 2 afford | {0} can afford {1}
city 1 city | {0} is a city
protests 2 protest | {0} protests against {1}
breaks 2 break | {0} breaks {1}
office 1 office | {0} is an office
damages 2 damage | {0} damages {1}
hurts 2 hurt | {0} hurts {1}
repairs 2 repair | {0} repairs {1}
leader 2 leader | {0} is a leader of {1}
voter 1 voter | {0} is a voter
dislikes 2 dislike | {0} dislikes {1}
declines 1 decline | {0} declines
secret 1 secret | {0} is secret
evades 2 evade | {0} evades {1}
shop 1 shop | {0} is a shop
window 1 window | {0} is a window
car 1 car | {0} is a car
bars 3 bar | {0} bars {1} from {2}
faces 2 face | {0} faces {1}
weakens 2 weaken | {0} weakens {1}
press 1 press | {0} is part of the press
candidate 2 candidate | {0} is a candidate for {1}
descendant 2 descendant | {0} is a descendant of {1}
enslaves 2 enslave | {0} enslaves {1}
president 2 president | {0} is the president of {1}
minister 1 minister | {0} is a minister
"""

_ADVERB = "adverb or degree word"
_DEFINED = "defined: "
_CONSTANT = "a name (constant), not a predicate"
_NUMERIC = "numeric (a value or function on quantities, not a predicate)"
_INDEXICAL = "indexical: a constant fixed by context"

NOT_PREDICATES = {
    "billion": _NUMERIC, "rate": _NUMERIC,
    "age": _NUMERIC, "sixteen": _NUMERIC, "thirteen": _NUMERIC, "fifteen": _NUMERIC,
    "heavy": "degree word: great in amount", "next": "ordering word: coming right after (use before)",
    # adverbs, degree words, idioms
    "almost": _ADVERB, "anew": _ADVERB, "automatically": _ADVERB, "barely": _ADVERB,
    "characteristically": _ADVERB, "highly": _ADVERB, "intrinsically": _ADVERB,
    "knowingly": _ADVERB, "mainly": _ADVERB, "overall": _ADVERB, "privately": _ADVERB,
    "seriously": _ADVERB, "simply": _ADVERB, "still": _ADVERB, "systematically": _ADVERB,
    "well": _ADVERB, "wholly": _ADVERB, "forever": "adverb: a quantifier over future times",
    "defense": "kind of argument (an argument for possibility): use argument",
    "deliberately": _ADVERB + " (on purpose: use intends)",
    "front": "idiom (in front of): use located", "far": "degree word: at a great distance",
    "nearby": "degree word: at a small distance", "low": "degree word: small in amount",
    "distance": _NUMERIC,
    "hand": "idiom (in private hands): use owns", "ownership": "defined: owns",
    "hour": _NUMERIC, "week": _NUMERIC, "year": _NUMERIC, "decade": _NUMERIC,
    "forty": _NUMERIC, "fifty": _NUMERIC, "again": _ADVERB, "decently": _ADVERB,
    "high": "degree word: great in amount", "abroad": "preposition-like: in another country (use located)",
    "within": "preposition-like", "whatever": "quantifier-like: any thing that",
    "whoever": "quantifier-like: any person who", "wherever": "quantifier-like: in any place where",
    "huge": "degree word: very large", "beyond": "preposition-like",
    "onto": "preposition-like", "regardless": "connective-like (without depending on)",
    "unless": "connective-like: if not", "further": "connective-like (additional)",
    "certain": "determiner-like (particular, specified)", "sole": "quantity word: only one",
    "single": "quantity word: exactly one", "way": "too general: a manner (use property)",
    "bottom": "idiom (at bottom)", "sake": "idiom (for the sake of): use aims or benefits",
    "stake": "idiom (at stake)", "stand": "idiom (stand back)",
    "go": "too vague (move or turn out)", "goes": "too vague (move or turn out)",
    "put": "too vague: causes, with located",
    "become": "temporal construction: not so earlier, so later",
    "come": "temporal construction: not so earlier, so later",
    "get": "temporal construction: not so earlier, so later",
    # logical or built in
    "identity": "equality is built into the logic",
    "differ": "logical: ≠", "conjunction": "logical connective ∧",
    "quantify": "logical: a quantifier",
    "thing": "the domain itself: every x is a thing",
    "object": "the domain itself: every x is a thing",
    "possibility": _DEFINED + "a world accessible from the actual one",
    "incompatible": _DEFINED + "cannot all hold (no accessible world where all hold)",
    "consistent": _DEFINED + "possibly all true",
    "conflict": _DEFINED + "cannot all hold",
    # converses are predicates with a meaning postulate (effect_of, leads, includes,
    # belongs, later, worse, smaller, offspring); "consist" has two senses
    "consist": "two senses: 'consist of' is the converse of composes; 'consist in' "
               "(to be nothing other than) is identity or reduces",
    # superlatives and other defined comparatives
    "best": _DEFINED + "better than all others", "greatest": _DEFINED + "better than all others",
    "worst": _DEFINED + "worse than all others", "smallest": _DEFINED + "smaller than all others",
    "maximal": _DEFINED + "nothing larger", "minimal": _DEFINED + "nothing smaller",
    "central": _DEFINED + "most important", "small": _DEFINED + "not large",
    # defined notions (negations and derived adjectives)
    "unable": _DEFINED + "not able", "unclear": _DEFINED + "not clear",
    "unjust": _DEFINED + "not just", "injustice": _DEFINED + "not just",
    "justly": _DEFINED + "just", "unreliable": _DEFINED + "not reliable",
    "unobservable": _DEFINED + "not possibly observed",
    "unobserved": _DEFINED + "not observed", "non-human": _DEFINED + "not human",
    "infinite": _DEFINED + "not finite", "subjective": _DEFINED + "not objective", "irreducible": _DEFINED + "does not reduce",
    "independent": _DEFINED + "does not depend", "distant": _DEFINED + "not close",
    "special": _DEFINED + "not ordinary", "refutable": _DEFINED + "possibly shown false",
    "knowable": _DEFINED + "possibly known", "knower": _DEFINED + "one who knows", "provable": _DEFINED + "possibly proved",
    "thinkable": _DEFINED + "possibly thought of",
    "acceptable": _DEFINED + "good enough to accept", "admirable": _DEFINED + "worth admiring",
    "desirable": _DEFINED + "worth desiring", "blameworthy": _DEFINED + "deserves blame",
    "meaningful": _DEFINED + "has meaning", "painful": _DEFINED + "causes pain",
    "principled": _DEFINED + "based on a principle", "attitudinal": _DEFINED + "is an attitude",
    "bodily": _DEFINED + "part of a body", "causal": _DEFINED + "about causes",
    "perceptual": _DEFINED + "by perceiving", "racial": _DEFINED + "about race",
    "proper": _DEFINED + "part but not the whole",
    "atheist": _DEFINED + "a person who believes there is no God",
    "creator": _DEFINED + "a being that creates", "predictor": _DEFINED + "one who predicts",
    "speaker": _DEFINED + "one who speaks", "thinker": _DEFINED + "a being that thinks",
    "traveller": _DEFINED + "one who travels", "fault": _DEFINED + "responsible for something bad",
    "insight": _DEFINED + "understands what something is",
    "deadly": _DEFINED + "able to kill (use kills)",
    "wrongdoing": _DEFINED + "doing what is wrong", "movement": _DEFINED + "a change of place",
    "difference": _DEFINED + "a property one has and the other lacks",
    "distinction": _DEFINED + "a marked difference",
    "past": _DEFINED + "the times before now", "future": _DEFINED + "the times after now",
    "early": _DEFINED + "near the start of a process", "reality": _DEFINED + "all real things",
    "common": _DEFINED + "shared by many or all",
    "lack": _DEFINED + "does not have (no part, property or possession)",
    # numeric
    "average": _NUMERIC, "degree": _NUMERIC, "dollar": _NUMERIC, "half": _NUMERIC,
    "height": _NUMERIC, "length": _NUMERIC, "million": _NUMERIC, "scale": _NUMERIC,
    "sum": _NUMERIC, "surplus": _NUMERIC, "thousand": _NUMERIC, "three": _NUMERIC,
    "total": _NUMERIC, "weight": _NUMERIC, "zero": _NUMERIC, "constant": _NUMERIC,
    "first": "ordinal (order position)", "second": "ordinal (order position)",
    "last": "ordinal (order position)", "third": _NUMERIC,
    # names and indexicals
    "arithmetic": _CONSTANT, "chess": _CONSTANT, "geometry": _CONSTANT, "gravity": _CONSTANT,
    "logic": _CONSTANT, "mathematics": _CONSTANT, "philosophy": _CONSTANT,
    "physics": _CONSTANT, "psychology": _CONSTANT, "science": _CONSTANT,
    "space": _CONSTANT, "toxicology": _CONSTANT, "universe": _CONSTANT,
    "veil": _CONSTANT + " (the veil of ignorance)",
    "tend": _ADVERB + " (likely in most cases)", "main": _DEFINED + "more important than the others",
    "internet": _CONSTANT, "air": _CONSTANT + " (the air around the earth)", "earth": _CONSTANT + " (the planet)",
    "longer": _NUMERIC + " (compares lengths of time)", "near": "degree word: at a small distance",
    "proportion": _NUMERIC,
    "intentionally": _ADVERB + " (use aims)", "lasting": _ADVERB + " (for a long time)",
    "now": _INDEXICAL, "present": _INDEXICAL, "tomorrow": _INDEXICAL, "yesterday": _INDEXICAL,
    "fewer": _NUMERIC + " (compares numbers)",
    "grave": "degree word: very serious", "seventy-five": _NUMERIC, "age": _NUMERIC + " (years lived)",
    "younger": _NUMERIC + " (compares ages)", "sooner": _NUMERIC + " (compares times)",
    "mere": _ADVERB + " (nothing more than)", "today": _INDEXICAL,
    "united": _CONSTANT + " (part of the name United States)", "prime": "idiom (prime minister): use minister",
}

KINDS = [
    "person", "agent", "event", "act", "proposition", "world", "time", "mind", "body",
    "property", "relation", "kind", "number", "set", "group", "place", "state", "process",
    "thought", "statement", "sentence", "word", "expression", "concept", "attitude", "idea",
    "organism", "animal", "human", "substance", "subject", "theory", "rule", "law",
]


def _parse(table):
    rows = []
    for line in table.strip().splitlines():
        head, template = (s.strip() for s in line.split("|"))
        name, arity, words = head.split()
        rows.append((name, int(arity), words.split(","), template))
    return rows


_ROWS = _parse(_TABLE)


def _gloss(word):
    return vocabulary.PRIMITIVES.get(word, "")


PREDICATES = {name: (arity, template, _gloss(words[0]), words[0])
              for name, arity, words, template in _ROWS}

# name -> (arity, template, gloss); see the module docstring.
FUNCTIONS = {
    "godel_sentence": (1, "the Gödel sentence of {0}",
                       "the sentence that says of itself that the formal system {0} "
                       "cannot prove it (Mc, Gs)"),
    "that_knows": (2, "the proposition that {0} knows {1}",
                   "lets 'we can know p' be knowing p at a possible world (Kk, Mc, Gs, Ud, Kb)"),
    "conjunction_of": (2, "the proposition that {0} and {1}",
                       "the conjunction of two propositions, so it can be known (Kb: Fitch)"),
    "nobody_knows": (1, "the proposition that no finite knower knows {0}",
                     "lets 'p, and no one knows p' be a proposition (Kb: Fitch)"),
    "that_believes": (2, "the proposition that {0} believes {1}",
                      "lets God's past belief be a fact that holds at worlds (Fk, Hb)"),
    "that_ought": (2, "the proposition that {0} ought to do {1}",
                   "the content of a moral judgment that one ought to act (Au)"),
    "that_deserves": (2, "the proposition that {0} deserves {1}",
                      "a desert fact, so its grounds can be stated (De)"),
    "that_judges": (2, "the proposition that {0} judges {1}",
                    "lets 'necessarily, whoever judges j is motivated' range over worlds (M)"),
    "that_motivates": (2, "the proposition that {0} motivates {1}",
                       "lets motivation hold at a world (M: internalism's necessity)"),
    "that_accept": (2, "the proposition that {0} accepts {1}",
                    "lets acceptance hold at a world (hypothetical consent: would accept)"),
}

# Every constant of the definitions, concepts and postulates → a short label for display.
CONSTANT_LABELS = {
    "acting": "acting (agency as such)", "admiration": "admiration",
    "aggregate_well_being": "the total well-being of all", "animal_suffering": "animal suffering",
    "aristotle_taught_alexander": "that Aristotle taught Alexander", "arithmetic": "arithmetic",
    "being_moral": "being moral", "being_true": "the property of being true",
    "biv": "that we are brains in vats", "buying": "buying (a kind of act)",
    "capital_punishment": "capital punishment", "capitalism": "capitalism",
    "causes_necessitate_effects": "that causes necessitate their effects",
    "ch": "the continuum hypothesis", "chess_program": "the chess program",
    "chooser": "the chooser in Newcomb's problem",
    "concept_of_fittingness": "the concept of fittingness",
    "concept_of_ought": "the concept of ought", "concept_of_reason": "the concept of a reason",
    "concept_of_value": "the concept of value", "eating": "eating (a kind of act)",
    "ending_gender_injustice": "ending gender injustice",
    "evidential_expected_value": "evidential expected value", "expected_wealth": "expected wealth",
    "externalism": "the thesis of content externalism",
    "first_trimester": "the first trimester of pregnancy", "folk_psychology": "folk psychology",
    "following_maximin": "following the maximin rule", "footbridge_push": "the footbridge push",
    "gender_terms": "gender terms", "geometry": "geometry", "god": "God",
    "good_life": "the good life", "hesperus_is_hesperus": "that Hesperus is Hesperus",
    "hesperus_is_phosphorus": "that Hesperus is Phosphorus",
    "induction": "induction (a kind of inference)",
    "infinitely_many_things_exist": "that infinitely many things exist",
    "intuition": "sensible intuition", "just_holding": "a just holding", "justice": "justice",
    "killing_driver": "the driver who kills a child", "know_word": "the word 'know'",
    "knowing": "knowing",
    "last_human_destroying_all_life": "the last human's act of destroying all remaining life",
    "legitimacy": "legitimate authority", "life_imprisonment": "life imprisonment",
    "logic": "logic", "loop_turn": "turning the trolley in the loop case",
    "lucky_driver": "the driver who by luck kills no one", "manhood": "manhood",
    "mathematics": "mathematics", "meat_free_diet": "a meat-free diet", "morality": "morality",
    "natural_selection": "natural selection", "not_biv": "that we are not brains in vats",
    "not_plugging_in": "not plugging into the experience machine",
    "now": "now (the present time)", "one_box": "taking one box", "otto": "Otto",
    "ottos_notebook": "Otto's notebook", "our_future": "a future like ours",
    "peer_disagreement": "peer disagreement", "perceived_ancestry": "perceived ancestry",
    "perceived_female_sex": "perceived female sex", "perceived_male_sex": "perceived male sex",
    "philosophy": "philosophy", "picture_theory": "the picture theory of meaning",
    "predictor": "the predictor in Newcomb's problem",
    "predictor_is_reliable": "that the predictor is reliable",
    "present_gender_categories": "gender categories as now used",
    "present_racial_categories": "racial categories as now used",
    "quantum_mechanics": "quantum mechanics",
    "queen_out_early": "that it ought to move its queen out early",
    "racial_essentialism": "the belief that racial essences exist",
    "racial_injustice": "racial injustice",
    "set_of_reals": "the concept of a set of real numbers", "sleeping_beauty": "Sleeping Beauty",
    "snow_is_white": "that snow is white", "socialism": "socialism", "space": "space",
    "switch_turn": "turning the trolley in the switch case", "that_god_exists": "that God exists",
    "the_actual_world": "the actual world", "the_coin": "the coin", "the_past": "the past",
    "the_replica": "the replica", "the_scanned": "the scanned person",
    "the_squashing": "the squashing of the clay into a ball",
    "the_traveller": "the time traveller", "there_is_no_god": "that there is no God",
    "things_in_themselves_cause_our_sensations": "that things in themselves cause our sensations",
    "this_universe": "this universe", "time_order": "time", "trolley_case": "the trolley case",
    "turning_onto_self": "turning the trolley onto oneself", "two_box": "taking both boxes",
    "untruth": "the property of being untrue", "veil": "the veil of ignorance",
    "water_exists": "that water exists",
    "water_thoughts_need_water": "that if we have thoughts about water, water exists",
    "wave_function": "the wave function", "we": "we", "womanhood": "womanhood",
}

# Every source word (inflections and synonyms too) → the predicate names it gives.
WORD_TO_PREDICATES = {}
for _name, _arity, _words, _template in _ROWS:
    for _w in _words:
        WORD_TO_PREDICATES.setdefault(_w, []).append(_name)

LOADED_PREDICATES = sorted(
    name for name, _, words, _ in _ROWS if any(w in vocabulary.LOADED for w in words))


def _slots(template):
    return {int(f) for _, f, _, _ in string.Formatter().parse(template) if f is not None}


def _coverage_problems():
    out = []
    for word in vocabulary.PRIMITIVES:
        if word not in WORD_TO_PREDICATES and word not in NOT_PREDICATES:
            out.append(f"word not covered: {word}")
        if word in WORD_TO_PREDICATES and word in NOT_PREDICATES:
            out.append(f"word both predicate and not: {word}")
    for word in NOT_PREDICATES:
        if word not in vocabulary.PRIMITIVES:
            out.append(f"NOT_PREDICATES word not in PRIMITIVES: {word}")
    for word in WORD_TO_PREDICATES:
        if word not in vocabulary.PRIMITIVES:
            out.append(f"source word not in PRIMITIVES: {word}")
    return out


def _row_problems():
    out, seen = [], set()
    for name, arity, words, template in _ROWS:
        if name in seen:
            out.append(f"duplicate predicate name: {name}")
        seen.add(name)
        if not re.fullmatch(r"[a-z][a-z0-9_]*", name):
            out.append(f"name not snake_case: {name}")
        if not 0 <= arity <= 3:
            out.append(f"arity out of range: {name}")
        if _slots(template) != set(range(arity)):
            out.append(f"template slots do not match arity {arity}: {name}")
        if not _gloss(words[0]):
            out.append(f"no gloss: {name}")
    return out


def _function_problems():
    out = []
    for name, (arity, template, gloss) in FUNCTIONS.items():
        if not re.fullmatch(r"[a-z][a-z0-9_]*", name) or name in PREDICATES:
            out.append(f"function name not snake_case or taken by a predicate: {name}")
        if not 1 <= arity <= 3 or _slots(template) != set(range(arity)) or not gloss:
            out.append(f"function arity, template or gloss wrong: {name}")
        base = name.removeprefix("that_")
        if base != name and PREDICATES.get(base, (None,))[0] != arity:
            out.append(f"{name} has no predicate {base} of arity {arity}")
    return out


def problems():
    """Coverage and consistency problems; an empty list means the inventory is sound."""
    out = _coverage_problems() + _row_problems() + _function_problems()
    for name in KINDS:
        if name not in PREDICATES or PREDICATES[name][0] != 1:
            out.append(f"kind is not a unary predicate: {name}")
    for name in ("free", "wills", "causes", "knows", "believes", "true", "good", "right",
                 "wrong", "ought", "act", "agent", "chooses", "mind", "mental", "physical",
                 "part_of", "whole", "world", "accessible", "holds_at"):
        if name not in PREDICATES:
            out.append(f"core predicate missing: {name}")
    return out
