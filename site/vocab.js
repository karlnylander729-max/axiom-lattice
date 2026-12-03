// The closed vocabulary in the browser: a copy of vocabulary.py's check, for
// texts that visitors write. The word lists and the suffix rules come from
// data.js (export.py derives them from vocabulary.py), so they cannot drift.

const VOCAB = {
  known: new Set([...ATLAS.vocab.logical, ...ATLAS.vocab.function, ...Object.keys(ATLAS.words),
    ...Object.keys(ATLAS.names).map(n => n.toLowerCase())]),
  terms: Object.keys(ATLAS.terms).sort((a, b) => b.length - a.length),  // longest first
  names: Object.fromEntries(Object.keys(ATLAS.names).map(n => [n.toLowerCase(), n])),
};

const trimMarks = w => w.replace(/^['-]+|['-]+$/g, '');

// Candidate base forms of a word (vocabulary.lemmas).
function lemmas(word) {
  let w = trimMarks(word.toLowerCase());
  if (w.endsWith("'s")) w = w.slice(0, -2);
  const out = [w];
  for (const [suffix, repl] of ATLAS.vocab.suffixes) {
    if (!w.endsWith(suffix) || w.length <= suffix.length + 2) continue;
    const stem = w.slice(0, -suffix.length) + repl;
    out.push(stem);
    if (['ed', 'ing'].includes(suffix) && !repl && stem.at(-1) === stem.at(-2)) out.push(stem.slice(0, -1));
  }
  return out;
}

// The words of a text after the terms (longest first) are taken out, as in vocabulary.uncovered.
// names: more terms to take out (the visitor's definition names).
function plainWords(text, names = []) {
  let low = text.toLowerCase().replaceAll('e.g.', ' ').replaceAll('’', "'").replaceAll("'s ", ' ')
    .replace(/'s\b/g, '');
  for (const n of [...names].sort((a, b) => b.length - a.length)) {
    const re = n.toLowerCase().replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    low = low.replace(new RegExp(`(?<![a-zà-ÿ'-])${re}(?![a-zà-ÿ'-])`, 'g'), ' ');
  }
  for (const t of VOCAB.terms) low = low.split(t.toLowerCase()).join(' ');
  return (low.match(/[a-zà-ÿ][a-zà-ÿ'-]*/g) || []).map(trimMarks).filter(w => w.length > 1);
}

// banned: [[word, canonical word]]; uncovered: other words that no layer covers.
// A text passes when both lists are empty. names: the visitor's definition names count as covered.
function vocabCheck(text, names = []) {
  const words = [...new Set(plainWords(text, names))];
  const ban = w => lemmas(w).find(l => Object.hasOwn(ATLAS.vocab.banned, l));
  const banned = words.filter(ban).map(w => [w, ATLAS.vocab.banned[ban(w)]]);
  const uncovered = words.filter(w => !ban(w) && !lemmas(w).some(l => VOCAB.known.has(l)));
  return { banned, uncovered };
}

const vocabOk = (text, names) => { const v = vocabCheck(text, names); return !v.banned.length && !v.uncovered.length; };

const TERM_RE = new RegExp(`(${VOCAB.terms.map(t => t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|')})(?:s|es)?\\b`, 'iy');
const TERM_KEY = Object.fromEntries(VOCAB.terms.map(t => [t.toLowerCase(), t]));

// ['word', primitive] or ['name', name] for a covered content word, else null.
function wordLink(word) {
  for (const l of lemmas(word)) {
    if (Object.hasOwn(ATLAS.words, l)) return ['word', l];
    if (Object.hasOwn(VOCAB.names, l)) return ['name', VOCAB.names[l]];
  }
  return null;
}

// The term match at index i, or null; null too when a term starting at a later word inside it ends
// further on (vocabulary._yields: «a right to life» is «right to life», not «a right»).
function termAt(text, i) {
  TERM_RE.lastIndex = i;
  const t = TERM_RE.exec(text);
  if (!t) return null;
  const end = i + t[0].length;
  for (const w of text.slice(0, end).matchAll(/(?<![A-Za-zà-ÿ'-])[A-Za-zà-ÿ]/g)) {
    if (w.index <= i) continue;
    TERM_RE.lastIndex = w.index;
    const later = TERM_RE.exec(text);
    if (later && w.index + later[0].length > end) return null;
  }
  return t;
}

function linkAt(text, m) {
  const t = termAt(text, m.index);
  if (t) return { link: [t[0], 'term', TERM_KEY[t[1].toLowerCase()]], end: m.index + t[0].length };
  const hit = wordLink(trimMarks(m[0]));
  return { link: hit && [m[0], ...hit], end: m.index + m[0].length };
}

// Text split into plain strings and links [shown, kind, key] (vocabulary.segments).
function segments(text) {
  const out = [];
  let pos = 0;
  for (const m of text.matchAll(/[A-Za-zà-ÿ][A-Za-zà-ÿ'-]*/g)) {
    if (m.index < pos) continue;
    const { link, end } = linkAt(text, m);
    if (!link) continue;
    if (m.index > pos) out.push(text.slice(pos, m.index));
    out.push(link);
    pos = end;
  }
  if (pos < text.length) out.push(text.slice(pos));
  return out;
}

// Text split into plain strings and term links [shown, 'term', key] only: for prose, where
// base words stay unlinked (segments links them too). Cached: the same texts show on many pages.
const TERM_SEGS = new Map();
function termSegments(text) {
  if (TERM_SEGS.has(text)) return TERM_SEGS.get(text);
  const out = [];
  let pos = 0;
  for (const m of text.matchAll(/[A-Za-zà-ÿ][A-Za-zà-ÿ'-]*/g)) {
    if (m.index < pos) continue;
    const t = termAt(text, m.index);
    if (!t) continue;
    if (m.index > pos) out.push(text.slice(pos, m.index));
    out.push([t[0], 'term', TERM_KEY[t[1].toLowerCase()]]);
    pos = m.index + t[0].length;
  }
  if (pos < text.length) out.push(text.slice(pos));
  TERM_SEGS.set(text, out);
  return out;
}
