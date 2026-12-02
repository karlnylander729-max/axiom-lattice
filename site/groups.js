// Group links: one link per Send (2026-12-02). The group server (server/worker.js: a Cloudflare
// Worker with D1) keeps one debate and the answers of everyone on the link.
//   d/<id>.html#g=<group id>     the group link (the stub page passes the hash on to index.html)
// Every Send makes a new group, puts this view's answers in it and shares its link, so two chats
// never see each other. When the server cannot be reached, Send says so (no other kind of link).
// A group shows only while its link is open (ui.group: a page of its debate, or a claim page); a
// debate opened from home has no group. On the link's page: questions first (the others' answers
// wait in a closed fold), then the comparison. This view's answers join the link as they are given
// there (2026-12-02: a friend who stopped at 5 of 7 shared nothing), and change on it only when an
// answer or the name changes while it is open, or by «Update this link». Changes made elsewhere stay
// off it: the link's page shows what it holds and says when this view's answers differ.
// Per person the server keeps: the browser id (pid: thread.js myThreadId), the name on that link,
// the answer code of the debate, the readings, a version (seconds since 2026-01-01, as threadVersion)
// and a per-browser key (localStorage.atlasGroupKey), sent only to the server.
// This browser keeps the groups it met: localStorage.atlasGroups = {group id: {debate, owner,
// people, myName, changed, left}}. owner: the token of a group made here; people: as last fetched;
// myName: this view's name on the link; changed: answers changed while the link was open, not yet
// put; left: this view removed its answers (they do not join again by themselves).

const GROUP_API = 'https://whale-groups.awhitewhale.workers.dev';
const GROUP_TIMEOUT = 6000;
const GROUP_PRIVACY = 'Anyone with the link can see the answers and names on it.';
const GROUP_APART = 'Each Send makes a new link. People on one link never see another link.';
const GROUP_SHARED = 'Your answers are shared with the people on this link.';
const GROUP_ADDING = 'Adding your answers to this link…';
const GROUP_NOT_SHARED = 'Your answers are not shared on this link.';
const GROUP_ALONE = 'No one else has answered on this link yet.';
const GROUP_FAIL = 'The link could not be reached. Try again later.';
const SEND_FAIL = 'The link could not be made: the server could not be reached. Try again later.';
const GROUP_GONE = 'This link no longer exists.';
const GROUP_STALE = 'Your answers changed since you sent this.';
const GROUP_WAIT = 700;  // ms after the last answer before it goes up: quick taps send one request

// Whether the group server can answer this page: it allows only the site's http(s) origins, so a
// copy opened from a file (and the test frame) does not wait for it.
function groupsLive() { return /^https?:$/.test(location.protocol); }

// ---- The server (every call resolves: {status, data}; status 0 when there is no answer in time) ----

function groupApi(method, path, body) {
  const stop = new AbortController(), timer = setTimeout(() => stop.abort(), GROUP_TIMEOUT);
  const init = { method, signal: stop.signal, ...body ? { headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) } : {} };
  return fetch(GROUP_API + path, init).then(res => res.json().catch(() => null).then(data => ({ status: res.status, data })))
    .catch(() => ({ status: 0, data: null })).finally(() => clearTimeout(timer));
}

const createGroup = debate => groupApi('POST', '/g', { debate });  // data: {id, owner}
const getGroup = id => groupApi('GET', '/g/' + id);  // data: {id, debate, people: [{pid, name, code, rd, v}]}
const putPerson = (id, entry) => groupApi('PUT', `/g/${id}/p`, entry);  // data: the group
const deletePerson = id => groupApi('DELETE', `/g/${id}/p/${myThreadId()}`, { key: myGroupKey() });  // data: the group
const deleteGroup = (id, owner) => groupApi('DELETE', '/g/' + id, { owner });

// One request at a time per group: openGroup and refreshGroup share it.
const groupLoads = {};
const fetchGroup = id => groupLoads[id] ||= getGroup(id).finally(() => delete groupLoads[id]);

// This browser's secret for its entries in groups (24 random characters), made on first use.
function myGroupKey() {
  if (!/^[a-z0-9]{24}$/.test(localStorage.atlasGroupKey || '')) {
    const abc = 'abcdefghijklmnopqrstuvwxyz0123456789';
    localStorage.atlasGroupKey = Array.from(crypto.getRandomValues(new Uint8Array(24)), b => abc[b % abc.length]).join('');
  }
  return localStorage.atlasGroupKey;
}

// This view's entry in group g of debate d: route r's answers in d, the readings, the name on that
// link (g.myName; else the saved name), the browser id, the version and the key; null without answers in d.
function groupEntry(r, d, g) {
  const code = debateCode(r, d);
  return code ? { pid: myThreadId(), name: cleanName(g?.myName ?? myViewName), code, rd: readingCode(d), v: parseInt(threadVersion(), 36), key: myGroupKey() } : null;
}

// ---- The groups met in this browser ----

function loadGroups() {
  try {
    const g = JSON.parse(localStorage.atlasGroups || '{}');
    return g && typeof g === 'object' ? g : {};
  } catch (e) { return {}; }
}

const saveGroups = gs => { localStorage.atlasGroups = JSON.stringify(gs); };

// Stores group g of the server ({id, debate, people}); extra: this browser's own fields (owner,
// myName, changed, left). Security review (2026-12-01): only an id of the server's form (it goes into
// the group link and the page's handlers).
function storeGroup(g, extra = {}) {
  if (!/^[a-z0-9]{10}$/.test(g?.id)) return;
  const gs = loadGroups();
  gs[g.id] = { ...gs[g.id], debate: g.debate, people: Array.isArray(g.people) ? g.people : [], ...extra };
  saveGroups(gs);
}

// Changes this browser's own fields of stored group gid.
function markGroup(gid, extra) {
  const g = loadGroups()[gid];
  if (g) storeGroup({ ...g, id: gid }, extra);
}

function removeGroup(id) {
  const gs = loadGroups();
  delete gs[id];
  saveGroups(gs);
}

// The group of the open link when it is debate id's ({id, debate, owner, people, …}); else null.
function currentGroup(id) {
  const g = ui.group && loadGroups()[ui.group];
  return g?.debate === id ? { ...g, id: ui.group } : null;
}

// Before a page (path) shows: an open link (a group, or an old thread link) stays open on the pages of
// its debate and on claim pages; any other page closes it.
function keepLinkContext(path) {
  const [kind, arg] = path.slice(2).split('/').map(urlDecode), d = ui.group ? loadGroups()[ui.group]?.debate : ui.thread;
  if (kind !== 'claim' && !(['debate', 'overview', 'essay'].includes(kind) && arg === d)) Object.assign(ui, { group: null, thread: null });
}

// After an answer changes while a link is open (not left by «Remove my answers»): the link takes the
// new answers GROUP_WAIT after the last change (syncGroup), so quick taps send one request.
const groupWaits = {};
function groupChanged() {
  const gid = ui.group, g = gid && loadGroups()[gid];
  if (!g || g.left) return;
  markGroup(gid, { changed: true });
  clearTimeout(groupWaits[gid]);
  groupWaits[gid] = setTimeout(() => { delete groupWaits[gid]; syncGroup(gid); }, GROUP_WAIT);
}

// Whether this browser's answers are in group g.
const inGroup = g => !!g?.people?.some(p => p.pid === myThreadId());

// This browser's answer code as group g holds it ('' when it is not on it).
const myLinkCode = g => String(g?.people?.find(p => p.pid === myThreadId())?.code || '');

// The answers of route r to debate d as the open link g shows them to the others: what g holds of this
// browser, else r (not on the link yet).
const myLinkRoute = (g, d, r) => inGroup(g) ? decodeRoute(myLinkCode(g)) : r;

// Whether route r's answers to d differ from what link g holds: changed elsewhere (a change made on the
// link is on its way: changed). The order of a code's parts does not matter.
const sameCode = (a, b) => a.split('.').sort().join('.') === b.split('.').sort().join('.');
const linkStale = (g, d, r) => inGroup(g) && !g.changed && !sameCode(myLinkCode(g), debateCode(r, d));

// The version of a server entry as thread entries hold it (six base-36 digits).
const groupVersion = n => Number.isInteger(n) && n >= 0 ? n.toString(36).padStart(6, '0') : undefined;

// The people of group g as thread entries ({name, code, id, rd, v}); answers outside its debate
// and readings of other words drop out (thread.js debateEntry).
function groupEntries(g) {
  const d = debateOf(g.debate);
  if (!d || !Array.isArray(g.people)) return [];
  const entry = p => debateEntry(d, { name: cleanName(p.name), id: p.pid, rd: p.rd || '', v: groupVersion(p.v) }, decodeRoute(String(p.code || '')));
  return g.people.map(entry).filter(Boolean);
}

// The others in group g: everyone but this view (isMine), with their names (unnamed: the label of
// their browser id) and routes, as thread.js threadOthers gives them.
function groupOthers(g) {
  const others = groupEntries(g).filter(p => !isMine(p)), names = entryNames(others);
  return others.map((p, i) => ({ name: names[i], route: decodeRoute(p.code), isNew: false, rd: p.rd || '' }));
}

// "«Ana»", "«Ana» and «Ben»", "«Ana» and 2 others".
const groupPeopleText = xs => xs.length > 2 ? `${quoted(xs[0].name)} and ${xs.length - 1} others` : peopleText(xs);

const groupLink = (debate, gid) => stubUrl(debate) + '#g=' + gid;

// The group id of a link's hash (#g=<10 characters>), else null.
const parseGroup = hash => hash.match(/^#g=([a-z0-9]{10})$/)?.[1] || null;

// The link's part of the result page (thread.js threadPayoff): whether this view's answers are on it,
// the name it shows there (only while they are), and what can be done: copy the link, remove the
// answers (or share them again), and for the link's maker, delete it.
function groupAction(d, g, r) {
  const mine = inGroup(g), line = mine ? GROUP_SHARED : g.left ? GROUP_NOT_SHARED : GROUP_ADDING;
  const own = mine ? `<button type="button" class="quiet group-leave" onclick="app.leaveGroup('${g.id}')">Remove my answers</button>`
    : g.left ? `<button type="button" class="quiet group-rejoin" onclick="app.rejoinGroup()">Share my answers again</button>` : '';
  const end = g.owner ? `<button type="button" class="quiet group-end" onclick="app.endGroup('${g.id}')">Delete this link</button>` : '';
  const stale = linkStale(g, d, r) ? `<div class="quiet-row group-stale"><span class="muted">${GROUP_STALE}</span>
    <button type="button" class="quiet group-update" onclick="app.updateGroup('${g.id}')">Update this link</button></div>` : '';
  return `<div class="group-box"><div class="muted group-shared">${line}</div>${stale}${mine ? groupNameField(g) : ''}
    <div class="quiet-row group-row"><button type="button" class="quiet group-copy" onclick="app.copyGroupLink('${d.id}', this)">Copy this link</button>${own}${end}<span class="muted send-note"></span></div></div>`;
}

// This view's name on link g: a change goes to that link only.
const groupNameField = g => `<div class="share-row group-name"><label for="groupName">Your name on this link</label>
  <input id="groupName" class="search" maxlength="${NAME_MAX}" value="${esc(g.myName ?? myViewName)}" onchange="app.renameInGroup('${g.id}', this.value)"></div>`;

// Round 43: while a new group is made (up to GROUP_TIMEOUT when the server cannot be reached; on a phone the
// plain link came after 6 s of nothing) the button reads «Sending…» and is busy (not disabled: the focus stays on
// it; sendGroup ignores a second press meanwhile). Resolves to what promise p gives, the button as before.
function whileSending(button, p) {
  const label = button.textContent;
  button.textContent = 'Sending…';
  button.setAttribute('aria-busy', 'true');
  return p.finally(() => {
    button.textContent = label;
    button.removeAttribute('aria-busy');
  });
}

// The note after a button says text (and the screen reader too).
function sayNote(note, text) {
  note.textContent = text;
  announce(text);
}

// Shows the page again without a new history entry (the address keeps a group link).
function redraw() {
  nav.popping = true;
  try { app.view(); } finally { nav.popping = false; }
}

// Fetches debate id's current group again (the people may have changed since); the debate's page
// shows the change while it is on screen.
function refreshGroup(id) {
  const g = currentGroup(id);
  if (!g || !groupsLive() || groupLoads[g.id]) return;
  fetchGroup(g.id).then(res => {
    if (res.status === 404) removeGroup(g.id);
    else if (res.status === 200 && JSON.stringify(res.data.people) !== JSON.stringify(g.people)) storeGroup(res.data);
    else return;
    if (ui.debate?.id === id && pageKind(app.path) === 'debate' && !ui.pending?.open) redraw();  // not over a clash page (it would undo the answer)
  });
}

// The answers of this view go up to link gid: the first time (not after Remove my answers), or after a
// change made while the link was open. One request at a time; a change made while it was on its way
// goes up after it. A result page on screen shows the link's new state.
const groupSyncs = {};
function syncGroup(gid) {
  const g = loadGroups()[gid], d = g && byId[g.debate], me = d && !g.left && (g.changed || !inGroup(g)) && groupEntry(route, d, g);
  if (!me || !groupsLive() || groupSyncs[gid]) return;
  return groupSyncs[gid] = app.putMine(gid, me).then(ok => {
    delete groupSyncs[gid];
    const now = groupEntry(route, d, loadGroups()[gid]), again = ok && now && (now.code !== me.code || now.name !== me.name);
    if (ok) markGroup(gid, { changed: again });
    if (again) return syncGroup(gid);
    if (ui.group === gid && pageKind(app.path) === 'debate' && panel.querySelector('.thread-payoff') && !ui.pending?.open) redraw();
    if (!ok) toast(GROUP_FAIL);
  });
}

Object.assign(app, {
  // Send: a new group for debate d with this view's answers in it, then its link. Send now (no answers yet):
  // the group starts empty and stays open (ui.group), so the answers join it once the debate is finished.
  // A second press while sending does nothing; when the server cannot be reached, the note says so.
  // A phone that refuses the share sheet after the wait gets a copy (thread.js shareLink).
  sendGroup(d, button) {
    const note = button.nextElementSibling;
    if (!groupsLive()) return Promise.resolve(sayNote(note, SEND_FAIL));  // a copy opened from a file: no server
    if (button.getAttribute('aria-busy')) return Promise.resolve();
    return whileSending(button, createGroup(d.id).then(res => {
      if (res.status !== 201 || !res.data?.id) return null;
      const gid = res.data.id, me = groupEntry(route, d, null);
      storeGroup({ id: gid, debate: d.id, people: [] }, { owner: res.data.owner, myName: cleanName(myViewName) });
      if (!me) ui.group = gid;  // Send now: the link stays open, so the answers join it when the debate is finished here
      return me ? app.putMine(gid, me).then(ok => ok && gid) : gid;
    })).then(gid => gid ? app.shareLink(d, groupLink(d.id, gid), note) : sayNote(note, SEND_FAIL));
  },

  // Puts entry me into group gid; resolves to whether the server took it (the group is stored).
  putMine(gid, me) {
    return putPerson(gid, me).then(res => {
      if (res.status !== 200 || !res.data?.id) return false;
      storeGroup(res.data);
      return true;
    });
  },

  copyGroupLink(id, button) {
    if (currentGroup(id)) app.copySend(groupLink(id, ui.group), button.parentElement.querySelector('.send-note'));
  },

  // «Your name on this link»: the name changes on this link only.
  renameInGroup(gid, name) {
    markGroup(gid, { myName: cleanName(name), changed: true });
    syncGroup(gid);
  },

  // «Update this link»: this view's answers now (changed elsewhere) replace what the link holds.
  updateGroup(gid) {
    markGroup(gid, { changed: true });
    syncGroup(gid);
  },

  // «Remove my answers» (the key proves the entry is this browser's); they stay off until «Share my answers again».
  leaveGroup(gid) {
    return deletePerson(gid).then(res => {
      if (res.status !== 200 || !res.data?.id) return toast(GROUP_FAIL);
      storeGroup(res.data, { left: true });
      redraw();
      toast('Your answers left this link.');
    });
  },

  rejoinGroup() {
    markGroup(ui.group, { left: false });
    syncGroup(ui.group);
  },

  // «Delete this link» (its maker only: the owner token), for everyone on it.
  endGroup(gid) {
    const g = loadGroups()[gid];
    if (!g?.owner || !confirm('Delete this link for everyone on it?')) return Promise.resolve();
    return deleteGroup(gid, g.owner).then(res => {
      if (res.status !== 200 && res.status !== 404) return toast(GROUP_FAIL);
      removeGroup(gid);
      ui.group = null;
      redraw();
      toast('Link deleted.');
    });
  },

  // A group link (#g=<id>): the link opens (ui.group) on its debate at once (the stored copy, else the
  // stub page's ?d=), then the group fresh from the server, shown in place while the page is the same.
  openGroup(gid) {
    const known = loadGroups()[gid], load = groupLoads[gid] = getGroup(gid), debate = known?.debate || STUB_DEBATE;
    if (!known && byId[debate]) storeGroup({ id: gid, debate, people: [] });
    ui.group = gid;
    app.showGroup(debate, inGroup(known));
    const path = app.path;
    return load.then(res => {
      if (res.status === 200 && res.data?.id === gid) storeGroup(res.data);
      if (res.status === 404) removeGroup(gid);
      const g = loadGroups()[gid], line = res.status === 404 ? GROUP_GONE : res.status === 200 ? '' : GROUP_FAIL;
      if (app.path !== path || !line && JSON.stringify(g.people) === JSON.stringify(known?.people)) return;
      ui.group = g ? gid : null;
      nav.popping = true;
      try { app.showGroup(g?.debate || debate, inGroup(g)); } finally { nav.popping = false; }
      if (!line) return;
      panel.insertAdjacentHTML('afterbegin', `<div class="alert soft link-incomplete">${esc(line)}</div>`);
      announce(line);
    }).finally(() => delete groupLoads[gid]);
  },

  // Debate id of the open link: the comparison (the result page) when this browser is on it (mine),
  // else the debate's first open claim.
  showGroup(id, mine) {
    if (!byId[id]) return app.home();
    if (!mine) return app.openDebate(id);
    app.enter('#/debate/' + id);
    markOpened(id);
    Object.assign(ui, { debate: byId[id], clash: null, selected: null });
    app.finish();
  },
});
