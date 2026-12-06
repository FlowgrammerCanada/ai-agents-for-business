import { readFileSync, readdirSync, existsSync } from 'node:fs';
import path from 'node:path';
const dir = path.dirname(new URL(import.meta.url).pathname);
const required = ['START-HERE.md','BUILD-GUIDE.md','first_prompt.txt','opportunity-brief.md','app-config.example.json','apify-input.example.json','opportunity-schema.example.json','opportunity-evidence-template.csv','opportunity-rubric.example.csv','HTML-REPORT-SPEC.md','APIFY-SETUP.md','output-template.md','sample-output.md','outcome.md','VALIDATION.md','NEXT-DIRECTIONS.md'];
const bad=[]; for (const f of required) if (!existsSync(path.join(dir,f))) bad.push('missing '+f);
const cfg=JSON.parse(readFileSync(path.join(dir,'app-config.example.json'),'utf8')); if (!cfg.allowedActorIds.includes(cfg.activeActorId)) bad.push('Actor not allowlisted'); if (cfg.maxTotalChargeUsd > 0.1) bad.push('charge cap too high'); if (cfg.maxDatasetItems > 10) bad.push('dataset cap too high');
for (const f of readdirSync(dir).filter(f=>f.endsWith('.json'))) { try { JSON.parse(readFileSync(path.join(dir,f),'utf8')); } catch(e){ bad.push('invalid JSON '+f); } }
const guide=readFileSync(path.join(dir,'BUILD-GUIDE.md'),'utf8'); for (const h of ['## Outcome','## Primary Actor','## Configure screen','## Backend workflow','## Acceptance test','## Stop condition']) if (!guide.includes(h)) bad.push('missing '+h); if (!/raw/i.test(guide)||!/evidence/i.test(guide)) bad.push('evidence contract'); if (/APIFY_TOKEN\s*[:=]\s*[^<'\s]/i.test(guide)) bad.push('possible secret');
if (bad.length) { console.error(bad.join('\n')); process.exit(1); } console.log('PASS 06-event-community-opportunity-finder structural checks');
