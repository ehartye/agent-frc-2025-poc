// Run an Agent FRC concept study with a time budget that fits 2025 matches.
//
// Agent FRC 0.169.0's concept-tournament CLI gives the evaluator a timeout of
// max(900 s, 4 s x planned matches) with --allow-long. A 2025 kinematic match takes
// 90-150 s, so a 72-match study is killed at 900 s. The timeout message suggests
// --budget-seconds, which the CLI does not accept; runTournament does. This runner calls
// the plugin's own runTournament and results page with budgetSeconds set, and changes
// nothing else.
//
//   scripts/run_kernel.sh scripts/run_study.mjs <plugin-root> STUDY.json RESULTS.json PAGE.html WORKERS BUDGET_SECONDS
import path from 'node:path';
import {mkdirSync, writeFileSync} from 'node:fs';
import {pathToFileURL} from 'node:url';

const [pluginRoot, study, out, html, workers, budget] = process.argv.slice(2);
if (!pluginRoot || !study || !out || !html) {
  console.error('usage: run_study.mjs <plugin-root> STUDY.json RESULTS.json PAGE.html [WORKERS] [BUDGET_SECONDS]');
  process.exit(2);
}
const mod = p => import(pathToFileURL(path.join(pluginRoot, 'scripts', p)).href);
const {runTournament} = await mod('concept-tournament.mjs');
const {writeResultsPage} = await mod('concept-results-page.mjs');
mkdirSync(path.dirname(path.resolve(out)), {recursive: true});
const started = Date.now();
const run = await runTournament(study, {
  allowLong: true,
  workers: Number(workers || 6),
  budgetSeconds: Number(budget || 7200),
  log: console.log,
  outDir: path.dirname(path.resolve(out)),
});
if (run.status !== 'ok') {
  console.error('study stopped:', JSON.stringify(run));
  process.exit(3);
}
writeFileSync(out, JSON.stringify(run.results) + '\n');
await writeResultsPage(run.results, html);
console.log(`Results: ${out}\nPage: ${html}\nWall time: ${Math.round((Date.now() - started) / 1000)} s`);
