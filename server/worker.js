// A White Whale: group server (Cloudflare Worker + D1).
// One group = one debate and the answers of everyone who joined through its link.
// Stored per person: a random browser id, an optional name, the compact answer code,
// optional word readings and a version. No emails, no accounts, no IP addresses.
// Abuse limits (security review 2026-12-01): at most GROUPS_PER_DAY new groups in any 24 hours (then
// POST answers 429 and the site sends a thread link instead); at most IP_WRITES writes per minute from
// one address, counted in this isolate's memory only (never stored; a brake on one script, not a
// guarantee); names lose control and direction characters; a debate id is never an Object.prototype key.
//
// API (JSON):
//   POST   /g                      {debate}              -> {id, owner}
//   GET    /g/:id                                        -> {id, debate, people:[{pid,name,code,rd,v}]}
//   PUT    /g/:id/p                {pid,name,code,rd,v,key} -> group (adds or updates this person)
//   DELETE /g/:id/p/:pid           {key}                 -> group (removes this person)
//   DELETE /g/:id                  {owner}               -> {deleted:true}
//
// D1 schema (run once in the D1 console):
//   CREATE TABLE groups (id TEXT PRIMARY KEY, debate TEXT NOT NULL, owner TEXT NOT NULL, created INTEGER NOT NULL);
//   CREATE TABLE people (gid TEXT NOT NULL, pid TEXT NOT NULL, name TEXT, code TEXT NOT NULL, rd TEXT,
//                        v INTEGER NOT NULL, key TEXT NOT NULL, updated INTEGER NOT NULL, PRIMARY KEY (gid, pid));
//   CREATE INDEX IF NOT EXISTS groups_created ON groups (created);   -- the daily count reads only today's rows

const ORIGINS = ['https://awhitewhale.com', 'https://www.awhitewhale.com', 'http://localhost:8811'];
const MAX_PEOPLE = 40, MAX_BODY = 6000, GROUPS_PER_DAY = 500, IP_WRITES = 60, DAY = 86400000;
const ID_RE = /^[a-z0-9]{10}$/, PID_RE = /^[a-z0-9]{6,12}$/, KEY_RE = /^[a-z0-9]{16,40}$/;
// A debate's answer code is about 300 characters today; 1500 leaves room and bounds a full group at ~70 KB.
const DEBATE_RE = /^[a-z0-9_]{2,40}$/, CODE_RE = /^[A-Za-z0-9_:.+~-]{1,1500}$/, RD_RE = /^[A-Za-z0-9_.-]{0,400}$/;
const NAME_STRIP = /[\u0000-\u001f\u007f-\u009f<>\u061c\u200e\u200f\u2028-\u202e\u2066-\u2069]/g;

function cors(origin) {
  const ok = ORIGINS.includes(origin) ? origin : ORIGINS[0];
  return { 'Access-Control-Allow-Origin': ok, 'Access-Control-Allow-Methods': 'GET,POST,PUT,DELETE,OPTIONS',
           'Access-Control-Allow-Headers': 'Content-Type', 'Access-Control-Max-Age': '86400', Vary: 'Origin' };
}

function reply(body, status, origin) {
  const headers = { 'Content-Type': 'application/json', 'Cache-Control': 'no-store', 'X-Content-Type-Options': 'nosniff', ...cors(origin) };
  return new Response(JSON.stringify(body), { status, headers });
}

// Writes per client address in the last minute (this isolate's memory only; cleared when it grows large).
const writes = new Map();
function tooMany(ip, now) {
  const recent = [...(writes.get(ip) || []).filter(t => now - t < 60000), now].slice(-IP_WRITES - 1);
  if (writes.size > 5000) writes.clear();
  writes.set(ip, recent);
  return recent.length > IP_WRITES;
}

function randomId(n) {
  const abc = 'abcdefghijklmnopqrstuvwxyz0123456789', bytes = crypto.getRandomValues(new Uint8Array(n));
  return Array.from(bytes, b => abc[b % abc.length]).join('');
}

async function readJson(request) {
  if (Number(request.headers.get('Content-Length')) > MAX_BODY) throw new Error('too large');
  const text = await request.text();
  if (text.length > MAX_BODY) throw new Error('too large');
  return text ? JSON.parse(text) : {};
}

async function groupOut(db, id) {
  const g = await db.prepare('SELECT id, debate FROM groups WHERE id = ?').bind(id).first();
  if (!g) return null;
  const { results } = await db.prepare('SELECT pid, name, code, rd, v FROM people WHERE gid = ? ORDER BY updated')
    .bind(id).all();
  return { id: g.id, debate: g.debate, people: results };
}

async function createGroup(db, body) {
  if (!DEBATE_RE.test(body.debate || '') || body.debate in Object.prototype) return [{ error: 'bad debate' }, 400];
  const today = await db.prepare('SELECT COUNT(*) AS n FROM groups WHERE created > ?').bind(Date.now() - DAY).first();
  if (today.n >= GROUPS_PER_DAY) return [{ error: 'busy' }, 429];
  const id = randomId(10), owner = randomId(24);
  await db.prepare('INSERT INTO groups (id, debate, owner, created) VALUES (?, ?, ?, ?)')
    .bind(id, body.debate, owner, Date.now()).run();
  return [{ id, owner }, 201];
}

// A name as plain text: no control, direction or angle-bracket characters, spaces collapsed, 40 at most.
const cleanName = s => typeof s === 'string' ? s.replace(NAME_STRIP, ' ').replace(/\s+/g, ' ').trim().slice(0, 40) : '';

function validPerson(p) {
  const ok = PID_RE.test(p.pid || '') && CODE_RE.test(p.code || '') && RD_RE.test(p.rd || '')
    && Number.isInteger(p.v) && p.v >= 0 && p.v < 2 ** 31 && KEY_RE.test(p.key || '');
  return ok ? { pid: p.pid, name: cleanName(p.name), code: p.code, rd: p.rd || '', v: p.v, key: p.key } : null;
}

async function putPerson(db, id, body) {
  const p = validPerson(body);
  if (!p) return [{ error: 'bad person' }, 400];
  if (!await db.prepare('SELECT 1 FROM groups WHERE id = ?').bind(id).first()) return [{ error: 'no group' }, 404];
  const old = await db.prepare('SELECT key, v FROM people WHERE gid = ? AND pid = ?').bind(id, p.pid).first();
  if (old && old.key !== p.key) return [{ error: 'not yours' }, 403];
  if (!old) {
    const n = await db.prepare('SELECT COUNT(*) AS n FROM people WHERE gid = ?').bind(id).first();
    if (n.n >= MAX_PEOPLE) return [{ error: 'group full' }, 409];
  }
  if (!old || p.v >= old.v) {
    await db.prepare(`INSERT INTO people (gid, pid, name, code, rd, v, key, updated) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
      ON CONFLICT (gid, pid) DO UPDATE SET name = excluded.name, code = excluded.code, rd = excluded.rd,
      v = excluded.v, updated = excluded.updated`)
      .bind(id, p.pid, p.name, p.code, p.rd, p.v, p.key, Date.now()).run();
  }
  return [await groupOut(db, id), 200];
}

async function deletePerson(db, id, pid, body) {
  const row = await db.prepare('SELECT key FROM people WHERE gid = ? AND pid = ?').bind(id, pid).first();
  if (!row) return [{ error: 'not found' }, 404];
  if (row.key !== body.key) return [{ error: 'not yours' }, 403];
  await db.prepare('DELETE FROM people WHERE gid = ? AND pid = ?').bind(id, pid).run();
  return [await groupOut(db, id), 200];
}

async function deleteGroup(db, id, body) {
  const g = await db.prepare('SELECT owner FROM groups WHERE id = ?').bind(id).first();
  if (!g) return [{ error: 'not found' }, 404];
  if (g.owner !== body.owner) return [{ error: 'not yours' }, 403];
  await db.batch([db.prepare('DELETE FROM people WHERE gid = ?').bind(id), db.prepare('DELETE FROM groups WHERE id = ?').bind(id)]);
  return [{ deleted: true }, 200];
}

async function route(request, db) {
  const parts = new URL(request.url).pathname.split('/').filter(Boolean), m = request.method;
  if (parts[0] !== 'g') return [{ error: 'not found' }, 404];
  if (parts.length === 1 && m === 'POST') return createGroup(db, await readJson(request));
  const id = parts[1];
  if (!ID_RE.test(id || '')) return [{ error: 'bad id' }, 400];
  if (parts.length === 2 && m === 'GET') {
    const g = await groupOut(db, id);
    return g ? [g, 200] : [{ error: 'no group' }, 404];
  }
  if (parts.length === 2 && m === 'DELETE') return deleteGroup(db, id, await readJson(request));
  if (parts.length === 3 && parts[2] === 'p' && m === 'PUT') return putPerson(db, id, await readJson(request));
  if (parts.length === 4 && parts[2] === 'p' && m === 'DELETE') return deletePerson(db, id, parts[3], await readJson(request));
  return [{ error: 'not found' }, 404];
}

export default {
  async fetch(request, env) {
    const origin = request.headers.get('Origin') || '';
    if (request.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors(origin) });
    if (request.method !== 'GET' && tooMany(request.headers.get('CF-Connecting-IP') || '', Date.now())) {
      return reply({ error: 'too many' }, 429, origin);
    }
    try {
      const [body, status] = await route(request, env.DB);
      return reply(body, status, origin);
    } catch (e) {
      return reply({ error: 'bad request' }, 400, origin);
    }
  },
};
