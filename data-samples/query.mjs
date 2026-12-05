import fs from 'node:fs';
// 用法：node query.mjs [run目录] [--kind X] [--grep Y] [--around N] [--span M] [--from HH:MM] [--to HH:MM] [--path]
// 不传 run 目录时默认读当前目录（data-samples/）；日期从 timeline 第一条 tsIso 推导，不写死。
const first = process.argv[2];
const explicitDir = first && !first.startsWith('--') ? first : null;
const OUT = explicitDir || process.env.RDD_RUN_DIR || '.';
const args = process.argv.slice(explicitDir ? 3 : 2);
const opt = {};
for (let i = 0; i < args.length; i++) {
  const a = args[i];
  if (a.startsWith('--')) { const k = a.slice(2); const v = args[i+1] && !args[i+1].startsWith('--') ? args[++i] : true; opt[k] = v; }
}
const lines = fs.readFileSync(OUT + '/timeline.jsonl', 'utf8').split(/\r?\n/).filter(Boolean).map(JSON.parse);
let sel = lines;
if (opt.kind) sel = sel.filter(r => r.kind === String(opt.kind));
if (opt.grep) sel = sel.filter(r => JSON.stringify(r).includes(String(opt.grep)));
if (opt.around) { const n = Number(opt.around); const span = Number(opt.span || 10); sel = lines.filter(r => Math.abs(r.i - n) <= span); }
if (opt.from || opt.to) {
  const base = lines.length ? String(lines[0].tsIso).slice(0, 10) : new Date().toISOString().slice(0, 10);
  const d = opt.from ? Date.parse(base + 'T' + String(opt.from) + ':00Z') : -Infinity;
  const e = opt.to ? Date.parse(base + 'T' + String(opt.to) + ':00Z') : Infinity;
  sel = sel.filter(r => r.ts >= d && r.ts <= e);
}
if (opt.path) { for (const p of fs.readFileSync(OUT + '/path.jsonl', 'utf8').split(/\r?\n/).filter(Boolean)) console.log(p); process.exit(0); }
const lim = Number(opt.limit || 0) || 200;
for (const r of sel.slice(0, lim)) console.log(r.i, r.tsIso, r.kind, JSON.stringify(r.summary), r.ref);
console.log('--- total matches:', sel.length);
