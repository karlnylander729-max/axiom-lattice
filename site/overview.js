// Debate overview page, seminar questions (ATLAS.seminar) and deep links (#debate=, #claim=,
// #class=).

// The seminar questions of debate d (seminar.py in the export), or [].
const seminarQuestions = (atlas, d) => atlas.seminar?.[d.id] || [];

function seminarBlock(atlas, d) {
  const qs = seminarQuestions(atlas, d);
  return section('Questions for discussion', qs.length ? `<ol class="steps">${qs.map(q => `<li>${prose(q)}</li>`).join('')}</ol>` : '');
}

// The ⋯ menu of a debate page (question, result and thread pages): tools few people need. c: the
// claim of a question page (More about this claim); questions for discussion only when the debate has some.
function debateMenu(d, c = null) {
  const id = 'dm-' + d.id, item = (call, label) => `<button type="button" class="quiet" onclick="closeMenus(); ${call}">${label}</button>`;
  const asks = seminarQuestions(ATLAS, d).length ? item(`app.openQuestions('${d.id}')`, 'Questions for discussion') : '';
  return `<button type="button" class="more-btn" aria-label="${esc('More: ' + d.title)}" aria-expanded="false" aria-controls="${id}" onclick="toggleMenu(this)"><span aria-hidden="true">⋯</span></button>
    <div class="popover debate-menu" id="${id}" hidden>${item(`app.openOverview('${d.id}')`, 'Overview')}${item(`app.openEssayBrief('${d.id}')`, 'Essay brief')}
    ${item(`app.showPositions('${d.id}')`, 'Positions')}${c ? item(`app.aboutClaim('${c}')`, 'More about this claim') : ''}${asks}${item(`app.copyLink('${d.id}')`, 'Copy link')}</div>`;
}

// The tools in a debate's header: its overview page, the essay brief (positions, reasons and
// readings on one page, to print or download; no answers needed) and Send (thread.js; send: false
// on the result page, which has its own).
function debateTools(d, overview = true, send = true) {
  const open = overview ? `<button onclick="app.openOverview('${d.id}')">Overview</button>` : '';
  return `<div class="btns wrap">${open}<button onclick="app.openEssayBrief('${d.id}')">Essay brief</button>${send ? sendButton(d) : ''}</div>`;
}

// One position on the overview, then the claims it rejects (long claims by their short names,
// terms.js claimListHTML). A named position: its name as the headline, its plain line below, then
// its sources (holderText, before the side claims: they hold the view, not the "Also" lines), any
// side claims ("Also: …"), then its other versions on one collapsed line (versions, versionsHTML).
// An unnamed variant: its machine name as a small tag.
function overviewPosition(p, versions = []) {
  const also = fieldLine(p.also) ? `<span class="pos-plain muted">Also: ${prose(fieldLine(p.also))}</span>` : '';
  const held = holderText(p) ? `<span class="pos-plain muted small">${esc(holderText(p))}</span>` : '';
  const rows = (head, cs) => cs?.length ? `<div class="muted">${head}</div>${cs.map(c => row('○', 'r', claimListHTML(c))).join('')}` : '';
  const open = p.suspends?.length ? `<div class="muted">Leaves open (neither accepts nor denies):</div>${p.suspends.map(c => row('◌', 'muted', claimListHTML(c))).join('')}` : '';
  const extra = rows('Holders also reject (keeping these would be consistent):', holdersRejects(p)) + open;  // C6: no reject mark on what it leaves open
  const head = p.named ? `<span class="pos-name">${prose(baseName(p))}</span>${versionTag(p)}${p.plain ? `<span class="pos-plain">${prose(p.plain)}</span>` : ''}${held}${also}`
    : `<span class="tag">${prose(p.name)}</span>`;
  return `<div class="def">${head}
    <div class="muted">${p.named ? 'Gives up these claims:' : 'Rejects these claims:'}</div>${givenUp(p).map(c => row('○', 'r', claimListHTML(c))).join('')}${extra}${versionsHTML(p, versions)}</div>`;
}

// The positions of the overview: each named view once (its other versions on one line), then the
// variants folded. One short intro line; «Holders also reject» is explained only when it shows.
function overviewPositions(d) {
  const [shown, folded] = namedFirst(d.positions, 6), word = folded.length === 1 ? 'variant' : 'variants', groups = nameGroups(shown);
  const holders = groups.some(g => holdersRejects(g.p).length) ? ' «Holders also reject»: claims its holders reject, though keeping them is consistent.' : '';
  const list = groups.length ? groups.map(g => overviewPosition(g.p, g.versions)).join('') : shown.map(p => overviewPosition(p)).join('');
  return `<div class="muted">Each position keeps as many claims as consistency allows.${holders}</div>
    ${list}${moreFold(folded, p => overviewPosition(p), word)}`;
}

// A claim of the overview: its plain sentence (opens the claim card) and this view's answer.
function overviewClaim(route, c) {
  const now = route.decided(c) ? ` <span class="muted">${answerWord(route, c)}</span>` : '';
  return row('·', 'muted', `${pageLink(`#/claim/${c}`, `app.showClaim('${c}')`, esc(claimText(c)))}${now}`);
}

// The overview of debate d: the question, the summary, its key terms, every position with what it
// gives up (named ones first), and the claims.
function overviewView(atlas, route, d) {
  const done = d.claims.filter(c => route.decided(c)).length;
  const go = done === d.claims.length ? 'See where this view lands' : done ? 'Resume answering' : 'Answer the claims';
  return `${debateBack(d, '#/overview/' + d.id)}<h1 class="name">${esc(d.title)}</h1>
    <h2 class="k">Overview</h2>
    ${proseBlock(d.question, 'q')}${proseBlock(d.summary, 'muted')}
    <div class="btns"><button class="acc" onclick="app.openDebate('${d.id}')">${go}</button></div>
    ${debateTools(d, false)}
    ${seminarBlock(atlas, d)}
    ${keyTermsBlock(d)}
    ${section(positionsHeading('Positions', d.positions), overviewPositions(d))}
    ${section(`Claims: ${d.claims.length}`, d.claims.map(c => overviewClaim(route, c)).join(''))}`;
}

// ---- The essay brief: a debate's positions, reasons and readings on one page (Markdown and print) ----

// The readings of claim c as separate items ("Author Year, Title"), from the reasons data.
const readingItems = c => (ATLAS.reasons?.[c]?.read || '').split(/;\s+/).map(x => x.trim().replace(/\.$/, '')).filter(Boolean);

// A reading's authors and year ("lewis 1981"), for matching a bare source with a titled reading.
const readingKey = x => (/^.*?\b\d{4}[a-z]?\b/.exec(x)?.[0] || x).toLowerCase();

// The sources of d's positions (each main view's sources and the side claims' sources) as items,
// without a leading "cf." or "see" (a reading list, not a sources line), each with its title from
// ATLAS.refs when known ("Baker 2000, Persons and Bodies").
function positionSourceItems(d) {
  const main = p => [].concat(p.sources || []).map(x => typeof x === 'string' ? x : x.sources);
  const side = p => [].concat(p.also || []).map(x => x?.sources || '');
  return d.positions.flatMap(p => [...main(p), ...side(p)]).flatMap(s => s.split(/;\s+/))
    .map(x => x.trim().replace(/\.$/, '').replace(/^(cf\.|see) /, '')).filter(Boolean).map(x => ATLAS.refs?.[x] || x);
}

// Every source of d's positions, holders and "cf."/"see" alike, once each (same authors and year).
function positionReadings(d) {
  const seen = new Set();
  return positionSourceItems(d).filter(x => !seen.has(readingKey(x)) && seen.add(readingKey(x)));
}

// Every reading of debate d once (same text in any case), then the position sources it lacks
// (positionReadings without those a claim reading gives: same authors and year), in alphabetical order.
function debateReadings(d) {
  const seen = new Map(), keys = new Set(d.claims.flatMap(readingItems).map(readingKey));
  d.claims.flatMap(readingItems).forEach(x => seen.has(x.toLowerCase()) || seen.set(x.toLowerCase(), x));
  const more = positionReadings(d).filter(x => !keys.has(readingKey(x)));
  return [...seen.values(), ...more].sort((a, b) => a.localeCompare(b, 'en', { sensitivity: 'base' }));
}

// A position's optional text field (a string, or a list of strings or {text, sources}) as one
// line, or ''.
const fieldItem = x => typeof x === 'string' ? x : x.sources ? `${x.text} (${x.sources})` : x.text;
const fieldLine = x => [].concat(x || []).filter(Boolean).map(fieldItem).join('; ');

// A named view in the brief, one section per name: its name, its plain line, any sources ("Held by
// / see", holderText; before the side claims, which they do not hold), any side claims ("Also"),
// the claims it gives up, in full; then its other versions as a sub-list (each by its suffix, with
// what it gives up).
function briefPosition(p, versions = []) {
  const also = fieldLine(p.also), src = p.sources ? holderText(p) : heldByText(p.source);
  const paras = [p.plain, src, also && `Also: ${also}`, 'Gives up:'].filter(Boolean).flatMap(t => [t, '']);
  const extra = [holdersRejectText(p, true), leavesOpenText(p, true)].filter(Boolean).flatMap(t => ['', t]);
  const version = q => `- + ${versionLabel(q, p)}: ${versionDiff(q, p)}`;
  const more = versions.length ? ['', `Versions (${versions.length}):`, '', ...versions.map(version)] : [];
  return [`### ${positionTitle(p)}`, '', ...paras, ...givenUp(p).map(c => `- ${quoted(claimText(c))}`), ...extra, ...more, ''];
}

// What a version gives up beyond the first form of its name, and what it keeps that the first form
// gives up: "also gives up «A»; keeps «B»" (claims by claimShort); "same claims given up" when none.
function versionDiff(q, p) {
  const more = givenUp(q).filter(c => !givenUp(p).includes(c)), keeps = givenUp(p).filter(c => !givenUp(q).includes(c));
  const say = (head, cs) => cs.length ? `${head} ${cs.map(c => quoted(claimShort(c))).join('; ')}` : '';
  return [say('also gives up', more), say('keeps', keeps)].filter(Boolean).join('; ') || 'same claims given up';
}

// The positions part: the counts, each named view once (briefPosition), then a count of the unnamed variants.
function briefPositions(d) {
  const groups = nameGroups(d.positions), n = d.positions.filter(p => !p.named).length;
  const rest = n ? [`There are also ${countText(n, 'unnamed variant', 'unnamed variants')}. The overview lists them.`, ''] : [];
  return ['## Positions', '', `${sentenceCase(positionCount(d.positions))}.`, '',
    ...(groups.length ? groups.flatMap(g => briefPosition(g.p, g.versions)) : ['This debate names no position.', '']), ...rest];
}

// The essay brief of debate d in Markdown: this view's match first when route r has answers in d
// (essayViewLines), the question and intro, the named positions, each claim with its reasons and
// readings (compare.js briefReasons), then the reading list.
function essayBriefMarkdown(d, r = null) {
  const claims = d.claims.flatMap(c => [`### ${quoted(claimText(c))}`, ...briefReasons(c), '']), reads = debateReadings(d);
  return [`# Essay brief: ${d.title}`, '', ...essayViewLines(r, d), `**${d.question}**`, '', d.summary, '', ...briefPositions(d),
    '## Claims, with reasons and readings', '', ...claims,
    '## Reading list', '', ...(reads.length ? reads.map(x => `- ${x}`) : ['No readings listed for this debate.'])].join('\n');
}

// "This view: matches «X». The strongest objection: the case against «Y» (N of M named views give up
// this claim)." as lines of the brief, when route r has answers in d; else none. Y: the accepted
// claim the most named views give up (2026-12-03: versions of one view count once, mostGivenUpViews),
// else the key claim (keyClaim).
function essayViewLines(r, d) {
  if (!r || !d.claims.some(c => r.decided(c))) return [];
  const s = standing(r, d), x = mostGivenUpViews(r, d), key = !x && keyClaim(ATLAS, r, d);
  const where = s.here?.named ? holdText(r, d, s.here).replace(/^./, t => t.toLowerCase()) : s.here ? `a view without a name that gives up ${s.here.drop.map(c => quoted(claimShort(c))).join('; ')}`
    : landingText(r, d).replace(/^./, t => t.toLowerCase());
  const objection = x ? ` The strongest objection: the case against ${quoted(claimText(x.c))} (${x.n} of ${countText(x.total, ...x.word)} give up this claim).`
    : key ? ` The strongest objection: the case against ${quoted(claimText(key.c))}.` : '';
  return [`This view: ${where}.${objection}`, ''];
}

// The brief as a page: the title as the heading, Print and Download, the Markdown as HTML (each
// heading one level up, below the page's h1). The back button returns to the page it was opened
// from (app.from, set by openEssayBrief); else to the overview.
function essayBriefView(d, r = null) {
  const body = essayBriefMarkdown(d, r).split('\n').slice(1).join('\n').replace(/^#(#+) /gm, '$1 '), path = '#/essay/' + d.id, from = app.from?.[path];
  const backBlock = from ? back(pageName(from), `app.returnFrom('${path}')`) : back(d.title + ': overview', `app.openOverview('${d.id}')`);
  return `${backBlock}<h1 class="name">Essay brief: ${esc(d.title)}</h1>
    <div class="btns"><button class="acc" onclick="window.print()">Print</button>
      <button onclick="app.downloadEssayBrief('${d.id}')">Download Markdown</button></div>
    <div class="brief">${briefHTML(body)}</div>`;
}

// What a link's hash opens: {kind: 'debate' | 'claim', id} for a known debate or claim,
// {kind: 'class', code} for a class link, else null.
function deepLink(hash, atlas) {
  const q = new URLSearchParams(hash.replace(/^#/, ''));
  if (atlas.debates.some(d => d.id === q.get('debate'))) return { kind: 'debate', id: q.get('debate') };
  if (Object.hasOwn(atlas.claims, q.get('claim') ?? '')) return { kind: 'claim', id: q.get('claim') };
  if (q.get('class')) return { kind: 'class', code: q.get('class') };
  return null;
}

// The hub page of a big question (HUBS, panel.js): each debate with its one-line question; a finished
// debate also shows where the view lands, and any debate its open contradictions.
function hubView(atlas, route, key) {
  const [, q, ids] = HUBS.find(h => h[0] === key);
  const landing = d => debateFinished(route, d) ? `<div class="landing">${prose(landingText(route, d, true))}</div>` : '';
  const item = d => `<div class="def">${debateChip(route, d)}${contradictionBadge(debateContradictions(resultViewOf(route), d))} ${claimCount(d)}
    ${pageLink(`#/overview/${d.id}`, `app.openOverview('${d.id}')`, 'Overview', ` aria-label="${esc('Overview: ' + d.title)}"`)}
    ${landing(d)}${proseBlock(d.question, 'hubq')}</div>`;
  return `${back('Big questions', 'app.openHubs()')}<h1 class="name">${esc(q)}</h1>
    <div class="muted">Each debate takes up one part of this question. A name starts the debate. «Overview» shows its positions and claims.</div>
    ${section('Debates', ownNameFirst(key, q, hubDebates(atlas, ids)).map(item).join(''))}`;
}

// The big questions (#/hubs, by address only): one row each, with its progress (panel.js questionCards).
const hubsView = (atlas, route) => `${back(HOME_NAME, 'app.home()')}<h1 class="name">Big questions</h1>
  <ul class="qlist" aria-label="Big questions">${questionCards(atlas, route)}</ul>`;

// The debates of hub key (question q) with the debate named by the hub first (round 37: «Free will»
// first in «Do we have free will?»): the debate whose id is the key, or whose title the question holds.
function ownNameFirst(key, q, ds) {
  const own = d => d.id === key || q.toLowerCase().includes(d.title.toLowerCase());
  return [...ds.filter(own), ...ds.filter(d => !own(d))];
}

Object.assign(app, {
  openHubs() {
    Object.assign(ui, { debate: null, question: null, clash: null, selected: null });
    app.show(hubsView(ATLAS, route), () => app.openHubs(), '#/hubs');
  },

  openHub(key) {
    Object.assign(ui, { debate: null, question: null, clash: null, selected: null });
    app.show(hubView(ATLAS, route, key), () => app.openHub(key), '#/hub/' + key);
  },

  openOverview(id) {
    const d = byId[id];
    app.enter('#/overview/' + id);
    Object.assign(ui, { debate: d, question: null, clash: null, selected: null });
    app.show(overviewView(ATLAS, route, d), () => app.openOverview(id), '#/overview/' + id);
  },

  // The page it is opened from (a debate, its result page, an overview, …) is its back button's target.
  openEssayBrief(id) {
    const d = byId[id], path = '#/essay/' + id;
    if (path !== app.path && FROM_PAGES.includes(pageKind(app.path))) app.from[path] = { path: app.path };
    Object.assign(ui, { debate: d, question: null, clash: null, selected: null });
    app.show(essayBriefView(d, route), () => app.openEssayBrief(id), path);
  },

  downloadEssayBrief(id) { downloadMarkdown(essayBriefMarkdown(byId[id], route), `essay-brief-${id}.md`); },

  // Opens what the hash of the page names (after a shared view, handled first).
  openDeepLink(hash) {
    if (hash.startsWith('#/')) return app.openPath(hash);
    if (hash.startsWith('#analyze=')) return app.openPermalink(urlDecode(hash.slice('#analyze='.length)));
    const link = deepLink(hash, ATLAS);
    if (link?.kind === 'debate') app.openOverview(link.id);
    if (link?.kind === 'claim') app.showClaim(link.id);
    if (link?.kind === 'class') app.openClass(link.code);
    if (!link && LINK_HASH.test(hash)) app.openIncomplete();
  },
});
