// Sharing: one Send button per debate, thread links for group chats, the landing header of a
// thread link and the payoff on the result page.
//
// Link formats. Send links lead with the debate's preview page d/<id>.html (export.py writes it;
// chat apps read its title and summary). That page sends the browser on to index.html at once and
// keeps the hash.
//   d/<id>.html                                  the bare debate (#/debate/<id>)
//   d/<id>.html#t=<id>&p=<name>:<code>&p=…       a thread: the answers of up to THREAD_MAX people
//     to the debate, oldest first. <code>: the route code (crux.js encodeRoute) of the debate's
//     claims only. A name has no ':' (cleanName); unnamed people show as «Someone».
// Old links (#route=… of Share this view, #debate=…) keep working.

const THREAD_MAX = 12;
const SENT_NOTE = 'Copied. Paste it into a chat.';
const SOMEONE = 'Someone';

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

// people with x added: x replaces the entry of the same name (the newest answers win); past
// THREAD_MAX the oldest drop out.
const addPerson = (people, x) => [...people.filter(p => !sameName(p.name, x.name)), x].slice(-THREAD_MAX);

// encodeURIComponent, with ':' and '+' left as they are (both are safe in a hash; shorter links).
const urlPart = s => encodeURIComponent(s).replace(/%3A/g, ':').replace(/%2B/g, '+');

function urlDecode(s) {
  try { return decodeURIComponent(s); } catch (e) { return ''; }
}

const threadHash = (id, people) => `#t=${id}` + people.map(p => `&p=${urlPart(p.name)}:${urlPart(p.code)}`).join('');

// One p=<name>:<code> value (still URL-encoded) as a person of debate d, or null when it holds no answer to d.
function personOf(d, value) {
  const i = value.indexOf(':'), code = debateCode(decodeRoute(urlDecode(value.slice(i + 1))), d);
  return i < 0 || !code ? null : { name: cleanName(urlDecode(value.slice(0, i))), code };
}

// The thread of a link's hash: {debate, people}; null when the hash holds no thread of a known debate.
function parseThread(hash) {
  const pairs = hash.replace(/^#/, '').split('&').map(x => [x.slice(0, x.indexOf('=')), x.slice(x.indexOf('=') + 1)]);
  const d = debateOf(urlDecode(pairs.find(([k]) => k === 't')?.[1] ?? ''));
  if (!d) return null;
  const people = pairs.filter(([k]) => k === 'p').map(([, v]) => personOf(d, v)).filter(Boolean);
  return { debate: d.id, people: people.reduce(addPerson, []) };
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

// Adds the people of thread t to the stored thread of its debate (the link's answers win).
function storeThread(t) {
  const all = loadThreads();
  all[t.debate] = t.people.reduce(addPerson, threadPeople(t.debate));
  localStorage.atlasThreads = JSON.stringify(all);
}

// The others in debate id's thread: everyone but this view (by its saved name), with their routes.
const threadOthers = id => threadPeople(id).filter(p => !myViewName || !sameName(p.name, myViewName))
  .map(p => ({ name: p.name || SOMEONE, route: decodeRoute(p.code) }));

// The link Send gives for debate d: the thread so far plus route r's answers in d (under the saved
// name); without either, the bare preview page.
function sendLink(r, d) {
  const code = debateCode(r, d), people = threadPeople(d.id);
  const all = code ? addPerson(people, { name: cleanName(myViewName), code }) : people;
  return stubUrl(d.id) + (all.length ? threadHash(d.id, all) : '');
}

// The one Send button of debate d; the note after it says what happened.
const sendButton = (d, label = 'Send') => `<button class="send" onclick="app.send('${d.id}', this)"
  aria-label="${esc(`${label}: ${d.title}`)}">${label}</button><span class="muted send-note"></span>`;

// ---- The landing header and the payoff ----

// "«Alice»", "«Alice» and «Ben»", "«Alice», «Ben» and 2 more".
const peopleText = others => listText(others.map(x => quoted(x.name)), others.length > 3 ? 2 : 3);

// The stance of route r on claim c in a table cell.
const stanceCell = (r, c, who) => `<td class="answer" data-who="${esc(who)}">${!r.decided(c) ? 'no answer'
  : r.accepted.has(c) ? 'accepts' : r.rejected.has(c) ? 'rejects' : 'undecided'}</td>`;

// The claims of d that the views split on: some accept, some reject.
function splitClaims(d, views) {
  return d.claims.filter(c => views.some(x => x.route.accepted.has(c)) && views.some(x => x.route.rejected.has(c)));
}

// Who accepts and who rejects the claims: one row per claim, one column per view {name, route}.
function threadTable(claims, views, caption) {
  if (!claims.length) return '';
  const head = views.map(x => `<th scope="col">${esc(x.name)}</th>`).join('');
  const rows = claims.map(c => `<tr><th scope="row">${esc(claimShort(c))}</th>${views.map(x => stanceCell(x.route, c, x.name)).join('')}</tr>`);
  return `<div class="thread-wrap"><table class="dense thread-table"><caption class="muted">${caption}</caption>
    <thead><tr><th scope="col" class="claim-col">Claim</th>${head}</tr></thead><tbody>${rows.join('')}</tbody></table></div>`;
}

// On the debate's question pages: who answered, and their answers in a closed fold.
function threadHeader(r, d) {
  const others = threadOthers(d.id);
  if (!others.length) return '';
  const claims = d.claims.filter(c => others.some(x => x.route.decided(c)));
  return `<div class="def thread-head"><div>${esc(`${peopleText(others)} answered ${quoted(d.question)}.`)} Answer it to see where the views differ.</div>
    <details class="their-answers"><summary>Show their answers</summary>${threadTable(claims, others, 'Their answers')}</details></div>`;
}

// One plain line for person x against route r in debate d: the first crux, or agreement.
function personLine(r, d, x) {
  const own = new Set(d.claims), who = quoted(x.name);
  if (!d.claims.some(c => r.decided(c) && x.route.decided(c))) return `${who}: no answers in common with this view here.`;
  const groups = compareRoutes(r, x.route).groups.filter(g => g.some(c => own.has(c)));
  if (!groups.length) return `${who}: agrees on everything here.`;
  const more = groups.length > 1 ? ` and ${countText(groups.length - 1, 'more point', 'more points')}` : '';
  return `${who}: splits from this view on ${quoted(claimShort(groups[0].find(c => own.has(c))))}${more}.`;
}

// The name field of this view and a Send button (label): the name goes with the answers.
const sendRow = (d, label) => `<div class="btns wrap share-row"><label for="shareName">Name (optional)</label>
  <input id="shareName" class="search" maxlength="${NAME_MAX}" value="${esc(myViewName)}" oninput="app.setViewName(this.value)">
  ${sendButton(d, label)}</div>`;

// The result page's lead when others in a thread answered d: a line per person, who accepts and
// rejects the disputed claims, Send to the group and Explore nearby debates. '' without a thread.
function threadPayoff(r, d) {
  const others = threadOthers(d.id);
  if (!others.length) return '';
  const lines = others.map(x => row('·', 'muted', esc(personLine(r, d, x)))).join('');
  const views = [{ name: nameA(), route: r }, ...others];
  const table = threadTable(splitClaims(d, views), views, 'Disputed claims') || '<div class="muted">No claim divides the group.</div>';
  return section('Where the views differ', `<div class="def thread-payoff">${lines}${table}${sendRow(d, 'Send to the group')}
    <div class="btns"><button onclick="app.exploreNearby('${d.id}')">Explore nearby debates</button></div></div>`);
}

Object.assign(app, {
  // Send for debate id: the share sheet on touch screens (pointer: coarse) where the browser has
  // one; else (or when sharing fails) a copy of the link, with the note after the button.
  send(id, button) {
    const d = debateOf(id), link = sendLink(route, d), note = button.nextElementSibling;
    if (!navigator.share || !matchMedia('(pointer: coarse)').matches) return app.copySend(link, note);
    navigator.share({ title: d.question, url: link }).catch(e => e.name === 'AbortError' || app.copySend(link, note));
  },

  // Copies the link; if copying fails, the link in a field to select and copy.
  copySend(link, note) {
    const ok = () => { note.textContent = SENT_NOTE; announce(SENT_NOTE); };
    const fail = () => {
      note.innerHTML = `<label>Copy this link: <input class="search send-field" readonly value="${esc(link)}" onfocus="this.select()"></label>`;
      announce('Copy the link from the field.');
    };
    if (navigator.clipboard) navigator.clipboard.writeText(link).then(ok, fail);
    else fail();
  },

  // A thread link: keep its people, then open its debate (the first claim, or the result page).
  openThread(t) {
    storeThread(t);
    app.openDebate(t.debate);
  },

  // The map flies to the next and the related debates; the focus goes to the Next button.
  exploreNearby(id) {
    const d = debateOf(id), next = nextDebate(ATLAS, route, d);
    const near = [...new Set([next, ...relatedDebates(ATLAS, d).map(x => x.d)].filter(Boolean))];
    map.focusOn(near.flatMap(homeClaims), near.map(x => x.id));
    const target = panel.querySelector('.next-debate button') || panel.querySelector('.chips.related button');
    target?.focus();
    target?.scrollIntoView({ block: 'center' });
    announce(`The map shows ${countText(near.length, 'nearby debate', 'nearby debates')}.${next ? ` Next: ${next.title}.` : ''}`);
  },
});
