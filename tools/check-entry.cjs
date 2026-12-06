#!/usr/bin/env node
'use strict';
// Public reading-entry check only. Never starts Minecraft, builds, services or model requests.
const fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname,'..');
const files=['README.md','DEVELOPER.md','AI-ENTRY.md','GLOSSARY.md','STATUS.md','QUICKSTART.md','SOURCE-MAP.md','CONTRIBUTING.md','SECURITY.md','docs/README.md','archive/README.md','archive/docs/README.md'];
const issues=[];
for(const name of files){const file=path.join(root,name);if(!fs.existsSync(file)){issues.push({file:name,problem:'missing entry'});continue;}const text=fs.readFileSync(file,'utf8');if(/(?:^|[\s(<])(?:[A-Z]:[\\/]|localhost|127\.0\.0\.1)/im.test(text))issues.push({file:name,problem:'local environment path in entry'});if(/(?:^|[^a-z0-9])(?:sk-[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{20,})/i.test(text))issues.push({file:name,problem:'credential pattern requires review'});for(const match of text.matchAll(/\]\((?:<([^>]+)>|([^\s)]+))\)/g)){const dest=match[1]||match[2];if(/^(?:https?:|mailto:|#)/i.test(dest))continue;const target=path.resolve(path.dirname(file),decodeURIComponent(dest.split('#')[0]));const rel=path.relative(root,target);if(rel.startsWith('..')||!fs.existsSync(target))issues.push({file:name,problem:'unresolved local link',target:dest});}}
for(const name of ['src','patches','scripts','skills','templates','monitoring-station'])if(fs.existsSync(path.join(root,name)))issues.push({file:name,problem:'legacy directory still at root'});
for(const name of ['src','patches','docs','scripts','skills','templates','monitoring-station'])if(!fs.existsSync(path.join(root,'archive',name)))issues.push({file:name,problem:'expected legacy archive missing'});

// 图件一致性：assets 里的 SVG 是否仍与 tools/figures 生成器一致（防手改图 / 改了脚本忘重跑）。
// 只在本机跑静态生成与哈希比对：不联网、不启动 Minecraft、不碰服务。
let figures={status:'skipped',reason:'tools/figures not present'};
const figDir=path.join(root,'tools','figures');
if(fs.existsSync(figDir)){
  const {spawnSync}=require('node:child_process');
  let ran=false,detail='';
  for(const py of ['python3','python']){
    const probe=spawnSync(py,['--version'],{stdio:'ignore'});
    if(probe.status===0){
      const r=spawnSync(py,[path.join(figDir,'gen.py'),'--check'],{cwd:figDir,encoding:'utf8'});
      ran=true;
      figures={status:r.status===0?'consistent':'mismatch',exitCode:r.status,
        detail:(r.stdout||'').trim().split('\n').filter(l=>/MISMATCH|OK /.test(l)).join(' | ')};
      if(r.status!==0)issues.push({file:'tools/figures/gen.py',problem:'generated figures differ from assets/',detail:figures.detail});
      break;
    }
  }
  if(!ran)figures={status:'skipped',reason:'python not available on this machine'};
}
console.log(JSON.stringify({checkedEntries:files.length,issues,figures,scope:'reading navigation only; not a secret audit, game test or public network link check'},null,2));process.exitCode=issues.length?1:0;
