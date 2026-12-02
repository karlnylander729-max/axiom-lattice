// Class mode, for a teacher, with no server. The views come from pasted shared links (one per
// line, an optional name first) or from a class link: #class=<base64url of [[route code, name?], …]>.
// For one debate (or all): a tally per claim, the most divisive claims, the students grouped
// by position, and pairs who disagree for pair work (each student once).

// One pasted line → its entries [{name, code}]; null without a route or thread.
// "Anna: https://…#route=…": one entry; without a name before the link, the view's own name from
// the link (name=…), if any. A thread link of Send (#t=…, thread.js) gives all its people
// (round 34; before, only the newest), marked thread; a name before it names the newest: the sender.
function classLine(line) {
  const t = line.match(/#t=\S+/), people = t && parseThread(t[0])?.people;
  if (people?.length) {
    const own = line.slice(0, t.index).replace(/\S*$/, '').replace(/[\s:,;–-]+$/, '').trim();
    return people.map((p, i) => ({ ...p, name: (i === people.length - 1 && own) || p.name, thread: true }));
  }
  const m = line.match(/[#&?]route=([^&\s]+)/), name = line.match(/[#&?]name=([^&\s]+)/);
  if (!m) return null;
  const before = line.slice(0, line.search(/\S*[#&?]route=/)).replace(/[\s:,;–-]+$/, '').trim();
  return [{ name: before || (name ? cleanText(urlDecode(name[1]), NAME_MAX) : ''), code: urlDecode(m[1]) }];
}

// The entries of the pasted text, each person once: the answers of a later entry of the same person
// (thread.js samePerson: the name, else the browser id or, between thread entries, the answers) merge
// into the earlier one's, claim by claim, the later answer winning (round 35: threads of two debates
// with the same people kept only the last debate). Unnamed shared views (#route=) never merge: two
// students may give the same answers. Unnamed thread people take the thread's labels (entryNames).
function classLines(text) {
  const out = [];
  for (const x of text.split('\n').flatMap(l => classLine(l) || [])) {
    const i = out.findIndex(p => (x.name || (x.thread && p.thread)) && samePerson(p, x));
    if (i < 0) out.push(x); else out[i] = { ...x, code: mergeCodes(out[i].code, x.code), rd: [x.rd, out[i].rd].filter(Boolean).join('_') };
  }
  const loose = out.filter(p => p.thread && !p.name), labels = entryNames(loose);
  return out.map(p => ({ name: p.name || (p.thread ? labels[loose.indexOf(p)] : ''), code: p.code, ...p.rd ? { rd: p.rd } : {} }));
}

// Two route codes as one: every answer of both, b's answer where both answer a claim.
function mergeCodes(a, b) {
  const entries = code => encodeRoute(decodeRoute(code)).split('.').filter(Boolean);
  return [...new Map([...entries(a), ...entries(b)].map(e => [e.split(':')[0], e])).values()].join('.');
}

// A class link's rows: [code, name?, readings?] (readings: thread.js, round 37).
const encodeClass = entries => toB64url(entries.map(e => e.rd ? [e.code, e.name || '', e.rd] : e.name ? [e.code, e.name] : [e.code]));

function decodeClass(code) {
  try {
    const rows = fromB64url(code);
    return rows.filter(x => Array.isArray(x) && typeof x[0] === 'string')
      .map(([c, name, rd]) => ({ name: cleanText(name || '', NAME_MAX), code: c, ...typeof rd === 'string' && rd ? { rd } : {} }));
  } catch (e) { return []; }
}

// Students {label, route, rd}: the teacher's name for each, else "Student 1", "Student 2", …; rd: their
// readings of contested words ('' without any).
const classStudents = entries => entries.map((e, i) => ({ label: e.name || `Student ${i + 1}`, route: decodeRoute(e.code), rd: e.rd || '' }));

// The five answer groups, in order. A credence falls in the first group whose test it passes.
const TALLY = [['accepted', p => p > 0.8], ['leaning towards', p => p > 0.5], ['undecided', p => p === 0.5],
  ['leaning against', p => p >= 0.2], ['rejected', () => true]];
const tallyGroup = p => TALLY.findIndex(([, test]) => test(p));

// For claim c: counts per answer group (TALLY order), the students in each, and the number without an answer.
function classTally(students, c) {
  const counts = TALLY.map(() => 0), who = TALLY.map(() => []);
  let none = 0;
  for (const s of students) {
    if (!s.route.decided(c)) { none++; continue; }
    const g = tallyGroup(s.route.p[c]);
    counts[g]++;
    who[g].push(s.label);
  }
  return { c, counts, who, none };
}

// Students for (accepted or leaning towards) and against (leaning against or rejected).
const forOf = t => [...t.who[0], ...t.who[1]];
const againstOf = t => [...t.who[3], ...t.who[4]];

// Claims with students on both sides, closest to an even split first; on a tie, more students first.
function divisiveClaims(students, claims) {
  const gap = t => Math.abs(forOf(t).length - againstOf(t).length) / (forOf(t).length + againstOf(t).length);
  const size = t => forOf(t).length + againstOf(t).length;
  return claims.map(c => classTally(students, c)).filter(t => forOf(t).length && againstOf(t).length)
    .sort((x, y) => gap(x) - gap(y) || size(y) - size(x));
}

// The tallies of ts on which some student of group g is for and another against.
const splitIn = (g, ts) => ts.filter(t => g.some(s => forOf(t).includes(s.label)) && g.some(s => againstOf(t).includes(s.label)));

// Pair work (round 36: one pair came back on every claim): each student who answered once, greedy by
// disagreement. The pair that splits on the most claims of ts goes first (ties: names in alphabetical
// order), then the next pair of students left, and so on. With an odd count, the last student joins
// the group it splits with most. Each group's names in alphabetical order.
function pairGroups(students, ts) {
  const byName = [...students].sort((a, b) => a.label.localeCompare(b.label)), n = g => splitIn(g, ts).length;
  const pairs = byName.flatMap((a, i) => byName.slice(i + 1).map(b => ({ g: [a, b], n: n([a, b]) }))).sort((x, y) => y.n - x.n);
  const used = new Set(), groups = [];
  for (const { g } of pairs) {
    if (g.some(s => used.has(s))) continue;
    groups.push(g);
    g.forEach(s => used.add(s));
  }
  const left = byName.find(s => !used.has(s));
  if (left && groups.length) groups.reduce((b, g) => n([...g, left]) > n([...b, left]) ? g : b).push(left);
  return groups;
}

// Where a student stands in debate d, as a group label: the one landing sentence (progress.js
// landingText, round 36); "No answers" without any, "No position yet" while positions stay open.
function clusterLabel(r, d) {
  if (!d.claims.some(c => r.decided(c))) return 'No answers';
  const st = standing(r, d);
  return st.comp.length > 1 && !hasContradiction(r, d) ? 'No position yet' : landingText(r, d, true);
}

// The students grouped by where they stand in debate d: [{label, names}], positions by size first.
function classClusters(students, d) {
  const groups = new Map(), add = (key, name) => groups.set(key, [...(groups.get(key) || []), name]);
  for (const s of students) add(clusterLabel(s.route, d), s.label);
  const last = ['No position yet', 'Contains a contradiction', 'No named position', 'No answers'], rank = k => last.indexOf(k);
  return [...groups].map(([label, names]) => ({ label, names }))
    .sort((x, y) => rank(x.label) - rank(y.label) || y.names.length - x.names.length);
}

// Claims to show: those of debate d, or (all debates) every claim some student answered, most answered first.
function classClaims(students, d) {
  if (d) return d.claims;
  const n = c => students.filter(s => s.route.decided(c)).length;
  return Object.keys(ATLAS.claims).filter(c => n(c)).sort((x, y) => n(y) - n(x));
}

// ---- Views ----

const TALLY_CLASS = ['a', 'a2', 'u', 'r2', 'r'];

// A small stacked bar of the counts, then the counts in words (zeros left out).
function tallyBar(t) {
  const total = t.counts.reduce((a, b) => a + b, 0) + t.none;
  const bar = t.counts.map((n, i) => n ? `<span class="${TALLY_CLASS[i]}" style="width: ${100 * n / total}%"></span>` : '').join('');
  const words = [...t.counts.map((n, i) => n ? `${TALLY[i][0]} ${n}` : ''), t.none ? `no answer ${t.none}` : ''].filter(Boolean);
  return `<div class="tally">${bar}</div><div class="muted">${words.join(' · ')}</div>`;
}

const tallyRow = t => `<div class="def">${esc(claimText(t.c))}${t.mixed ? MIXED_BADGE : ''}${tallyBar(t)}</div>`;

// "Anna – Ben: they split on 3 claims, for example «A»." (ts: the divisive claims, most divisive first).
function pairsRow(g, ts) {
  const split = splitIn(g, ts), names = g.map(s => s.label).join(' – ');
  const how = split.length ? `they split on ${countText(split.length, 'claim', 'claims')}, for example ${quoted(claimText(split[0].c))}` : 'no claim splits them yet';
  return `<div class="def pair">${esc(`${names}: ${how}.`)}</div>`;
}

// Pair work for the students who answered some of the claims: every one in one group (pairGroups).
function pairWork(students, claims) {
  const ts = divisiveClaims(students, claims), who = students.filter(s => claims.some(c => s.route.decided(c)));
  return pairGroups(who, ts).map(g => pairsRow(g, ts)).join('');
}

// One line per group, exact matches as near ones (round 35): "Matches «X» (1): Eli".
function clusterRows(students, d) {
  const head = g => `<b>${esc(g.label)}</b>`;
  const names = g => [...g.names].sort((x, y) => x.localeCompare(y)).map(esc).join(', ');
  const one = g => row('◇', 'muted', `${head(g)} <span class="muted">(${g.names.length}): ${names(g)}</span>`);
  return classClusters(students, d).map(one).join('');
}

// Positions reached: for one debate, or for each debate some student answered.
function classPositions(students, d) {
  if (d) return clusterRows(students, d) + unnamedNote(students.some(s => offNamed(s.route, d)));
  const answered = x => students.some(s => x.claims.some(c => s.route.decided(c) && ATLAS.claims[c].home === x.id));
  const one = x => `<div class="def"><b>${esc(x.title)}</b>${clusterRows(students, x)}</div>`;
  const list = ATLAS.debates.filter(answered);
  return list.slice(0, 5).map(one).join('') + moreFold(list.slice(5), one) +
    unnamedNote(students.some(s => list.some(x => offNamed(s.route, x))));
}

// The words the students read differently (thread.js mixedWords) in debate d, or in every debate some
// student answered: {lines, claims}: a line per word (each word once) and the claims that use them.
function classReadings(students, d) {
  const xs = students.map(s => ({ name: s.label, rd: s.rd })), seen = new Set(), claims = new Set();
  const lines = (d ? [d] : classDebates(students)).map(x => {
    const ws = mixedWords(x, xs);
    mixedClaims(x, ws).forEach(c => claims.add(c));
    return mixedLines(ws.filter(w => !seen.has(w.k) && seen.add(w.k)), xs);
  }).join('');
  return { lines, claims };
}

// The most divisive claims: the top 3 (round 35), hidden when they would repeat every claim above.
// Votes on a claim with a word the students read differently say «mixed readings» (round 37).
function classResults(students, d) {
  const claims = classClaims(students, d), read = classReadings(students, d);
  const tallies = claims.map(c => ({ ...classTally(students, c), mixed: read.claims.has(c) }));
  const split = divisiveClaims(students, claims).slice(0, 3).map(t => ({ ...t, mixed: read.claims.has(t.c) }));
  const most = split.length && split.length === claims.length ? ''
    : section('Claims with the most disagreement', split.map(tallyRow).join('') || '<div class="muted">No claim splits the class yet.</div>');
  return `${section('Votes per claim', read.lines + tallies.slice(0, 12).map(tallyRow).join('') + moreFold(tallies.slice(12), tallyRow))}
    ${most}
    ${section('Positions reached', classPositions(students, d))}
    ${section('Pair work', pairWork(students, claims))}`;
}

// The number of students who answered every claim of debate d.
const fullCount = (students, d) => students.filter(s => d.claims.every(c => s.route.decided(c))).length;

// Every debate some student answered: most students with all its claims answered first.
function classDebates(students) {
  const used = ATLAS.debates.filter(d => students.some(s => d.claims.some(c => s.route.decided(c))));
  return used.map(d => [d, fullCount(students, d)]).sort((a, b) => b[1] - a[1]).map(([d]) => d);
}

// The debate the class view opens on: the one most students answered fully; else all debates ('').
function defaultClassDebate(entries) {
  const students = classStudents(entries), d = classDebates(students)[0];
  return d && fullCount(students, d) ? d.id : '';
}

// The debate picker: "All debates", then the debates in classDebates order.
function classPicker(students, id) {
  const opt = (v, label) => `<option value="${v}" ${v === id ? 'selected' : ''}>${esc(label)}</option>`;
  const label = d => fullCount(students, d) ? `${d.title} (${fullCount(students, d)} answered fully)` : d.title;
  return `<select id="classDebate" onchange="app.showClass(this.value)">${opt('', 'All debates')}${classDebates(students).map(d => opt(d.id, label(d))).join('')}</select>`;
}

function classView(entries, id) {
  const students = classStudents(entries), d = id ? ATLAS.debates.find(x => x.id === id) : null;
  const lines = entries.map(e => `${e.name ? e.name + ' ' : ''}${location.href.split('#')[0]}#route=${encodeURIComponent(e.code)}`).join('\n');
  const results = students.length ? `<div class="row"><label for="classDebate">Debate:</label> ${classPicker(students, id)}</div>${classResults(students, d)}
    <div class="btns"><button onclick="app.classLink()">Make a class link</button></div><div id="classLink"></div>` : '';
  const paste = `<div class="muted">Paste the shared view links of a class, one per line. A name may come first, for example «Anna https://…».
      Without a name, a student from a Send link keeps the fixed label of that link, such as «Blue otter».
      A student from a shared view link without a name is «Student 1», «Student 2», and so on. Nothing leaves this browser.</div>
    <textarea id="classInput" class="link" aria-label="Shared view links, one per line">${esc(lines)}</textarea>
    <div class="btns"><button class="primary" onclick="app.loadClass()">Show the class</button></div>`;
  // Projector mode: once the class shows, the paste box folds away (round 35).
  const fold = students.length && document.body.classList.contains('projector');
  return `${back(HOME_NAME, 'app.home()')}<h1 class="k">Class view</h1>
    ${fold ? `<details class="class-paste"><summary>Change the links</summary>${paste}</details>` : paste}
    ${students.length ? `<div class="muted">${countText(students.length, 'student', 'students')}.</div>` : ''}${results}${lessonBox()}`;
}

Object.assign(app, {
  // code: a class link's code, or nothing (an empty class view).
  openClass(code = '') {
    Object.assign(ui, { debate: null, question: null, selected: null, classEntries: code ? decodeClass(code) : ui.classEntries || [] });
    app.showClass(code || ui.classDebate === undefined ? defaultClassDebate(ui.classEntries) : ui.classDebate);
  },

  showClass(id) {
    ui.classDebate = id;
    app.show(classView(ui.classEntries, id), () => app.showClass(ui.classDebate), '#/class');
  },

  loadClass() {
    ui.classEntries = classLines(document.getElementById('classInput').value);
    app.showClass(defaultClassDebate(ui.classEntries));
    announce(countText(ui.classEntries.length, 'student', 'students') + '.');
  },


  classLink() {
    const link = location.href.split('#')[0] + '#class=' + encodeClass(ui.classEntries);
    document.getElementById('classLink').innerHTML = `<textarea id="shareLink" class="link" readonly aria-label="Class link" onclick="this.select()">${esc(link)}</textarea>
      <div class="btns"><button class="acc" onclick="app.copyClassLink()">Copy</button><span id="copied" class="muted"></span></div>`;
    document.getElementById('shareLink').focus();
  },

  // The clipboard API, or (without it, or if it fails) select and copy.
  copyClassLink() {
    const box = document.getElementById('shareLink'), done = ok => {
      const text = ok ? 'Copied.' : 'Select the link and copy it.';
      document.getElementById('copied').textContent = text;
      announce(text);
    };
    const fallback = () => { box.select(); done(document.execCommand('copy')); };
    if (navigator.clipboard) navigator.clipboard.writeText(box.value).then(() => done(true), fallback);
    else fallback();
  },
});
