// Glossary terms in the prose of the site. A technical term (ATLAS.terms, from
// dictionary.py) is a definition button wherever it occurs: debate questions and
// intros, plain claims, reasons, positions, seminar questions, result paragraphs.
// Also here: short names for long claims in lists, the "Key terms" box of a debate
// overview, the term page (its definition and the debates that use it), and the
// search hits for terms and position names.

// Prose as HTML: escaped, its terms as definition buttons (vocab.js termSegments). A text
// with terms gets its own inline block, so a definition opens right after the text (tele).
function prose(text) {
  const segs = termSegments(text);
  if (segs.every(s => typeof s === 'string')) return esc(text);
  return `<span class="tb"><span class="tt">${segsHTML(segs)}</span><span class="tx"></span></span>`;
}

// ---- The question page's claim (round 41) ----

// The plain sentence of claim c as segments: its glossary terms, and each disputed base word that its
// precise wording links (the claim's segs: a word the debates turn on), the first time only.
function askSegs(c) {
  const disputed = ATLAS.claims[c].segs.filter(s => typeof s !== 'string' && s[1] === 'word' && ATLAS.words[s[2]]?.loaded);
  const linked = new Set();
  let segs = termSegments(ATLAS.plain[c]);
  for (const [shown, , key] of disputed) {
    const next = linked.has(key) ? segs : linkFirst(segs, shown, key);
    if (next !== segs) linked.add(key);
    segs = next;
  }
  return segs;
}

// Segments with the first whole-word use of shown (any case) in a plain string made a base-word link
// to key; the same array when no plain string has it.
function linkFirst(segs, shown, key) {
  const re = new RegExp(`(?<![\\p{L}'-])${shown.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}(?![\\p{L}'-])`, 'iu');
  const i = segs.findIndex(s => typeof s === 'string' && re.test(s));
  if (i < 0) return segs;
  const s = segs[i], m = s.match(re), cut = [s.slice(0, m.index), [m[0], 'word', key], s.slice(m.index + m[0].length)].filter(x => x !== '');
  return [...segs.slice(0, i), ...cut, ...segs.slice(i + 1)];
}

// A paragraph of prose in a div of class cls.
const proseBlock = (text, cls) => `<div class="${cls}">${prose(text)}</div>`;

// ---- Short names for long claims ----

const CLAIM_NAME_RE = /\(((?:the )?(?:[A-Z][^()]*|[^()]*\b(?:[Aa]rgument|[Pp]rinciple|thesis|problem|cases)))\)\W*$/;

// The bracketed name of a long claim: "the Mind Argument" for "… (the Mind Argument)."; else null.
function claimName(c) {
  const t = claimText(c), m = t.length > 60 && t.match(CLAIM_NAME_RE);
  return m ? m[1] : null;
}

// A claim's text for a list: its short name when it has one, else the full text.
const claimShort = c => claimName(c) ?? claimText(c);

// A claim in a list as HTML: the short name, with the full text on expand; else the full text.
function claimListHTML(c) {
  const name = claimName(c);
  if (!name) return prose(claimText(c));
  return `<details class="short"><summary>${esc(name[0].toUpperCase() + name.slice(1))}</summary>${prose(claimText(c))}</details>`;
}

// ---- Claims mentioned again on one page ----

// The claims whose full text has shown on the page being built; null when no page tracks them
// (resultView turns it on while it builds its page).
let mentioned = null;

// The first n words of a text.
const firstWords = (t, n) => t.split(/\s+/).slice(0, n).join(' ');

// Words without case or punctuation: two handles never differ by a comma only.
const bareWords = (t, n) => firstWords(t, n).toLowerCase().replace(/[^\p{L}\p{N}' ]/gu, '');

// Words a handle never ends on: a cut there hides what the claim says ("Moral facts that hold
// independently of…" for a claim that these facts are not basic).
const WEAK_END = new Set(['a', 'an', 'the', 'of', 'to', 'in', 'on', 'at', 'by', 'for', 'with', 'from', 'than', 'that', 'which',
  'who', 'where', 'when', 'if', 'then', 'and', 'or', 'but', 'not', 'no', 'is', 'are', 'be', 'can', 'could', 'would', 'do',
  'does', 'its', 'their', 'our', 'some', 'every', 'all', 'any', 'as', 'such', 'so', 'because', 'we', 'they', 'it', 'what']);
const HEAD_MAX = 12;  // a part before a colon this short is the handle

// A short handle for claim c: its bracketed name; else the part before a colon or semicolon (what
// the claim asserts) when it has at most HEAD_MAX words; else its first six words. Then more words
// while another claim starts with the same words, or while the cut ends on a small word such as
// "of" or "not". "…" marks the cut. A short claim is its own handle.
// Kept per claim text: position labels ask for the same handles many times.
const HANDLES = new Map();
function claimHandle(c) {
  const key = c + '\n' + claimText(c);
  if (!HANDLES.has(key)) HANDLES.set(key, newHandle(c));
  return HANDLES.get(key);
}

function newHandle(c) {
  const name = claimName(c), full = claimText(c), words = full.split(/\s+/);
  if (name) return name;
  const others = Object.keys(ATLAS.claims).filter(x => x !== c).map(claimText);
  const taken = n => others.some(t => bareWords(t, n) === bareWords(full, n));
  const weak = n => WEAK_END.has(bareWords(words[n - 1], 1));
  const head = full.split(/[:;]/)[0].split(/\s+/).length;
  let n = head <= HEAD_MAX && head < words.length ? head : 6;
  while (n < words.length && (taken(n) || weak(n))) n++;
  const rest = words.length - n, cut = firstWords(full, n).replace(/[,;:]$/, '');  // a long claim may leave out its last word only
  const cuts = rest > 1 || (rest === 1 && words.length > 10);
  return cuts && full.length - cut.length > HANDLE_SLACK ? cut + '…' : full;
}

// A cut that would save this many characters or fewer keeps the whole claim (round 37).
const HANDLE_SLACK = 8;

// Claim c quoted in a sentence, as HTML: the full text the first time on the page, then its
// short handle, a button that shows the full text (mentionButton).
function claimMention(c) {
  const full = claimText(c), seen = mentioned?.has(c);
  mentioned?.add(c);
  if (!seen || claimHandle(c) === full) return prose(quoted(full));
  return mentionButton(c);
}

// Claim c's short handle in quotes as a button (tappable, also on touch screens); a click, Enter or
// Space shows the full text, also its title and its name for screen readers. A span with
// role=button (round 38): a button element is one box and cannot wrap inside a sentence.
const mentionButton = c => `<span role="button" tabindex="0" class="mention" title="${esc(claimText(c))}" data-full="${esc(quoted(claimText(c)))}"
    aria-label="${esc(claimText(c))}" onclick="showMention(this)" onkeydown="mentionKey(event)">${esc(quoted(claimHandle(c)))}</span>`;

// Enter or Space on a mention: as a click.
function mentionKey(e) {
  if (e.key !== 'Enter' && e.key !== ' ') return;
  e.preventDefault();
  showMention(e.currentTarget);
}

// A short handle clicked: the full text in its place, as plain text that flows with the sentence
// (a button is one box, round 37: line breaks around it). The focus goes to the text.
function showMention(button) {
  const text = Object.assign(document.createElement('span'), { className: 'mention-full', tabIndex: -1, textContent: button.dataset.full });
  button.replaceWith(text);
  text.focus();
}

// The claims as quoted mentions: "«A», «B» and «C»" (claimMention).
const mentionList = cs => listText(cs.map(claimMention), cs.length);

// ---- The terms of a debate ----

// The glossary terms of debate d in order of first use: in its question and intro, its
// claims (plain sentence and precise wording) and its positions (plain line and name).
function debateTerms(d) {
  const texts = [d.question, d.summary, ...d.claims.flatMap(c => [claimText(c), ATLAS.claims[c].claim]),
    ...d.positions.flatMap(p => [p.plain || '', p.name])];
  const keys = texts.flatMap(termSegments).filter(s => typeof s !== 'string').map(s => s[2]);
  return [...new Set(keys)];
}

// A term and its definition, with the definition's own words as links.
const termRow = t => teleBlock(`<b>${esc(t)}</b>: ${segsHTML(ATLAS.terms[t].segs)}`, 'def');

// The "Key terms" box of debate d's overview.
function keyTermsBlock(d) {
  const terms = debateTerms(d);
  return section('Key terms', terms.length ? `<div class="keyterms">${terms.map(termRow).join('')}</div>` : '');
}

// The debates whose texts use term t.
const termDebates = t => ATLAS.debates.filter(d => debateTerms(d).includes(t));

// The page of term t: its definition, then the debates that use it.
function termView(r, t) {
  const rows = termDebates(t).map(d => `<div class="row">${debateChip(r, d)}
    ${pageLink(`#/overview/${d.id}`, `app.openOverview('${d.id}')`, 'Overview', ` aria-label="${esc('Overview: ' + d.title)}"`)}</div>`);
  return `${back('Back', 'app.back()')}<h1 class="name">${esc(t)}</h1>
    <div class="muted">A term used in the debates. An underlined word opens its definition.</div>
    ${teleBlock(segsHTML(ATLAS.terms[t].segs), 'claim')}
    ${section(`Debates that use it: ${rows.length}`, rows.join('') || '<div class="muted">No debate uses it yet.</div>')}`;
}

// ---- Search hits ----

// Whether text matches query q: the text holds the query, or every word of the query.
function fullMatch(q, text) {
  const t = text.toLowerCase(), phrase = q.trim().toLowerCase();
  const words = phrase.split(/\s+/).filter(w => !STOP_WORDS.has(w));
  return t.includes(phrase) || words.length > 0 && words.every(w => t.includes(w));
}

// A search hit for a glossary term; when the query matched its source (e.g. an eponym such as
// "Frankfurt cases"), the source shows as "also known as".
const termPick = (t, q = '') => {
  const src = (ATLAS.terms[t] || {}).src || '', via = q && !fullMatch(q, t) && fullMatch(q, src.toLowerCase());
  const aka = via ? `<span class="muted"> · also known as: ${esc(src)}</span>` : '<span class="muted"> · term</span>';
  return `<button type="button" class="pick" onclick="app.openTerm(${esc(JSON.stringify(t))})"><b>${esc(t)}</b>${aka}</button>`;
};

// Glossary terms that q names (the query holds the term) or that hold every word of q.
function termPicks(q, n = 4) {
  const names = t => new RegExp(`(?<![\\w-])${t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}(?![\\w-])`, 'i').test(q);
  const near = t => Math.abs(t.length - q.trim().length);
  const bySource = t => fullMatch(q, ((ATLAS.terms[t] || {}).src || '').toLowerCase());
  return Object.keys(ATLAS.terms).filter(t => names(t) || fullMatch(q, t) || bySource(t))
    .sort((a, b) => near(a) - near(b)).slice(0, n).map(t => termPick(t, q));
}

// Positions whose name or plain line holds q (or every word of it), named positions first, at most
// 2 per debate. Each opens the overview of its debate.
function positionPicks(q, n = 5) {
  const hits = ATLAS.debates.flatMap(d => d.positions.filter(p => fullMatch(q, `${p.name} ${p.plain || ''}`)).map(p => ({ d, p })));
  const seen = new Set(), per = {}, named = x => x.p.named ? 0 : 1;
  const fresh = x => !seen.has(x.p.name) && (per[x.d.id] = (per[x.d.id] || 0) + 1) <= 2 && seen.add(x.p.name);
  return hits.sort((a, b) => named(a) - named(b)).filter(fresh).slice(0, n)
    .map(({ d, p }) => `<button type="button" class="pick" onclick="app.openOverview('${d.id}')">${esc(capital(p.name))}<span class="muted"> · position in ${esc(d.title)}</span></button>`);
}

Object.assign(app, {
  openTerm(t) {
    app.show(termView(route, t), null, '#/term/' + encodeURIComponent(t));
  },
});
