// Live groups: one link per group. The group server (server/worker.js: a Cloudflare Worker with
// D1) keeps one debate and the answers of everyone who added theirs through the group's link.
//   d/<id>.html#g=<group id>     the group link (the stub page passes the hash on to index.html)
// Send on a debate makes this browser's group for it (if none yet), puts this view's answers and
// shares the group link. When the server cannot be reached, Send gives the thread link (#t=,
// thread.js) as before. Opening a group link fetches the group fresh. Questions first: the others'
// answers wait in the closed fold of the debate's line (as in threads). On the result page, the
// comparison of everyone and «Add my answers to the group» (explicit consent). A browser already in
// the group sees the comparison at once. A thread link of a debate puts its groups aside, so old
// links work as before.
// Per person the server keeps: the browser id (pid: thread.js myThreadId), the saved name, the
// answer code of the debate, the readings, a version (seconds since 2026-01-01, as threadVersion)
// and a per-browser key (localStorage.atlasGroupKey), sent only to the server.
// This browser keeps the groups it met: localStorage.atlasGroups = {group id: {debate, owner,
// people, at}}. owner: the token of a group made here; people: as last fetched; at: when the group
// became its debate's current group (0: put aside by a thread link).

const GROUP_API = 'https://whale-groups.awhitewhale.workers.dev';
const GROUP_TIMEOUT = 6000;
const GROUP_PRIVACY = 'Answers and the name are stored with this group link. Anyone with the link can see them.';
const PLAIN_NOTE = 'Copied as a plain link: the group could not be reached.';
const PLAIN_SENT = 'Sent as a plain link: the group could not be reached.';
const GROUP_ALONE = 'Added. The comparison shows here once others add theirs.';
const GROUP_FAIL = 'The group could not be reached. Try again later.';
const GROUP_MISSED = 'Copied. These answers did not reach the group. Press Send again.';
const GROUP_GONE = 'This group no longer exists.';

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

// This view's entry in debate d's group: route r's answers in d (as thread entries), the readings,
// the saved name, the browser id, the version and the key; null without answers in d.
function groupEntry(r, d) {
  const code = debateCode(r, d);
  return code ? { pid: myThreadId(), name: cleanName(myViewName), code, rd: readingCode(d), v: parseInt(threadVersion(), 36), key: myGroupKey() } : null;
}

// ---- The groups met in this browser ----

function loadGroups() {
  try {
    const g = JSON.parse(localStorage.atlasGroups || '{}');
    return g && typeof g === 'object' ? g : {};
  } catch (e) { return {}; }
}

const saveGroups = gs => { localStorage.atlasGroups = JSON.stringify(gs); };

// Stores group g of the server ({id, debate, people}); extra: {owner} of a group made here, {at} to
// make it its debate's current group. Security review (2026-12-01): only an id of the server's form
// (it goes into the group link and the ⋯ items' handlers).
function storeGroup(g, extra = {}) {
  if (!/^[a-z0-9]{10}$/.test(g?.id)) return;
  const gs = loadGroups();
  gs[g.id] = { at: 0, ...gs[g.id], debate: g.debate, people: Array.isArray(g.people) ? g.people : [], ...extra };
  saveGroups(gs);
}

// A time for «at» later than every stored one (two groups opened in one millisecond stay in order).
const nextAt = () => Math.max(Date.now(), ...Object.values(loadGroups()).map(g => (g?.at || 0) + 1));

function removeGroup(id) {
  const gs = loadGroups();
  delete gs[id];
  saveGroups(gs);
}

// The current group of debate id ({id, debate, owner, people, at}): the one that became current
// last; null when there is none, or a thread link of the debate came later. groupFence: {debate:
// time} of a group link opened on this load; groups of the debate that became current before it do
// not show (round 39: a gone group's link showed another stored group of the debate).
const groupFence = {};
function currentGroup(id) {
  const [gid, g] = Object.entries(loadGroups()).filter(([, x]) => x?.debate === id && x.at > 0 && x.at >= (groupFence[id] || 0)).sort((a, b) => a[1].at - b[1].at).pop() || [];
  return gid ? { ...g, id: gid } : null;
}

// A thread link of debate id puts the debate's groups aside: its page shows the thread.
function asideGroups(id) {
  const gs = loadGroups();
  Object.values(gs).filter(g => g?.debate === id).forEach(g => { g.at = 0; });
  saveGroups(gs);
}

// Whether this browser's answers are in group g.
const inGroup = g => !!g?.people?.some(p => p.pid === myThreadId());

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

// Whether Send on debate d goes through a group: the server can answer, and d has a current group,
// or no thread of others (a thread's Send keeps its thread link). With no answers in d (Send now), the
// group starts without this view's answers.
const sendsToGroup = d => groupsLive() && (!!currentGroup(d.id) || !threadOthers(d.id).length);

// Debate d's current group, made on the server when there is none yet (round 40: only on a Send
// press, not when the sheet opens). Resolves to the group, or null when the server cannot be
// reached. One request at a time per debate. A new group redraws the page's ⋯ items («Delete this group»).
const groupStarts = {};
function startGroup(d) {
  if (currentGroup(d.id)) return Promise.resolve(currentGroup(d.id));
  return groupStarts[d.id] ||= createGroup(d.id).then(res => {
    delete groupStarts[d.id];
    if (res.status === 201 && res.data?.id) storeGroup({ id: res.data.id, debate: d.id, people: [] }, { owner: res.data.owner, at: nextAt() });
    redrawMenu(d);
    return currentGroup(d.id);
  });
}

// The ⋯ items of debate d on the page, made again (overview.js debateMenu) while the menu is closed.
function redrawMenu(d) {
  const old = panel.querySelector('#dm-' + d.id), t = document.createElement('template');
  if (!old) return;
  t.innerHTML = debateMenu(d, panel.querySelector('.claim.ask') ? ui.question : null);  // a question page names its claim
  old.replaceWith(t.content.querySelector('.popover'));
}

// The group's part of the result page (thread.js threadPayoff): before this view is in group g,
// the name field (in a box), then the primary «Add my answers to the group» and the privacy line
// (round 40: the name before the button that sends it); after, quiet «Update my answers» and
// «Copy the group link». Round 42: «Update my answers» opens the name field and «Update» in place, so a
// person in the group can change the name others see.
function groupAction(d, g) {
  const note = '<span class="muted send-note"></span>', box = 'group-edit-' + d.id;
  if (inGroup(g)) return `<div class="quiet-row group-row">${revealButton(box, 'Update my answers')}
    <button type="button" class="quiet group-copy" onclick="app.copyGroupLink('${d.id}', this)">Copy the group link</button>${note}</div>
    <div class="nuance group-edit" id="${box}" hidden><div class="share-row group-name">${nameField()}</div>
    <button type="button" class="primary group-update" onclick="app.addToGroup('${d.id}', this)">Update</button>${note}</div>`;
  return `<div class="share-row group-name">${nameField()}</div>
    <button type="button" class="primary group-add" onclick="app.addToGroup('${d.id}', this)">Add my answers to the group</button>${note}
    <div class="muted small group-privacy">${GROUP_PRIVACY}</div>`;
}

// The ⋯ items of debate d with a current group (overview.js debateMenu; item: its button maker).
function groupMenuItems(d, item) {
  const g = currentGroup(d.id);
  if (!g) return '';
  return (inGroup(g) ? item(`app.leaveGroup('${g.id}')`, 'Remove my answers from this group') : '') + (g.owner ? item(`app.endGroup('${g.id}')`, 'Delete this group') : '');
}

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

// After Add or Update (round 40: said only to screen readers before): text in the group row's note,
// else (alone in the group: the result keeps «Send to a friend») in a note after the result's primary.
// said: the words for the screen reader.
function groupDone(text, said) {
  const row = panel.querySelector('.group-row .send-note'), lead = panel.querySelector('.payoff .lead-action, .thread-payoff .lead-action');
  if (!row) lead?.insertAdjacentHTML('beforeend', '<span class="muted send-note group-done"></span>');
  const note = row || panel.querySelector('.group-done');
  if (note) note.textContent = text;
  announce(said);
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

Object.assign(app, {
  // Send through debate d's group. A known group: its link at once, then this view's answers go up.
  // Else the group is made on this press (round 40: not when the sheet opens) and the answers go up
  // first; when that fails, the thread link (#t=). No answers in d (Send now): the group's link alone.
  // A phone that refuses the share sheet after the wait gets a copy (thread.js shareLink).
  sendGroup(d, button) {
    const note = button.nextElementSibling, me = groupEntry(route, d), g = currentGroup(d.id);
    const share = x => app.shareLink(d, groupLink(d.id, x.id), note);
    if (g) {
      share(g);
      return me ? app.putMine(g.id, me).then(ok => ok || sayNote(note, GROUP_MISSED)) : Promise.resolve();
    }
    if (button.getAttribute('aria-busy')) return Promise.resolve();  // a second press while sending
    return whileSending(button, startGroup(d).then(x => x && (me ? app.putMine(x.id, me).then(ok => ok && x) : x)))
      .then(x => x ? share(x) : app.sendThread(d, button, sendPeople(route, d), PLAIN_NOTE));
  },

  // Puts entry me into group gid; resolves to whether the server took it (the group is stored).
  putMine(gid, me) {
    return putPerson(gid, me).then(res => {
      if (res.status !== 200 || !res.data?.id) return false;
      storeGroup(res.data);
      return true;
    });
  },

  // «Add my answers to the group» and «Update my answers»: this view's answers into debate id's group.
  addToGroup(id, button) {
    const g = currentGroup(id), me = groupEntry(route, byId[id]), note = button.parentElement.querySelector('.send-note'), was = inGroup(g);
    if (!g || !me) return Promise.resolve();
    return app.putMine(g.id, me).then(ok => {
      if (!ok) return sayNote(note, GROUP_FAIL);
      redraw();
      const alone = !groupOthers(currentGroup(id) || g).length;  // round 42: say what comes next
      groupDone(was ? 'Updated.' : alone ? GROUP_ALONE : 'Added.', was ? 'Answers updated.' : 'Answers added to the group.');
    });
  },

  copyGroupLink(id, button) {
    const g = currentGroup(id);
    if (g) app.copySend(groupLink(id, g.id), button.parentElement.querySelector('.send-note'));
  },

  // ⋯ → Remove my answers from this group (the key proves the entry is this browser's).
  leaveGroup(gid) {
    return deletePerson(gid).then(res => {
      if (res.status !== 200 || !res.data?.id) return toast(GROUP_FAIL);
      storeGroup(res.data);
      redraw();
      toast('Your answers left the group.');
    });
  },

  // ⋯ → Delete this group (the group's maker only: the owner token), for everyone in it.
  endGroup(gid) {
    const g = loadGroups()[gid];
    if (!g?.owner || !confirm('Delete this group for everyone in it?')) return Promise.resolve();
    return deleteGroup(gid, g.owner).then(res => {
      if (res.status !== 200 && res.status !== 404) return toast(GROUP_FAIL);
      removeGroup(gid);
      redraw();
      toast('Group deleted.');
    });
  },

  // A group link (#g=<id>): the group's debate at once (the stored copy, else the stub page's ?d=),
  // then the group fresh from the server, shown in place while the page is the same.
  openGroup(gid) {
    const known = loadGroups()[gid], load = groupLoads[gid] = getGroup(gid);  // refreshGroup waits for it
    groupFence[known?.debate || STUB_DEBATE] = nextAt();  // only this group of the debate shows (or none: gone)
    if (known) storeGroup({ ...known, id: gid }, { at: nextAt() });
    app.showGroup(known?.debate || STUB_DEBATE, inGroup(known));
    const path = app.path;
    return load.then(res => {
      if (res.status === 200 && res.data?.id === gid) storeGroup(res.data, { at: nextAt() });
      if (res.status === 404) removeGroup(gid);
      const g = loadGroups()[gid], line = res.status === 404 ? GROUP_GONE : g ? '' : GROUP_FAIL;
      if (app.path !== path || !line && JSON.stringify(g.people) === JSON.stringify(known?.people)) return;
      nav.popping = true;
      try { app.showGroup(g?.debate || known?.debate || STUB_DEBATE, inGroup(g)); } finally { nav.popping = false; }
      if (!line) return;
      panel.insertAdjacentHTML('afterbegin', `<div class="alert soft link-incomplete">${esc(line)}</div>`);
      announce(line);
    }).finally(() => delete groupLoads[gid]);
  },

  // Debate id of a group: the comparison (the result page) when this browser is in the group (mine),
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
