import { existsSync, readFileSync, readdirSync } from 'node:fs';
import path from 'node:path';
const dir = path.dirname(new URL(import.meta.url).pathname);
const required = ['START-HERE.md','BUILD-GUIDE.md','first_prompt.txt','seo-context.md','app-config.example.json','apify-input.example.json','result-schema.example.json','page-evidence-template.csv','opportunities-template.csv','scoring-rubric.example.csv','HTML-REPORT-SPEC.md','PROVIDER-SETUP.md','output-template.md','sample-output.md','outcome.md','VALIDATION.md','NEXT-DIRECTIONS.md'];
const bad = [];
for (const file of required) if (!existsSync(path.join(dir, file))) bad.push(`missing ${file}`);
const config = JSON.parse(readFileSync(path.join(dir, 'app-config.example.json'), 'utf8'));
if (!config.allowedActorIds.includes(config.activeActorId)) bad.push('provider placeholder is not allowlisted');
if (!(config.maxDatasetItems > 0 && config.maxDatasetItems <= 500)) bad.push('invalid dataset cap');
if (!(config.maxTotalChargeUsd > 0 && config.maxTotalChargeUsd <= 1)) bad.push('invalid charge cap');
for (const cap of config.inputCaps) { const raw = config.defaultInput[cap.field]; const value = cap.type === 'arrayLength' ? (Array.isArray(raw) ? raw.length : Number.NaN) : Number(raw); if (!Number.isFinite(value) || value < cap.minimum || value > cap.maximum) bad.push(`cap ${cap.field} invalid`); }
for (const file of readdirSync(dir).filter(name => name.endsWith('.json'))) { try { JSON.parse(readFileSync(path.join(dir, file), 'utf8')); } catch (error) { bad.push(`invalid JSON ${file}`); } }
const guide = readFileSync(path.join(dir, 'BUILD-GUIDE.md'), 'utf8');
for (const heading of ['## Outcome','## Primary Actor','## Configure screen','## Backend workflow','## Acceptance test','## Stop condition']) if (!guide.includes(heading)) bad.push(`missing ${heading}`);
if (!/raw/i.test(guide) || !/evidence/i.test(guide) || !/deduplic/i.test(guide)) bad.push('missing raw/evidence/deduplication contract');
if (bad.length) { console.error(bad.join('\n')); process.exit(1); }
console.log('PASS 05-seo-opportunity-finder structural checks');
