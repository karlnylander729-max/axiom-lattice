// Sharing: one Send button per debate, thread links for group chats, the landing header of a
// thread link and the payoff on the result page.
//
// Link formats. Send links lead with the debate's preview page d/<id>.html (export.py writes it;
// chat apps read its title and summary). That page sends the browser on to index.html at once and
// keeps the hash.
//   d/<id>.html                                  the bare debate (#/debate/<id>)
//   d/<id>.html#t=<id>&p=<name>:<code>&p=…       a thread: the answers of up to THREAD_MAX people
//     to the debate, oldest first. <code>: the route code (crux.js encodeRoute) of the debate's
//     claims only. A name has no ':' (cleanName). An unnamed person's code ends in !<id>: the
//     random id of their browser (myThreadId), so they know their own entry in a later link.
//     Unnamed people show by a fixed label made from that id (unnamedLabel: «Blue otter»), the same
//     on every phone; entries of links from before the id take the label of their answer code.
//     A person's readings of contested words (contest.js readingCode) follow as !r<k>-<n>-<i>_…
//     (round 34); a link without them parses as before.
//     Each entry ends in !v<version> (round 37): six base-36 digits, the seconds since 2026-01-01 when
//     the person sent it (threadVersion). A stored entry gives way only to a newer one (newerEntry).
//     A link cut off in a chat loses its last entry (cutOff); links without versions still parse.
// Old links (#route=… of Share this view, #debate=…) keep working.

const THREAD_MAX = 12;
const SENT_NOTE = 'Copied. Paste it into a chat.';
const CUT_NOTE = 'This link looks cut off; stored answers kept.';

const cleanName = s => cleanText(String(s ?? '').replace(/:/g, ' '), NAME_MAX);
const sameName = (a, b) => a.toLowerCase() === b.toLowerCase();
const debateOf = id => ATLAS.debates.find(d => d.id === id) || null;

// The URL of debate id's preview page.
const stubUrl = id => new URL(`d/${id}.html`, document.baseURI).href;

// The answers of route r to debate d as a route code ('' without any).
function debateCode(r, d) {
  const own = new Set(d.claims);
  return encodeRoute(r).split('.').filter(e => own.has(e.split(':')[0])).join('.');
}

// Whether entry p is the same person as the new entry x (round 38: every entry carries the browser
// id, so an unnamed Send and a later named one are one person): the same browser id, or the same
// name (any case: one person on two browsers); unnamed entries without an id: identical answers.
const samePerson = (p, x) => p.id && p.id === x.id || !!(p.name && x.name && sameName(p.name, x.name))
  || !p.name && !x.name && !(p.id && x.id) && p.code === x.code;

// people with x added: x replaces the entry of the same person (samePerson; the newest answers win)
// and goes to the end; past THREAD_MAX the oldest drop out.
const addPerson = (people, x) => [...people.filter(p => !samePerson(p, x)), x].slice(-THREAD_MAX);

// people with x merged in: the newer of x and the same person's entries (newerEntry) takes the place
// of the first of them (round 38: x can join an unnamed entry and a named one); it keeps the newest
// name and the browser id. A new person goes to the end (round 33: an older link no longer moves
// people around). Past THREAD_MAX the oldest drop out.
function mergePerson(people, x) {
  const same = people.filter(p => samePerson(p, x));
  if (!same.length) return [...people, x].slice(-THREAD_MAX);
  const all = [...same, x], best = same.reduce((a, p) => newerEntry(p, a), x), id = best.id || all.find(p => p.id)?.id;
  const merged = { ...best, name: newestName(all) || best.name, ...id ? { id } : {} };
  return people.filter(p => !same.includes(p) || p === same[0]).map(p => p === same[0] ? merged : p);
}

// The name of the newest named entry of es (versionOf); '' when none has a name.
const newestName = es => es.filter(p => p.name).sort((a, b) => versionOf(a) - versionOf(b)).pop()?.name || '';

// ---- Versions (round 37: a cut-off or older link replaced 16 stored answers with 3) ----

const VERSION_START = Date.UTC(2026, 0, 1);

// The version of an entry sent now: the seconds since VERSION_START, six base-36 digits.
const threadVersion = () => Math.max(0, Math.floor((Date.now() - VERSION_START) / 1000)).toString(36).padStart(6, '0');

const versionOf = p => /^[a-z0-9]{6}$/.test(p.v || '') ? parseInt(p.v, 36) : -1;
const answersOf = p => p.code.split('.').filter(Boolean);

// Whether the answers of a are a strict subset of those of b.
function strictSubset(a, b) {
  const own = new Set(answersOf(b)), xs = answersOf(a);
  return xs.length < own.size && xs.every(e => own.has(e));
}

// Of stored entry p and incoming entry x of the same person: never fewer answers of the same kind
// (a strict subset); else the newer version (an entry with a version is newer than one without);
// on a tie, more answers; then x.
function newerEntry(p, x) {
  if (strictSubset(x, p)) return p;
  if (strictSubset(p, x)) return x;
  if (versionOf(x) !== versionOf(p)) return versionOf(x) > versionOf(p) ? x : p;
  return answersOf(p).length > answersOf(x).length ? p : x;
}

// The random id of this browser in thread links (localStorage.atlasThreadId), made on first use.
function myThreadId() {
  if (!/^[a-z0-9]{6}$/.test(localStorage.atlasThreadId || '')) localStorage.atlasThreadId = Math.random().toString(36).slice(2, 8).padEnd(6, '0');
  return localStorage.atlasThreadId;
}

// encodeURIComponent, with ':' and '+' left as they are (both are safe in a hash; shorter links).
const urlPart = s => encodeURIComponent(s).replace(/%3A/g, ':').replace(/%2B/g, '+');

function urlDecode(s) {
  try { return decodeURIComponent(s); } catch (e) { return ''; }
}

// One person's p= value: <name>:<code>[!<id>][!r<readings>][!O<debates>][!v<version>] (thread and
// party links; !O: the debates an invite's sender opened, party.js).
const entryPart = p => `${urlPart(p.name)}:${urlPart(p.code)}${p.id ? '!' + p.id : ''}${p.rd ? '!r' + p.rd : ''}${p.O ? '!O' + p.O : ''}${p.v ? '!v' + p.v : ''}`;

const threadHash = (id, people) => `#t=${id}` + people.map(p => `&p=${entryPart(p)}`).join('');

// The parts of one p= value (still URL-encoded): {name, raw (the route code), id, rd, O, v}; null without ':'.
// Readings always hold a '-' (a browser id such as r3abcd is no readings tag).
function parseEntry(value) {
  const i = value.indexOf(':'), [raw, ...tags] = urlDecode(value.slice(i + 1)).split('!');
  if (i < 0) return null;
  const id = tags.find(t => /^[a-z0-9]{6}$/.test(t)), v = tags.find(t => /^v[a-z0-9]{6}$/.test(t))?.slice(1), O = tags.find(t => t.startsWith('O'))?.slice(1);
  return { name: cleanName(urlDecode(value.slice(0, i))), raw, id, rd: tags.find(t => /^r\d+-/.test(t))?.slice(1) ?? '', O, v };
}

// The entry of debate d for the parts e (parseEntry) with route r: r's answers to d's claims, the
// readings of d's words; null when r holds no answer to d.
function debateEntry(d, e, r) {
  const code = debateCode(r, d), rd = cleanReadings(d, e.rd);
  if (!code) return null;
  return { name: e.name, code, ...e.id ? { id: e.id } : {}, ...rd ? { rd } : {}, ...e.v ? { v: e.v } : {} };
}

// One p= value (still URL-encoded) as a person of debate d, or null when it holds no answer to d.
// Readings that name no word or definition of d drop out.
function personOf(d, value) {
  const e = parseEntry(value);
  return e && debateEntry(d, e, decodeRoute(e.raw));
}

// Whether the last tag of an entry leaves the entry whole: a browser id, a version or readings (a
// cut inside a version or readings leaves the answers whole; cleanReadings drops broken parts).
const wholeTag = t => /^[a-z0-9]{6}$/.test(t) || /^[vrO]/.test(t);

// Whether a route code ends in a whole answer of a known claim ('fw3:' or a part of an id does not).
const wholeAnswer = code => code.includes('~') || /^(.+):(\d+\+?a?|da?)$/.test(code.split('.').pop()) && Object.hasOwn(ATLAS.claims, code.split('.').pop().split(':')[0]);

// Whether the last p= value of a link (still URL-encoded) was cut off in a chat: no ':', nothing after
// it or a broken escape; a last answer or tag that is not whole; or no version when other entries of
// the link have one.
function cutOff(value, versioned) {
  const i = value.indexOf(':'), rest = urlDecode(value.slice(i + 1)), [code, ...tags] = rest.split('!');
  if (i < 0 || !rest) return true;
  if (tags.length ? !wholeTag(tags[tags.length - 1]) : !wholeAnswer(code)) return true;
  return versioned && !tags.some(t => t.startsWith('v'));
}

// The thread of a link's hash: {debate, people, cut}; null when the hash holds no thread of a known
// debate. cut: the last entry was cut off and is left out (round 37).
function parseThread(hash) {
  const pairs = hash.replace(/^#/, '').split('&').map(x => [x.slice(0, x.indexOf('=')), x.slice(x.indexOf('=') + 1)]);
  const d = debateOf(urlDecode(pairs.find(([k]) => k === 't')?.[1] ?? ''));
  if (!d) return null;
  const values = pairs.filter(([k]) => k === 'p').map(([, v]) => v), last = pairs[pairs.length - 1];
  const versioned = values.slice(0, -1).some(v => /![v][a-z0-9]{6}$/.test(urlDecode(v)));
  const cut = last[0] === 'p' && cutOff(last[1], versioned);
  const people = values.slice(0, cut ? -1 : values.length).map(v => personOf(d, v)).filter(Boolean);
  return { debate: d.id, people: people.reduce(addPerson, []), cut };
}

// ---- The threads met in this browser (atlasThreads: {debate id: people}) ----

function loadThreads() {
  try {
    const t = JSON.parse(localStorage.atlasThreads || '{}');
    return t && typeof t === 'object' ? t : {};
  } catch (e) { return {}; }
}

const threadPeople = id => (Array.isArray(loadThreads()[id]) ? loadThreads()[id] : [])
  .filter(p => typeof p?.name === 'string' && typeof p.code === 'string');

// Whether entry p is this browser's own: the saved name, or the browser id of an unnamed Send.
const isMine = p => myViewName && sameName(p.name, myViewName) || p.id && p.id === localStorage.atlasThreadId;

// An entry without its marks: {name, code} and the id and readings when it has them.
const bareEntry = p => ({ name: p.name, code: p.code, ...p.id ? { id: p.id } : {}, ...p.rd ? { rd: p.rd } : {}, ...p.v ? { v: p.v } : {} });

// Merges the people of thread t into the stored thread of its debate (mergePerson; the newer entry
// wins, newerEntry; the stored order stays). When the
// link brings new people or new answers, those entries get isNew (round 32: «new» since the last
// visit; not on a first visit, not this view's own entry); a link with nothing new keeps the marks.
function storeThread(t) {
  const all = loadThreads(), before = threadPeople(t.debate), after = t.people.reduce(mergePerson, before);
  const old = p => before.find(q => samePerson(q, p) && q.code === p.code), fresh = !after.every(old);
  const isNew = p => fresh ? before.length > 0 && !old(p) && !isMine(p) : !!old(p).isNew;
  all[t.debate] = after.map(p => isNew(p) ? { ...bareEntry(p), isNew: true } : bareEntry(p));
  localStorage.atlasThreads = JSON.stringify(all);
}

// After the comparison of debate id showed the «new» marks once, they go (round 36: they never
// cleared). The page on screen keeps them until it is drawn again.
function markThreadSeen(id) {
  const all = loadThreads();
  if (!all[id]?.some(p => p.isNew)) return;
  all[id] = all[id].map(bareEntry);
  localStorage.atlasThreads = JSON.stringify(all);
}

// ---- Labels of unnamed people (round 32): a colour and an animal, «Blue otter» ----
// The label comes from the entry's browser id (old links without one: its answer code) by a fixed
// hash, so it is the same on every phone. No colour that names a skin colour (black, white, brown,
// yellow, red); no animal used as an insult; no pair with a second meaning (silver fox).
const LABEL_COLOURS = ['Amber', 'Azure', 'Blue', 'Coral', 'Gold', 'Green', 'Indigo', 'Jade', 'Lilac', 'Mint', 'Olive', 'Orange', 'Plum', 'Ruby', 'Teal', 'Violet'];
const LABEL_ANIMALS = ['otter', 'fox', 'owl', 'heron', 'hare', 'lynx', 'seal', 'robin', 'wren', 'panda', 'koala', 'falcon', 'finch', 'crane', 'swan', 'puffin',
  'dolphin', 'gecko', 'bison', 'deer', 'ibex', 'jay', 'llama', 'orca', 'raven', 'stork', 'magpie', 'hedgehog', 'kestrel', 'marten', 'newt', 'beetle'];

// FNV-1a: a fixed 32-bit hash of string s.
function labelHash(s) {
  let h = 2166136261;
  for (let i = 0; i < s.length; i++) h = Math.imul(h ^ s.charCodeAt(i), 16777619) >>> 0;
  return h;
}

const labelKey = p => p.id || p.code;

// The label of unnamed entry p: «Blue otter».
function unnamedLabel(p) {
  const h = labelHash(labelKey(p));
  return `${LABEL_COLOURS[h % LABEL_COLOURS.length]} ${LABEL_ANIMALS[(h >>> 4) % LABEL_ANIMALS.length]}`;
}

// The names of entries ps: the name, else the label; two entries with the same label get a short
// fixed tag from their hash, «Blue otter (k3f)», so a label never stands for two people. Round 43: two
// people with the same name (or one named «You», the own column's name) get a number from the second on,
// «Jo», «Jo 2», in the entries' order, so every place that names them (grid, lists, lines) tells them apart.
function entryNames(ps) {
  const labels = ps.map(p => p.name || unnamedLabel(p)), seen = new Map([[ME.toLowerCase(), 1]]);
  const twin = (l, i) => labels.indexOf(l) !== labels.lastIndexOf(l) && !ps[i].name;
  const numbered = l => {
    const n = (seen.get(l.toLowerCase()) || 0) + 1;
    seen.set(l.toLowerCase(), n);
    return n > 1 ? `${l} ${n}` : l;
  };
  return labels.map((l, i) => twin(l, i) ? `${l} (${labelHash(labelKey(ps[i])).toString(36).slice(0, 3)})` : numbered(l));
}

// The label others see for this view when it has no name.
const myLabel = () => unnamedLabel({ id: myThreadId() });

// The others in debate id's thread: everyone but this view (isMine), with their names (entryNames),
// routes and whether they are new since the last visit.
function threadOthers(id) {
  const others = threadPeople(id).filter(p => !isMine(p)), names = entryNames(others);
  return others.map((p, i) => ({ name: names[i], route: decodeRoute(p.code), isNew: !!p.isNew, rd: p.rd || '' }));
}

// "1 new answer since the last visit." for the new entries of others; '' without any.
function newLine(others) {
  const n = others.filter(x => x.isNew).length;
  return n ? `<div class="new-since">${esc(countText(n, 'new answer', 'new answers'))} since the last visit.</div>` : '';
}

const NEW_BADGE = '<span class="badge new">new</span>';

// The link Send gives for debate d with people (default: sendPeople); without any, the bare preview page.
const sendLink = (r, d, people = sendPeople(r, d)) => stubUrl(d.id) + (people.length ? threadHash(d.id, people) : '');

// This view's entry for debate d: route r's answers in d under the saved name, with this browser's
// id (round 38: also with a name), the readings and a version; null without answers in d.
function myEntry(r, d) {
  const code = debateCode(r, d), name = cleanName(myViewName), rd = readingCode(d);
  return code ? { name, code, id: myThreadId(), ...rd ? { rd } : {}, v: threadVersion() } : null;
}

// The people in the link Send gives for debate d: the thread so far plus this view's entry; this
// view's older entries (isMine) give way to the new one.
function sendPeople(r, d) {
  const me = myEntry(r, d), people = threadPeople(d.id);
  return me ? addPerson(people.filter(p => !isMine(p)), me) : people;
}

// The one Send button of debate d; the note after it says what happened. fn: the app action
// (party.js: sendComparison).
const sendButton = (d, label = 'Send', fn = 'send', cls = '') => `<button class="send${cls ? ' ' + cls : ''}" onclick="app.${fn}('${d.id}', this)"
  aria-label="${esc(`${label}: ${d.title}`)}">${label}</button><span class="muted send-note"></span>`;

// Send on a debate page: a button (label, cls: its tier) that opens a sheet with the optional name and
// the primary «Copy link» (sendRow; «Share link» where the share sheet opens). The sheet is part of the
// page: its controls exist before it opens. Round 39: one Send UI: the header's Send (questionView)
// and the result page's open the same sheet, titled as the result page's primary (sendTitle).
// Without answers here, the sheet offers «Send now» and «Answer first» (sendNowRow). Opening the sheet
// sends nothing (round 40: it made a group on the server); the focus goes to its primary.
function sendSheet(r, d, label = 'Send', cls = '') {
  const id = 'send-' + d.id, row = debateCode(r, d) ? sendRow(r, d, canShare() ? 'Share link' : 'Copy link') : sendNowRow(d);
  return `<button type="button" class="send-open${cls ? ' ' + cls : ''}" aria-haspopup="dialog" onclick="app.openSend('${id}')">${esc(label)}</button>
    <dialog class="sheet send-sheet" id="${id}" aria-labelledby="${id}-h"><div class="party-head"><h2 class="name" id="${id}-h">${esc(sendTitle(r, d))}</h2>
    ${closeX("this.closest('dialog').close()")}</div>${row}</dialog>`;
}

// The Send sheet before any answer in debate d (argument search, 2026-12-01: send in the middle of an
// argument): the primary «Send now» shares the link at once (a group without this view's answers; its
// result page later offers «Add my answers to the group»); «Answer first» closes the sheet and goes to the claim.
const SEND_LATER = 'Answers can be added later.';
const sendNowRow = d => `<div class="share-row send-now"><div class="muted send-later">${SEND_LATER}</div>
  <div class="sheet-foot">${sendButton(d, 'Send now', 'send', 'primary')}</div>
  <button type="button" class="answer-first" onclick="app.answerFirst('${d.id}', this)">Answer first</button></div>`;

// The result page's Send: to a friend, or back to the group of a thread (threadPayoff; a live group
// has its own action). Without answers in d, always to a friend.
const SEND_FRIEND = 'Send to a friend';
const sendTitle = (r, d) => debateCode(r, d) && !currentGroup(d.id) && threadOthers(d.id).length ? sendBack(d)[0] : SEND_FRIEND;

// Whether Send opens the system's share sheet: a touch screen (pointer: coarse) whose browser has one.
const canShare = () => !!navigator.share && touchScreen();

// ---- The landing header and the payoff ----

// "«Alice»", "«Alice» and «Ben»", "«Alice», «Ben» and 2 more".
const peopleText = others => listText(others.map(x => quoted(x.name)), others.length > 3 ? 2 : 3);

// The stance of route r on claim c: 'accepts', 'rejects', 'undecided' or 'no answer'.
const stanceWord = (r, c) => !r.decided(c) ? 'no answer' : r.accepted.has(c) ? 'accepts' : r.rejected.has(c) ? 'rejects' : 'undecided';

// The stance in a table cell. An accept or reject cell takes the colour of its column (side 'me':
// this view, 'friend': the others; style.css); the word stays, so colour is not the only cue.
function stanceCell(r, c, who, side) {
  const word = stanceWord(r, c), cls = word === 'accepts' ? ` ${side} acc` : word === 'rejects' ? ` ${side} rej` : '';
  return `<td class="answer${cls}" data-who="${esc(who)}">${word}</td>`;
}

// The claims of d that the views split on: some accept, some reject, and the split counts (crux.js weighs).
function splitClaims(d, views) {
  return d.claims.filter(c => views.some(x => x.route.accepted.has(c)) && views.some(x => x.route.rejected.has(c)) && counts(views, c));
}

// Round 45: whether a difference among the views on claim c counts (crux.js weighs).
const counts = (views, c) => weighs(views.map(x => x.route), c);

// ---- Words read differently (round 37: Class view and «Show their answers» ignored readings) ----

// The contested words of debate d that the views xs ({name, rd}) read differently: [{k, reads}];
// reads[i]: how xs[i] reads word k ("as «agent causation»"), '' when it leaves the word undefined.
// Only words that some view reads, with two or more readings among the views.
function mixedWords(d, xs) {
  const as = (x, k) => { const ref = codeReadings(d, x.rd || '').find(r => r.k === k)?.ref; return ref ? readsAs(ref) : ''; };
  return contestedOf(d).map(k => ({ k, reads: xs.map(x => as(x, k)) })).filter(w => w.reads.some(Boolean) && new Set(w.reads).size > 1);
}

// "«source freedom»: «Ana» reads it as «X», «Cleo» as «Y»; «Ben» leaves it undefined." for word w
// of mixedWords(d, xs); people with the same reading share a part.
function mixedLine(w, xs) {
  const groups = new Map();
  xs.forEach((x, i) => groups.set(w.reads[i], [...groups.get(w.reads[i]) || [], x]));
  const said = [...groups].filter(([a]) => a).map(([a, g], i) => `${peopleText(g)} ${i ? '' : g.length > 1 ? 'read it ' : 'reads it '}${a}`);
  const none = groups.get('') || [], rest = none.length ? `; ${peopleText(none)} ${none.length > 1 ? 'leave' : 'leaves'} it undefined` : '';
  return `${quoted(CONTESTED_WORDS[w.k].word)}: ${said.join(', ')}${rest}.`;
}

// The claims of d that use a word of ws (mixedWords): their votes have mixed readings.
const mixedClaims = (d, ws) => new Set(d.claims.filter(c => contestedWords(c).some(k => ws.some(w => w.k === k))));

const MIXED_BADGE = '<span class="badge mixed">mixed readings</span>';

// The lines of mixedLine as HTML.
const mixedLines = (ws, xs) => ws.map(w => `<div class="muted reading-mixed">${esc(mixedLine(w, xs))}</div>`).join('');

// On the debate's question pages, above the title: one line with a dot per person, "«Ana» answered
// this. Answer to compare." The line opens their answers in place (closed at first: seeing them first
// would bias the answers), with a line per word they read differently (round 37).
// A live group (groups.js) gives its people instead: "«Ana» and 2 others answered this. …".
// Round 42: a group with no one in it yet (sent before answering: Send now) says what the link is for.
const GROUP_EMPTY = 'Answer to compare with the group.';
function threadHeader(r, d) {
  const g = currentGroup(d.id), others = g ? groupOthers(g) : threadOthers(d.id);
  if (!others.length) return g && !inGroup(g) ? `<div class="thread-head muted group-empty">${GROUP_EMPTY}</div>` : '';
  const ws = mixedWords(d, others), who = g ? groupPeopleText(others) : peopleText(others);
  const dots = others.slice(0, 4).map(() => '<span class="who-dot" aria-hidden="true"></span>').join('');
  return `<div class="thread-head">${revealButton('their-answers', `${dots}${esc(who)} answered this. Answer to compare.`)}${newLine(others)}
    <div class="nuance their-answers" id="their-answers" hidden>${mixedLines(ws, others)}${splitGrid(d, others, null, mixedClaims(d, ws))}</div></div>`;
}

// Whether route r accepts or rejects claim c (not undecided, not unanswered).
const takesSide = (r, c) => r.accepted.has(c) || r.rejected.has(c);

// The claims of d that routes a and b both decided (each accepts or rejects): the one base of the
// person lines and of agreeMost (round 32); round 45: only where a difference would count (weighs).
const bothDecided = (d, a, b) => d.claims.filter(c => takesSide(a, c) && takesSide(b, c) && weighs([a, b], c));

// The main split of routes a and b in debate d, the same from either side (round 34: it was the first
// crux from the viewer's side): of the cruxes that touch d, the heaviest (ties: more claims, then the
// one with the earliest claim of d); in it, the first claim of d that no answer forces, in debate order.
function mainSplit(a, b, d) {
  const res = compareRoutes(a, b), at = c => d.claims.indexOf(c), first = g => Math.min(...g.map(at));
  const own = g => g.filter(c => at(c) >= 0).sort((x, y) => res.forced.has(x) - res.forced.has(y) || at(x) - at(y));
  const groups = res.groups.map(g => ({ g, mine: own(g) })).filter(x => x.mine.length);
  groups.sort((x, y) => res.total(y.g) - res.total(x.g) || y.g.length - x.g.length || first(x.mine) - first(y.mine));
  return groups[0]?.mine[0] ?? null;
}

// The pair of views (three or more) that agree on the largest share of the claims both decided
// (bothDecided): "«A» and «B» agree most (7 of 8 decided claims)."; '' with fewer views
// or no claim both decided.
function agreeMost(d, views) {
  if (views.length < 3) return '';
  const pairs = views.flatMap((a, i) => views.slice(i + 1).map(b => {
    const both = bothDecided(d, a.route, b.route);
    return { a, b, n: both.length, same: both.filter(c => stanceWord(a.route, c) === stanceWord(b.route, c)).length };
  })).filter(x => x.n);
  const best = pairs.sort((x, y) => y.same / y.n - x.same / x.n || y.same - x.same)[0];
  return best ? `${viewWho(best.a)} and ${inSentence(viewWho(best.b))} agree most (${best.same} of ${countText(best.n, 'decided claim', 'decided claims')}).` : '';
}

// A view of a thread in a sentence: this browser's own row is always «You» (round 36: after naming it
// read as another person; round 43: «You», not «This view»), others by their name in quotes.
const ME = 'You';
const viewWho = x => x.mine ? ME : quoted(x.name);

// The name field of this view (answers r) and a Send button (label): the name goes with the answers. Under
// it, the label others see without a name (round 32), and a note when the view holds a
// contradiction there (round 36).
// With a live group, the privacy line (groups.js GROUP_PRIVACY).
const sendRow = (r, d, label) => `<div class="share-row">${nameField()}${hasContradiction(r, d) ? SEND_CONTRA : ''}
  ${sendsToGroup(d) ? `<div class="muted small group-privacy">${GROUP_PRIVACY}</div>` : ''}<div class="sheet-foot">${sendButton(d, label, 'send', 'primary')}</div></div>`;

// The optional name and, under it, the label others see without one.
const nameField = () => `<label for="shareName">Name (optional)</label>
  <input id="shareName" class="search" maxlength="${NAME_MAX}" value="${esc(myViewName)}" oninput="app.setViewName(this.value)" aria-describedby="ownLabel">
  <div class="muted own-label" id="ownLabel">${esc(ownLabelText())}</div>`;

// Next to Send when this view's answers in the debate contain a contradiction (round 36).
const SEND_CONTRA = `<div class="muted send-contra">This view's answers contain a contradiction; the link carries it.</div>`;

// Under the name field: the label others see without a name; with one, the name (round 34).
const ownLabelText = () => myViewName ? `Others see this view as ${quoted(myViewName)}.` : `Without a name, others see this view as ${quoted(myLabel())}.`;

// The comparison grid (thread payoff, difference view): a row per claim (its short handle) that some
// view answered, a column per view {name, route, mine}; cells are marks (filled accepts, ring rejects, dotted
// ring undecided, dash no answer; their names say the words). Names are neutral; each view's marks have its
// own tone (toned). The main split (main) is bold with a red rule. Under the table: where each view lands
// (landsList). Each claim row opens in place (gridRow).
let gridSeq = 0;
function splitGrid(d, all, main = null, mixed = new Set()) {
  const views = toned(all), claims = gridClaims(d, views), g = { views, main, mixed, id: 'grid' + ++gridSeq };
  const head = views.map(x => `<th scope="col" class="${x.mine ? 'me' : 'friend'}">${esc(x.name)}${x.isNew ? NEW_BADGE : ''}</th>`).join('');
  return `<div class="thread-wrap"><table class="dense thread-table split-grid"><caption class="sr-only">How each view answered the claims</caption>
    <thead><tr><th scope="col" class="claim-col"><span class="sr-only">Claim</span></th>${head}</tr></thead>
    <tbody>${claims.map(c => gridRow(g, c)).join('')}</tbody></table></div>${landsList(d, views)}`;
}

// A row of grid g ({views, main, mixed, id}) for claim c: its short handle is a button (44px high; a
// click anywhere on the row does the same) that opens a row under it in place (round 40): the full
// claim, each view's answer in words, a line when it is the main split and «Why accept or reject?».
function gridRow(g, c) {
  const id = `${g.id}-${c}`, open = `<button type="button" class="row-open" aria-expanded="false" aria-controls="${id}" onclick="gridToggle(this)">${esc(capital(claimHandle(c)))}</button>`;
  return `<tr class="grid-row${c === g.main ? ' main' : ''}${rowQuiet(g.views, c) ? ' same' : ''}${rowMoot(g.views, c) ? ' moot' : ''}" onclick="if (!event.target.closest('button')) this.querySelector('.row-open').click()">
    <th scope="row">${open}${g.mixed.has(c) ? MIXED_BADGE : ''}</th>${g.views.map(x => markCell(x, c)).join('')}</tr>
    <tr class="row-detail" id="${id}" hidden><td colspan="${g.views.length + 1}">${gridDetail(g, c)}</td></tr>`;
}

// The open row of claim c: the full claim, each view's answer in words (stateText), the main split's
// line and the reasons (panel.js whyBox) behind a quiet «Why accept or reject?».
function gridDetail(g, c) {
  const word = x => x.route.decided(c) ? stateText(x.route, c) : 'no answer', why = whyBox(c), wid = `${g.id}-why-${c}`;
  const answers = g.views.map(x => `<li><b class="${x.mine ? 'me' : 'friend'}">${esc(x.name)}</b>: ${esc(word(x))}</li>`).join('');
  const split = c === g.main ? '<div class="muted small grid-main">The main split: the views divide most on this claim.</div>'
    : rowMoot(g.views, c) ? `<div class="muted small grid-moot">${MOOT_NOTE}</div>` : '';
  const reasons = why ? `<div class="quiet-row">${revealButton(wid, 'Why accept or reject?')}</div><div class="nuance why" id="${wid}" hidden>${why}</div>` : '';
  return `<div class="grid-claim">${esc(capital(claimText(c)))}</div><ul class="grid-answers">${answers}</ul>${split}${reasons}`;
}

// A grid row's button: its row opens or closes; another open row of the grid closes (one at a time).
function gridToggle(button) {
  button.closest('tbody').querySelectorAll('button.row-open[aria-expanded="true"]').forEach(b => b === button || toggleNuance(b));
  toggleNuance(button);
}

// Where each view lands, a short list under the grid: one line per view (round 39: as the grid's last row,
// a landing in a narrow column wrapped one word per line).
function landsList(d, views) {
  const item = x => `<li data-who="${esc(x.name)}"><b class="${x.mine ? 'me' : 'friend'}">${esc(x.name)}</b> <span class="land">${esc(shortLanding(x.route, d))}</span></li>`;
  return `<div class="lands-list"><div class="k" aria-hidden="true">Closest to</div><ul aria-label="Closest to">${views.map(item).join('')}</ul></div>`;
}

// Where route r lands in d in a few words, for the grid's last row: the position held or closest
// («Name»), the number of positions still open, or a contradiction.
function shortLanding(r, d) {
  if (hasContradiction(r, d)) return 'A contradiction';
  const s = standing(r, d), named = d.positions.some(p => p.named);
  if (s.here) return s.here.named ? quoted(baseName(s.here)) : 'A view without a name';
  if (s.comp.length > 1) return `${s.comp.length} positions open`;
  return named ? quoted(positionHead(nearestPositions(r, d)[0].p)) : 'No named position';
}

// The tone of each view's marks (round 43: every other person was the same purple): this view the accent, the
// first two others a colour each (style.css .t1, .t2: they and the accent stay apart for colour-blind eyes too), the
// rest the ink. The names say who is who; the tone only helps the eye follow one person down the rows.
const TONES = ['t1', 't2'];
function toned(views) {
  const others = views.filter(x => !x.mine);
  return views.map(x => ({ ...x, tone: x.mine ? 'me' : TONES[others.indexOf(x)] || 'friend' }));
}

// The answer of route r to claim c in the grid (round 42: «Lean towards» showed as a firm accept): stanceWord,
// or «leans towards» / «leans against» for an answer between 20% and 80% (stepState 'leaning').
function markWord(r, c) {
  const word = stanceWord(r, c);
  if (word !== 'accepts' && word !== 'rejects' || stepState(r, c) !== 'leaning') return word;
  return word === 'accepts' ? 'leans towards' : 'leans against';
}

// One cell of the grid: the mark of view x on claim c, its words for screen readers and the hover note. Fill is
// the side (a dot towards, a ring against), size the strength (a lean: small), a dotted ring undecided, a dash no
// answer. Round 43: the marks are drawn by CSS (span.mk) in one box size, so they sit on one line and the people
// line up down the rows (the glyphs came from fallback fonts: ◌ sat low, · was hard to see).
const MARK_CLASS = { accepts: ' acc', 'leans towards': ' acc lean', undecided: ' und', 'leans against': ' rej lean', rejects: ' rej', 'no answer': ' none' };
function markCell(x, c) {
  const word = markWord(x.route, c), cls = `${x.tone || (x.mine ? 'me' : 'friend')}${MARK_CLASS[word]}`;
  return `<td class="answer mark ${cls}" data-who="${esc(x.name)}" title="${esc(`${x.name}: ${word}`)}"><span class="mk" aria-hidden="true"></span><span class="sr-only">${word}</span></td>`;
}

// The claims of d in a grid of views: those some view answered.
const gridClaims = (d, views) => d.claims.filter(c => views.some(x => x.route.decided(c)));

// Whether the views that answered claim c all give the same answer in the grid (markWord): its row is quiet
// (round 42: rows of agreement looked like rows of difference).
const rowSame = (views, c) => new Set(views.filter(x => x.route.decided(c)).map(x => markWord(x.route, c))).size <= 1;

// Round 45: a moot row: the views differ, but the difference does not count (every view rejected the "if" part:
// counts). Its open row says so (MOOT_NOTE). A quiet row (muted; on a phone among the rows «Show all» adds): the
// same answers, or a moot row.
const rowMoot = (views, c) => !rowSame(views, c) && !counts(views, c);
const rowQuiet = (views, c) => rowSame(views, c) || rowMoot(views, c);
const MOOT_NOTE = 'Not counted: every view here rejected its "if" part.';

// The claim the views split on most: two views, their main split (mainSplit); more, the claim of d
// whose accepts and rejects are the most even. null when no claim divides them.
function groupSplit(d, views) {
  const split = splitClaims(d, views);
  if (!split.length) return null;
  if (views.length === 2) return mainSplit(views[0].route, views[1].route, d) ?? split[0];
  const n = (c, set) => views.filter(x => x.route[set].has(c)).length, even = c => Math.min(n(c, 'accepted'), n(c, 'rejected'));
  return split.reduce((a, c) => even(c) > even(a) ? c : a);
}

// The one headline of a comparison: "«Ana» and you differ on 3 of 5." (two views; the claims
// both decided); with more, "The views split on 3 of 6." (round 42: it named the main split by a handle cut
// off with «…»; the grid marks it); or "The views agree on every claim here."; round 45: the counts leave out
// differences that do not count (counts), and when only such differences remain, AGREE_COUNTED.
const AGREE_COUNTED = 'The views agree on every claim that counts here.';
function gridHeadline(d, views, main) {
  if (main === null) return gridClaims(d, views).some(c => rowMoot(views, c)) ? AGREE_COUNTED : 'The views agree on every claim here.';
  if (views.length > 2) return `The views split on ${splitClaims(d, views).length} of ${gridClaims(d, views).filter(c => counts(views, c)).length}.`;
  const [a, b] = views, n = bothDecided(d, a.route, b.route).length, split = disagreements(a.route, b.route).filter(c => d.claims.includes(c)).length;
  return `${capital(inSentence(viewWho(b)))} and you differ on ${split} of ${n}.`;
}

// The primary Send of a thread's result page, and the muted line under it (the group does not see
// answers until they are sent back).
const SEND_BACK = 'Send these answers back to the group', SEND_BACK_NOTE = 'The group sees these answers only once they are sent back.';

// The send-back label and note of debate d (round 42: one other person by name; a party invite's sender read
// as «the group»).
function sendBack(d) {
  const o = threadOthers(d.id), who = o.length === 1 && quoted(o[0].name);
  return who ? [`Send these answers back to ${who}`, `${who} sees these answers only once they are sent back.`] : [SEND_BACK, SEND_BACK_NOTE];
}

// The result page's lead when others in a thread answered d: the one-line headline, right under it
// SEND_BACK (the primary) with its note (round 39: the action before the grid), then the grid and the
// related debates (panel.js relatedBlock). Word readings and the pair that agrees most: small, under the
// grid. '' without a thread. A live group (groups.js): everyone in it, and its own action (groupAction:
// «Add my answers to the group»). Round 40: also a group with no one else in it while this view is not
// in it (a group link opened before anyone added answers; a group sent before answering: Send now).
function threadPayoff(r, d) {
  const g = currentGroup(d.id), others = g ? groupOthers(g) : threadOthers(d.id);
  if (!others.length) return g && !inGroup(g) ? `<div class="thread-payoff"><div class="lead-action">${groupAction(d, g)}</div></div>` : '';
  if (!g) markThreadSeen(d.id);
  const views = [{ name: ME, route: r, mine: true, rd: readingCode(d) }, ...others], main = groupSplit(d, views), most = agreeMost(d, views);
  const grid = splitGrid(d, views, main, mixedClaims(d, mixedWords(d, views)));
  return `<div class="thread-payoff"><h2 class="headline grid-head">${prose(gridHeadline(d, views, main))}</h2>
    <div class="lead-action">${g ? groupAction(d, g) : `${sendSheet(r, d, sendBack(d)[0], 'primary')}<div class="muted send-back">${esc(sendBack(d)[1])}</div>`}</div>
    ${newLine(others)}${phoneFold(grid, d, views)}${threadReadings(d, others)}${most ? `<div class="agree-most muted small">${esc(most)}</div>` : ''}
    ${relatedBlock(ATLAS, d, r)}</div>`;
}

// Phones: 700px wide or less.
const PHONE = matchMedia('(max-width: 700px)');

// On a phone, a grid of more than GRID_FOLD claims shows only the rows where the views differ (rowSame), with
// «Show all N claims» under the table (round 39 folded the whole grid away; round 42: the differences are the
// point, so they show at once).
const GRID_FOLD = 6;
function phoneFold(grid, d, views) {
  const claims = gridClaims(d, views);
  if (!PHONE.matches || claims.length <= GRID_FOLD || !claims.some(c => rowQuiet(views, c))) return grid;
  const all = `<button type="button" class="quiet grid-all" onclick="gridAll(this)">Show all ${claims.length} claims</button>`;
  return `<div class="grid-only">${grid.replace('</table></div>', '</table></div>' + all)}</div>`;
}

// «Show all N claims»: the rows of agreement show too; the button goes and the focus moves to the first of them.
function gridAll(button) {
  const box = button.closest('.grid-only');
  box.classList.remove('grid-only');
  button.remove();
  fitThreadTables(box);
  box.querySelector('tr.grid-row.same button.row-open')?.focus();
}

// Thread tables that do not fit their box switch to the card layout of phones (round 34: 7 people
// on a 1280px laptop were cut off with no cue); one that still does not fit gets an edge fade.
// Tables in a closed fold have no size: the fold fits them when it opens. Round 43: a screen of 480px or
// less (where style.css stacks every dense table) always takes the cards, so the grid's card rules hold there.
const NARROW = matchMedia('(max-width: 480px)');
function fitThreadTables(root = panel) {
  for (const wrap of root.querySelectorAll('.thread-wrap')) {
    const over = () => wrap.scrollWidth > wrap.clientWidth + 1;
    wrap.classList.remove('cards', 'scrolls');
    if (NARROW.matches || over()) wrap.classList.add('cards');
    if (over()) wrap.classList.add('scrolls');
  }
}

Object.assign(app, {
  // Send for debate id: through its live group when there is one or can be (groups.js sendGroup);
  // else the thread link. people: who a thread link carries (default: sendPeople; party.js
  // sendComparison: two views only, always a thread link).
  send(id, button, people) {
    const d = debateOf(id);
    if (!people && sendsToGroup(d)) return app.sendGroup(d, button);
    app.sendThread(d, button, people || sendPeople(route, d));
  },

  // The thread link of debate d with people. The sent people are stored, so a later link shows who
  // is new (round 33: the starter saw no «new»). said: the note once copied.
  sendThread(d, button, people, said = SENT_NOTE) {
    if (people.length) storeThread({ debate: d.id, people });
    app.shareLink(d, sendLink(route, d, people), button.nextElementSibling, said);
  },

  // The share sheet on touch screens (pointer: coarse) where the browser has one; else (or when
  // sharing fails: a browser refuses it after a wait for the server) a copy of the link, with the note
  // after the button. Shared: the Send sheet closes (round 40) and «Sent.» is said; a plain link sent
  // because the group could not be reached says so once (round 42: the sheet closed without a word).
  shareLink(d, link, note, said = SENT_NOTE) {
    if (!canShare()) return app.copySend(link, note, said);
    return navigator.share({ title: d.question, url: link }).then(() => {
      note.closest('dialog')?.close();
      if (said === PLAIN_NOTE) toast(PLAIN_SENT);
      else announce('Sent.');
    }, e => e.name === 'AbortError' || app.copySend(link, note, said));
  },

  // Opens the Send sheet with this id, the focus on its primary (round 40: it was on ✕).
  openSend(id) {
    const sheet = document.getElementById(id);
    sheet.showModal();
    sheet.querySelector('button.primary')?.focus();
  },

  // «Answer first» in the Send sheet: the sheet closes and the focus goes to the claim on the page (on
  // another page: the debate's first open claim).
  answerFirst(id, button) {
    button.closest('dialog').close();
    if (!panel.querySelector('.claim.ask')) app.openDebate(id);
    const claim = panel.querySelector('.claim.ask');
    claim?.setAttribute('tabindex', '-1');
    claim?.focus();
    claim?.scrollIntoView({ block: 'center' });
  },

  // Copies the link; if copying fails, the link in a field to select and copy.
  copySend(link, note, said = SENT_NOTE) {
    const ok = () => { note.textContent = said; announce(said); };
    const fail = () => {
      note.innerHTML = `<label>Copy this link: <input class="search send-field" readonly value="${esc(link)}" onfocus="this.select()"></label>`;
      announce('Copy the link from the field.');
    };
    if (navigator.clipboard) navigator.clipboard.writeText(link).then(ok, fail);
    else fail();
  },

  // A thread link: keep its people, then open its debate (the first claim, or the result page).
  // A cut-off link (t.cut) says so on top (round 37).
  openThread(t) {
    asideGroups(t.debate);  // groups.js: the thread shows, not a group of the debate
    storeThread(t);
    app.openDebate(t.debate);
    if (!t.cut) return;
    panel.insertAdjacentHTML('afterbegin', `<div class="alert soft link-incomplete">${esc(CUT_NOTE)}</div>`);
    announce(CUT_NOTE);
  },
});
