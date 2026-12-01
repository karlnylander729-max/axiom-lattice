// The party: everyone met through thread links and invite links in this browser, across all
// debates. Nothing is uploaded: the people come from the stored threads (localStorage.atlasThreads).
//
// Invite link (the whole map of one view):
//   d/party.html#party=1&p=<name>:<code>!<id>[!r<readings>][!O<debates>]!v<version>[&p=…]
//   d/party.html (stubs.py) gives chat apps a preview and passes the hash on to index.html.
//   Each p= value is a thread entry (thread.js entryPart), but <code> holds the answers of every
//   debate, <readings> every contested word read and <debates> the debates the sender opened and
//   answered (ids joined by '.', round 38). party=1: the format version. Opening the link stores each
//   person in the thread of every debate they opened and answered (an invite without !O: every
//   debate with answers to at least half of its claims), by the rules of thread links (newerEntry:
//   versions, the strict subset rule). So debate pages, payoffs and the party see the same people.
//   Every invite entry ends in a whole version: a last entry that does not was cut off in a chat and
//   drops out (stored answers stay).
// Overlay: one member at a time (sessionStorage.atlasOverlay: the member's key, for the session).

const PARTY_FORMAT = '1';
const INVITE_NOTE = "Copied. The link carries this view's answers.";

// The keys that tie entry p (of debate id's thread) to a person: its browser id and its name (any
// case); an entry of an old link with neither stands alone, one per debate.
const personKeys = (p, id) => p.id || p.name ? [p.id && 'i:' + p.id, p.name && 'n:' + p.name.toLowerCase()].filter(Boolean) : [`c:${id}:${p.code}`];

// The stored entries [[debate id, entry]] in groups, one per person (round 38: one person showed as
// two members after an unnamed Send and a later named one): entries that share a browser id or a
// name are one person, also through a third entry.
function personGroups(items) {
  const up = items.map((x, i) => i), root = i => up[i] === i ? i : (up[i] = root(up[i])), first = new Map();
  items.forEach(([id, p], i) => personKeys(p, id).forEach(k => first.has(k) ? up[root(i)] = root(first.get(k)) : first.set(k, i)));
  const groups = new Map();
  items.forEach((x, i) => groups.set(root(i), [...groups.get(root(i)) || [], x]));
  return [...groups.values()];
}

// A group's key, the same while the person keeps one browser: its first browser id in sort order,
// else its name, else the key of its one old entry.
const groupKey = g => g.flatMap(([id, p]) => personKeys(p, id)).sort()[0];

// The entry a group shows by: the newest one with a name, else the newest (versionOf).
const groupFace = g => g.map(([, p]) => p).sort((a, b) => !!a.name - !!b.name || versionOf(a) - versionOf(b)).pop();

// The code of entry e in today's format (old links: accepted ids, '~', rejected ids).
const codeOf = e => e.code.includes('~') ? encodeRoute(decodeRoute(e.code)) : e.code;

// The parts of field of entries es (split at sep), one per key (the part before keySep): each from
// the newest entry that has it (versionOf).
function newestParts(es, field, sep, keySep) {
  const out = new Map();
  for (const e of [...es].sort((a, b) => versionOf(a) - versionOf(b))) {
    for (const x of (e[field] || '').split(sep).filter(Boolean)) out.set(x.split(keySep)[0], x);
  }
  return [...out.values()].join(sep);
}

// The member of group g ([[debate id, entry]]): name (shown), entries, the debates of its entries
// (the debates it counts as answered: they came from a link for that debate), answers (code, route)
// and readings merged across debates, newest first.
function memberOf(g, name) {
  const list = g.map(([, e]) => ({ ...e, code: codeOf(e) })), code = newestParts(list, 'code', '.', ':');
  return { key: groupKey(g), name, entries: g, debates: [...new Set(g.map(([id]) => id))], code, rd: newestParts(list, 'rd', '_', '-'), route: decodeRoute(code) };
}

// The party: one member per person met in the stored threads and live groups (groups.js; the same
// browser id or name joins them, personGroups), this view left out
// (isMine), in the order first met. Kept until the threads, the name or the browser id change.
let partyCache = { key: null, list: [] };
function partyMembers() {
  const cacheKey = JSON.stringify([localStorage.atlasThreads || '', localStorage.atlasGroups || '', myViewName, localStorage.atlasThreadId || '']);
  if (partyCache.key === cacheKey) return partyCache.list;
  const items = Object.keys(loadThreads()).filter(debateOf).flatMap(id => threadPeople(id).filter(p => !isMine(p)).map(p => [id, p]));
  items.push(...Object.values(loadGroups()).flatMap(g => groupEntries(g).filter(p => !isMine(p)).map(p => [g.debate, p])));
  const groups = personGroups(items), names = entryNames(groups.map(groupFace));
  partyCache = { key: cacheKey, list: groups.map((g, i) => memberOf(g, names[i])) };
  return partyCache.list;
}

// The key of the member that entry x belongs to; undefined for this view's own.
const memberKeyOf = x => partyMembers().find(m => m.entries.some(([, p]) => samePerson(p, x)))?.key;

// The debates route r counts as its own (round 38): opened in this browser and answered, the lit lamps.
const myDebates = r => new Set(ATLAS.debates.filter(d => Object.hasOwn(loadOpened(), d.id) && hasAnyAnswer(r, d)).map(d => d.id));

// Whether route r takes a side on claim c (thread.js takesSide), for every claim of the atlas.
const sharedClaims = (a, b) => Object.keys(ATLAS.claims).filter(c => takesSide(a, c) && takesSide(b, c));

// How member m relates to route r (round 38: debates count only through a link for them): the
// debates m answered (m.debates), those both answered (r: myDebates), and the claims both decided ({n, same}).
function memberStats(m, r) {
  const answered = ATLAS.debates.filter(d => m.debates.includes(d.id)), mine = myDebates(r), both = answered.filter(d => mine.has(d.id));
  const shared = sharedClaims(r, m.route), same = shared.filter(c => r.accepted.has(c) === m.route.accepted.has(c));
  return { answered, both, n: shared.length, same: same.length };
}

// "agrees on 18 of 25 shared claims" / "agrees on all 4 shared claims" / "no shared claims yet".
function agreeText(s) {
  if (!s.n) return 'no shared claims yet';
  if (s.same === s.n) return s.n === 1 ? 'agrees on the 1 shared claim' : `agrees on all ${s.n} shared claims`;
  return `agrees on ${s.same} of ${countText(s.n, 'shared claim', 'shared claims')}`;
}

// ---- The overlay: one member's answers on the map ----

const overlayKey = () => sessionStorage.atlasOverlay || '';

// The member shown on the map, or null.
const overlayMember = () => partyMembers().find(m => m.key === overlayKey()) || null;

// The claims of debate d that routes a and b split on (one accepts, one rejects).
const debateSplits = (a, b, d) => disagreements(a, b).filter(c => d.claims.includes(c));

// The overlay of member m against route r: friend (debates m answered, m.debates), and of the debates
// both answered (myDebates): split (a claim of the debate split on) and agree (claims both decided, none split).
function overlayOf(atlas, r, m) {
  const friend = new Set(), agree = new Set(), split = new Set(), mine = myDebates(r);
  for (const d of atlas.debates.filter(d => m.debates.includes(d.id))) {
    friend.add(d.id);
    if (!mine.has(d.id)) continue;
    if (debateSplits(r, m.route, d).length) split.add(d.id);
    else if (bothDecided(d, r, m.route).length) agree.add(d.id);
  }
  return { member: m, friend, agree, split };
}

// The overlay on now (map.js lampState), or null. Kept until the member, the threads or the answers change.
let overlayCache = { key: null, value: null };
function overlayState(atlas, r) {
  if (!overlayKey()) return null;
  const key = JSON.stringify([overlayKey(), localStorage.atlasThreads || '', localStorage.atlasGroups || '', localStorage.atlasOpened || '', myViewName, encodeRoute(r)]);
  if (overlayCache.key !== key) {
    const m = overlayMember();
    overlayCache = { key, value: m && overlayOf(atlas, r, m) };
  }
  return overlayCache.value;
}

// Whether debate id is a split hex of the overlay on now.
const overlaySplit = id => !!overlayState(ATLAS, route)?.split.has(id);

// ---- Invite links ----

// The entry of this view for an invite: every answer, every reading, the name, the browser id, the
// debates opened and answered (myDebates, round 38), a version.
function inviteEntry(r) {
  const name = cleanName(myViewName), rd = readingCode(null, CONTESTED_WORDS.map((w, k) => k)), O = [...myDebates(r)].join('.');
  return { name, code: encodeRoute(r), id: myThreadId(), ...rd ? { rd } : {}, ...O ? { O } : {}, v: threadVersion() };
}

// Invite links lead with the preview page d/party.html (round 38: chats showed no preview).
const inviteLink = r => new URL('d/party.html', document.baseURI).href + `#party=${PARTY_FORMAT}&p=${entryPart(inviteEntry(r))}`;

// Whether the last p= value of an invite was cut off: thread.js cutOff, or no whole version at its end.
const inviteCut = value => cutOff(value, true) || !/!v[a-z0-9]{6}$/.test(urlDecode(value));

// The name in a cut-off p= value, when its name part arrived whole (before the ':'); else ''.
const cutName = value => value.includes(':') ? cleanName(urlDecode(value.slice(0, value.indexOf(':')))) : '';

// The invite of a hash: {values (the p= values, still URL-encoded), cut, name (of the cut entry)};
// null when it is no invite. A hash cut before or inside its last p= value loses that value.
function parseParty(hash) {
  if (!new RegExp(`^#party=${PARTY_FORMAT}(&|$)`).test(hash)) return null;
  const parts = hash.split('&').slice(1), last = parts[parts.length - 1];
  const cut = !last || !last.startsWith('p=') || inviteCut(last.slice(2));
  const values = parts.filter(x => x.startsWith('p=')).map(x => x.slice(2)), name = cut && last?.startsWith('p=') ? cutName(last.slice(2)) : '';
  return { values: cut && last?.startsWith('p=') ? values.slice(0, -1) : values, cut, name };
}

// The note on a cut-off invite: by the sender's name when it arrived (round 38).
const inviteCutNote = name => name ? `${quoted(name)}'s invite was cut off in the chat; nothing new was added. Ask ${quoted(name)} to send it again.` : CUT_NOTE;

// The debates an invite entry e (route r) is stored in: those it lists as opened (!O); an invite
// without the list: those with answers to at least half of their claims (not mere shared claims).
const inviteDebates = (e, r) => e.O !== undefined ? e.O.split('.').map(debateOf).filter(Boolean)
  : ATLAS.debates.filter(d => 2 * d.claims.filter(c => r.decided(c)).length >= d.claims.length);

// Stores the people of invite t in the thread of each of their debates (inviteDebates; storeThread:
// the newer entry wins). The people stored: [{key, mine}].
function storeParty(t) {
  const out = [];
  for (const e of t.values.map(parseEntry).filter(Boolean)) {
    const r = decodeRoute(e.raw), entries = inviteDebates(e, r).map(d => [d, debateEntry(d, e, r)]).filter(([, x]) => x);
    entries.forEach(([d, x]) => storeThread({ debate: d.id, people: [x] }));
    const x = entries[0]?.[1];
    if (x) out.push({ key: isMine(x) ? null : memberKeyOf(x), mine: !!isMine(x) });
  }
  return out;
}

// ---- The Party sheet (a dialog: a sheet from the bottom on phones) ----

// Under a member's name: the debates where member m and route r split. One: «1 difference ›» opens its
// difference view; more: «3 differences ›» opens their names in place. '' when none.
function splitList(m, r) {
  const ds = memberStats(m, r).both.filter(d => debateSplits(r, m.route, d).length), id = 'split-' + m.key.replace(/\W/g, '');
  const one = d => `<button type="button" class="chip" data-key="${esc(m.key)}" onclick="app.openDifference('${d.id}', this.dataset.key)">${esc(d.title)}</button>`;
  if (!ds.length) return '';
  if (ds.length === 1) return `<button type="button" class="quiet differ-link" data-key="${esc(m.key)}" onclick="app.openDifference('${ds[0].id}', this.dataset.key)"
    aria-label="${esc(`Where ${quoted(m.name)} and this view differ: ${ds[0].title}`)}">1 difference ›</button>`;
  return `${revealButton(id, `${ds.length} differences ›`, false, ` aria-label="${esc(`Where ${quoted(m.name)} and this view differ: ${ds.length} debates`)}"`)}
    <div class="nuance chips" id="${id}" hidden>${ds.map(one).join('')}</div>`;
}

// One member: the whole row a toggle button (one member on the map at a time) with the friend dot,
// the name and one stat; the one on the map says so. Then the way to the debates where they differ.
function memberRow(m, r) {
  const on = m.key === overlayKey();
  return `<li class="party-member"><button type="button" class="member-row" aria-pressed="${on}" data-key="${esc(m.key)}" onclick="app.setOverlay(${on ? "''" : 'this.dataset.key'})"
      aria-label="${esc(`${quoted(m.name)} on the map`)}"><span class="who-dot" aria-hidden="true"></span><span class="member-name">${esc(quoted(m.name))}</span>
      <span class="muted small member-stat">${esc(on ? 'on the map' : agreeText(memberStats(m, r)))}</span></button>${splitList(m, r)}</li>`;
}

// Invite to the party (the primary; with this view's answers), else a note.
function inviteRow(r) {
  if (!Object.keys(r.p).length) return '<div class="muted">Answer a debate first. An invite carries this view\'s answers.</div>';
  return `<div class="sheet-foot"><button type="button" class="send primary party-invite" onclick="app.invite(this)">Invite to the party</button><span class="muted send-note"></span></div>`;
}

// The sheet: the members, «Nobody on the map», Invite and the privacy line. With a member on the map,
// the colour key of the map.
function partySheetHTML(r) {
  const ms = partyMembers(), off = !overlayKey() || !overlayMember();
  const nobody = `<li><button type="button" class="member-row" aria-pressed="${off}" onclick="app.setOverlay('')">Nobody on the map</button></li>`;
  return `<div class="party-head"><h2 class="name" id="partyTitle">Party</h2>${closeX('app.closeParty()').replace('close-x"', 'close-x party-close"')}</div>
    ${ms.length ? `<ul class="party-list">${ms.map(m => memberRow(m, r)).join('')}${nobody}</ul>${off ? '' : OVERLAY_KEY}`
      : '<div class="muted party-empty">No one yet. Send an invite; when friends send theirs back, they show here.</div>'}
    ${inviteRow(r)}<div class="muted small">Stored only in this browser.</div>`;
}

// What the overlay's colours mean (the party sheet and the line when someone joins).
const OVERLAY_KEY = '<span class="overlay-key muted small"><span class="sw agree" aria-hidden="true"></span>agree <span class="sw split" aria-hidden="true"></span>split</span>';

// The dialog of the sheet, made on first use.
function partySheet() {
  let el = document.getElementById('partySheet');
  if (el) return el;
  el = Object.assign(document.createElement('dialog'), { id: 'partySheet', className: 'sheet' });
  el.setAttribute('aria-labelledby', 'partyTitle');
  document.body.append(el);
  return el;
}

// ---- The Menu's Party item and the overlay chip ----

// Makes the overlay chip in the tools bar (input.js): «Ben» on the map ✕.
function partyTools() {
  const legend = Object.assign(document.createElement('span'), { id: 'overlayLegend', hidden: true });
  document.getElementById('mapToggle').before(legend);
}

// The Menu's Party item with the number of members («Party (3)»), the Menu's dot while someone in a
// thread is new, and the overlay chip: the name opens the Party sheet, ✕ turns the overlay off.
function showParty() {
  const btn = document.getElementById('partyBtn'), legend = document.getElementById('overlayLegend'), n = partyMembers().length, m = overlayMember();
  if (!btn) return;
  btn.textContent = n ? `Party (${n})` : 'Party';
  document.querySelector('#viewMenu .menu-dot').hidden = !Object.values(loadThreads()).some(ps => Array.isArray(ps) && ps.some(p => p?.isNew));
  legend.hidden = !m;
  if (!m || legend.dataset.key === m.key + m.name) return;
  legend.dataset.key = m.key + m.name;
  legend.innerHTML = `<button type="button" class="ov-name" onclick="app.openParty()"><span class="sw friend" aria-hidden="true"></span>${esc(quoted(m.name))} on the map</button><button type="button" class="ov-x" onclick="app.setOverlay('')" aria-label="${esc(`Turn off the overlay of ${quoted(m.name)}`)}">✕</button>`;
}

// ---- The difference view: where a member and this view differ in one debate ----

// Why the answers of view x ({name, route, mine}) in debate d cannot all hold: a line and the steps; '' when they can.
function differWhy(d, x) {
  const k = x.mine ? debateContradictions(resultViewOf(x.route), d)[0] : heldContradictions(x.route).find(c => c.some(y => d.claims.includes(y.c)));
  if (!k) return '';
  const premises = x.mine ? partPremises(k) : k.map(y => ({ tree: x.route.signed(y), id: y.c, neg: y.neg }));
  return `<div class="alert differ-why">${esc(x.mine ? "This view's" : `${quoted(x.name)}'s`)} answers here contain a contradiction.${clashWhyFold(premises, 'Why?')}</div>`;
}

// The headline «Ana» vs this view, the debate's name, the grid (main split in bold), any contradiction,
// Send this comparison (the primary) and Open debate. Back goes to the Party sheet.
function differenceView(m, d, r) {
  const views = [{ name: 'This view', route: r, mine: true }, { name: m.name, route: m.route }];
  return `${back('Party', 'app.home(); app.openParty()')}<h1 class="name differ-head">${esc(quoted(m.name))} vs this view</h1>
    <div class="muted differ-debate">${esc(d.title)}</div>${splitGrid(d, views, groupSplit(d, views))}${views.map(x => differWhy(d, x)).join('')}
    <div class="lead-action">${sendButton(d, 'Send this comparison', 'sendComparison', 'primary')}</div>
    <div class="btns"><button type="button" onclick="app.openDebate('${d.id}')">Open debate</button></div>`;
}

// The two views of a comparison in debate d: member m's newest entry there, then this view's (round 38:
// Send this comparison sent the whole thread).
function comparisonPeople(m, d, r) {
  const theirs = m.entries.filter(([id]) => id === d.id).map(([, p]) => p).sort((a, b) => versionOf(a) - versionOf(b)).pop();
  return [theirs, myEntry(r, d)].filter(Boolean);
}

Object.assign(app, {
  // Send this comparison: a thread link of debate id with the member on the map and this view only.
  sendComparison(id, button) {
    const m = overlayMember();
    if (m) app.send(id, button, comparisonPeople(m, debateOf(id), route));
  },

  openParty() {
    const el = partySheet();
    el.innerHTML = partySheetHTML(route);
    if (!el.open) el.showModal();
  },

  closeParty() { partySheet().close(); },

  // Shows member key on the map (one at a time); '' turns the overlay off. The sheet closes and the map shows.
  setOverlay(key) {
    if (key) sessionStorage.atlasOverlay = key; else delete sessionStorage.atlasOverlay;
    if (partySheet().open) app.closeParty();
    showParty();
    map.lampCache = null;
    const ov = overlayState(ATLAS, route);
    if (!ov) return announce('Overlay off.');
    mapChoice = true;
    showMap();
    map.focusOn([], [...ov.friend]);
    const m = ov.member, said = `The map shows ${quoted(m.name)}: ${countText(ov.agree.size, 'debate', 'debates')} agreed, ${countText(ov.split.size, 'debate', 'debates')} split.`;
    announce(said);
  },

  // The difference view of debate id with the member on the map (or member key, which then goes on the map).
  openDifference(id, key = overlayKey()) {
    if (key !== overlayKey()) sessionStorage.atlasOverlay = key;
    if (partySheet().open) app.closeParty();
    const m = overlayMember(), d = byId[id];
    if (!m || !d) return app.home();
    Object.assign(ui, { debate: null, question: null, selected: null });
    map.focusOn([], [id]);
    map.glow([id]);
    app.show(differenceView(m, d, route), () => app.openDifference(id), '#/differ/' + id);
  },

  // Invite to party: the share sheet on touch screens, else a copy (as app.send).
  invite(button) {
    const link = inviteLink(route), note = button.nextElementSibling;
    if (!navigator.share || !matchMedia('(pointer: coarse)').matches) return app.copySend(link, note, INVITE_NOTE);
    navigator.share({ title: SITE_TITLE, url: link }).catch(e => e.name === 'AbortError' || app.copySend(link, note, INVITE_NOTE));
  },

  // An invite link: its people join the party; the first one who is not this view goes on the map.
  // Home shows the map with a line on top; a cut-off link says so.
  openInvite(t) {
    const stored = storeParty(t), keys = stored.filter(x => !x.mine).map(x => x.key);
    if (keys[0]) sessionStorage.atlasOverlay = keys[0];
    if (!stored.length && !t.cut) return app.openIncomplete();
    app.home();
    const ov = keys[0] && overlayState(ATLAS, route), m = ov?.member;
    const joined = m ? `${quoted(m.name)} joined.` : '';
    const text = [joined, t.cut ? inviteCutNote(t.name) : ''].filter(Boolean).join(' ');
    if (ov) map.focusOn([], [...ov.friend]);
    panel.insertAdjacentHTML('afterbegin', `<div class="alert soft party-joined${t.cut ? ' link-incomplete' : ''}">${esc(text)}${m ? ' ' + OVERLAY_KEY : ''}</div>`);
    announce(m ? `${joined} The map shows where ${quoted(m.name)} and this view agree and split.${t.cut ? ' ' + inviteCutNote(t.name) : ''}` : text);
  },
});
