// Class mode, for a teacher, with no server. The views come from pasted shared links (one per
// line, an optional name first) or from a class link: #class=<base64url of [[route code, name?], …]>.
// For one debate (or all): a tally per claim, the most divisive claims, the students grouped
// by position, and pairs who disagree for pair work.

// One pasted line: "Anna: https://…#route=…" → {name: 'Anna', code}; null without a route.
// Without a name before the link, the view's own name from the link (name=…), if any.
// A thread link of Send (#t=…, thread.js) gives its newest person: the one who sent it.
function classLine(line) {
  const t = line.match(/#t=\S+/), last = t && parseThread(t[0])?.people.at(-1);
  if (last) return { name: line.slice(0, t.index).replace(/\S*$/, '').replace(/[\s:,;–-]+$/, '').trim() || last.name, code: last.code };
  const m = line.match(/[#&?]route=([^&\s]+)/), own = line.match(/[#&?]name=([^&\s]+)/);
  if (!m) return null;
  const name = line.slice(0, line.search(/\S*[#&?]route=/)).replace(/[\s:,;–-]+$/, '').trim();
  return { name: name || (own ? cleanText(decodeURIComponent(own[1]), NAME_MAX) : ''), code: decodeURIComponent(m[1]) };
}

const classLines = text => text.split('\n').map(classLine).filter(Boolean);

const encodeClass = entries => toB64url(entries.map(e => e.name ? [e.code, e.name] : [e.code]));

function decodeClass(code) {
  try {
    const rows = fromB64url(code);
    return rows.filter(x => Array.isArray(x) && typeof x[0] === 'string').map(([c, name]) => ({ name: String(name || ''), code: c }));
  } catch (e) { return []; }
}

// Students {label, route}: the teacher's name for each, else "Student 1", "Student 2", ….
const classStudents = entries => entries.map((e, i) => ({ label: e.name || `Student ${i + 1}`, route: decodeRoute(e.code) }));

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

// Pairs for pair work on a tally: one student for, one against, as many pairs as both sides allow.
function disagreePairs(t) {
  const pro = forOf(t), con = againstOf(t);
  return pro.slice(0, con.length).map((a, i) => [a, con[i]]);
}

// Where a student stands in debate d, as a group label: a position, "Closest to «name»"
// (a close named position, result.js closestPosition), or a word for no position.
function clusterLabel(r, d) {
  const st = standing(r, d);
  if (!d.claims.some(c => r.decided(c))) return 'No answers';
  if (st.here) return positionLabel(ATLAS, st.here);
  if (st.comp.length) return 'No position yet';
  const near = closestPosition(r, d);
  return near ? (near.diff.length ? `Closest to ${quoted(baseName(near.p))}` : matchText(near)) : 'No exact position';
}

// The students grouped by where they stand in debate d: [{label, names, p: the position or null}],
// positions by size first.
function classClusters(students, d) {
  const groups = new Map(), here = new Map(), add = (key, name) => groups.set(key, [...(groups.get(key) || []), name]);
  for (const s of students) {
    const label = clusterLabel(s.route, d), st = standing(s.route, d);
    add(label, s.label);
    if (st.here) here.set(label, st.here);
  }
  const last = ['No position yet', 'No exact position', 'No answers'], rank = k => last.indexOf(k);
  return [...groups].map(([label, names]) => ({ label, names, p: here.get(label) || null }))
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

const tallyRow = t => `<div class="def">${esc(claimText(t.c))}${tallyBar(t)}</div>`;

function pairsRow(t) {
  const pairs = disagreePairs(t).map(([a, b]) => `${esc(a)} – ${esc(b)}`).join(' · ');
  return `<div class="def">Pairs who disagree on ${esc(quoted(claimText(t.c)))}: ${pairs}</div>`;
}

function clusterRows(students, d) {
  const head = g => g.p ? positionHTML(ATLAS, g.p) : `<b>${esc(g.label)}</b>`;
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

function classResults(students, d) {
  const claims = classClaims(students, d), tallies = claims.map(c => classTally(students, c));
  const split = divisiveClaims(students, claims).slice(0, 5);
  return `${section('Votes per claim', tallies.slice(0, 12).map(tallyRow).join('') + moreFold(tallies.slice(12), tallyRow))}
    ${section('Claims with the most disagreement', split.map(tallyRow).join('') || '<div class="muted">No claim splits the class yet.</div>')}
    ${section('Positions reached', classPositions(students, d))}
    ${section('Pair work', split.map(pairsRow).join(''))}`;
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
  return `${back('Atlas', 'app.home()')}<h1 class="k">Class view</h1>
    <div class="muted">Paste the shared view links of a class, one per line. A name may come first, for example «Anna https://…».
      Without a name, a student is «Student 1», «Student 2», and so on. Nothing leaves this browser.</div>
    <textarea id="classInput" class="link" aria-label="Shared view links, one per line">${esc(lines)}</textarea>
    <div class="btns"><button class="acc" onclick="app.loadClass()">Show the class</button></div>
    ${students.length ? `<div class="muted">${countText(students.length, 'student', 'students')}.</div>` : ''}${results}`;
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
      <div class="btns"><button class="acc" onclick="app.copyLink()">Copy</button><span id="copied" class="muted"></span></div>`;
    document.getElementById('shareLink').focus();
  },
});
