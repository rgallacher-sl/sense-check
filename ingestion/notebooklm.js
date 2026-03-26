#!/usr/bin/env node
/**
 * Scrapes NotebookLM notebooks whose title contains "to add",
 * extracts the Notebook Guide content, and writes to knowledge/.
 *
 * Usage:
 *   cd ingestion && npm run notebooklm
 *   cd ingestion && npm run notebooklm:reset   # clear saved session and re-login
 *
 * First run: opens a browser — log in to Google, wait for notebooks to appear, press Enter.
 * Subsequent runs: reuses the saved session automatically.
 */

import { chromium } from 'playwright';
import { createHash } from 'crypto';
import { readFileSync, writeFileSync, existsSync, mkdirSync, rmSync } from 'fs';
import { join, dirname } from 'path';
import { fileURLToPath } from 'url';

const __dirname = dirname(fileURLToPath(import.meta.url));

const MANIFEST   = join(__dirname, 'manifest.json');
const KNOWLEDGE  = join(__dirname, '..', 'knowledge');
const NLM_URL    = 'https://notebooklm.google.com';

// ── Helpers ──────────────────────────────────────────────────────────────────

function loadManifest() {
  return existsSync(MANIFEST) ? JSON.parse(readFileSync(MANIFEST, 'utf8')) : { sources: [] };
}

function saveManifest(m) {
  writeFileSync(MANIFEST, JSON.stringify(m, null, 2));
}

function shortHash(text) {
  return createHash('sha256').update(text).digest('hex').slice(0, 12);
}

function titleToFilename(title) {
  return title
    .replace(/\s*to add\s*/gi, '')
    .trim()
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '');
}

// ── Session ───────────────────────────────────────────────────────────────────

const PROFILE_DIR  = join(__dirname, '.auth', 'browser-profile');
const LOGGED_IN_FLAG = join(__dirname, '.auth', 'logged-in');

async function getSession(page) {
  const resetFlag = process.argv.includes('--reset-session');
  if (resetFlag && existsSync(LOGGED_IN_FLAG)) {
    rmSync(LOGGED_IN_FLAG);
    console.log('Session flag cleared — you will be prompted to log in again.\n');
  }

  if (existsSync(LOGGED_IN_FLAG)) return; // already authenticated in this profile

  console.log('Please sign in to Google in the browser window that just opened.');
  console.log('Waiting for you to log in — the script will continue automatically...\n');
  await page.goto(NLM_URL);

  // Poll until we're on the NotebookLM home page (not a Google login/error page)
  let waited = 0;
  while (waited < 300_000) { // wait up to 5 minutes
    const url = page.url();
    if (url.startsWith('https://notebooklm.google.com') && !url.includes('accounts.google')) {
      // Also check that notebook content has loaded (not just a redirect)
      const hasContent = await page.evaluate(() =>
        document.querySelectorAll('mat-card, [role="main"]').length > 0
      );
      if (hasContent) break;
    }
    await page.waitForTimeout(2000);
    waited += 2000;
    process.stdout.write('.');
  }
  console.log('\nLogged in — continuing.\n');

  writeFileSync(LOGGED_IN_FLAG, new Date().toISOString());
}

// ── Notebook discovery ────────────────────────────────────────────────────────

async function findMatchingNotebooks(page) {
  await page.goto(NLM_URL);
  await page.waitForLoadState('networkidle');
  await page.waitForTimeout(2000);

  // Debug screenshot — useful if no notebooks are found
  await page.screenshot({ path: join(__dirname, 'debug-home.png'), fullPage: true });

  const titles = await page.evaluate(() => {
    const seen = new Set();
    const results = [];

    // NotebookLM renders notebook cards; try several heading selectors
    const candidates = [
      ...document.querySelectorAll('mat-card-title'),
      ...document.querySelectorAll('mat-card h3, mat-card h2'),
      ...document.querySelectorAll('[role="heading"]'),
      ...document.querySelectorAll('.notebook-title, .project-title'),
    ];

    for (const el of candidates) {
      const text = el.textContent?.trim();
      if (!text || seen.has(text)) continue;
      seen.add(text);
      if (/to add/i.test(text)) results.push(text);
    }

    return results;
  });

  return titles;
}

// ── Navigate into a notebook ──────────────────────────────────────────────────

async function openNotebook(page, title) {
  await page.goto(NLM_URL);
  await page.waitForLoadState('networkidle');
  await page.waitForTimeout(1500);

  // Click the card whose heading matches the title
  const heading = page.getByText(title, { exact: true }).first();
  await heading.waitFor({ state: 'visible', timeout: 10_000 });
  await heading.click();

  await page.waitForLoadState('networkidle');
  await page.waitForTimeout(3000); // Angular needs time to settle

  await page.screenshot({ path: join(__dirname, 'debug-notebook.png'), fullPage: true });
}

// ── Extract guide content ─────────────────────────────────────────────────────

const GUIDE_SELECTORS = [
  'notebook-guide',
  'discovery-panel',
  '[data-test="notebook-guide"]',
  '.notebook-guide',
  '.guide-panel',
];

async function extractGuideContent(page, title) {
  // Try to locate the guide panel by known component/class selectors
  let guideEl = null;
  for (const sel of GUIDE_SELECTORS) {
    const loc = page.locator(sel).first();
    if (await loc.count() > 0) { guideEl = loc; break; }
  }

  if (guideEl) {
    // Expand any collapsed sections before reading
    const collapsed = guideEl.locator('[aria-expanded="false"]');
    const n = await collapsed.count();
    for (let i = 0; i < n; i++) {
      await collapsed.nth(i).click().catch(() => {});
      await page.waitForTimeout(400);
    }
    const raw = await guideEl.textContent();
    return raw?.trim() ? formatContent(title, raw) : null;
  }

  // Fallback: grab all visible text from the page and let the user sort it out
  console.log('  Guide panel selector not matched — falling back to full page text.');
  console.log('  Check ingestion/debug-notebook.png and update GUIDE_SELECTORS in notebooklm.js if needed.\n');
  const raw = await page.evaluate(() => document.body.innerText);
  return raw?.trim() ? formatContent(title, raw) : null;
}

function formatContent(title, raw) {
  const cleanTitle = title.replace(/\s*to add\s*/gi, '').trim();
  const date = new Date().toISOString().split('T')[0];
  const body = raw.replace(/[ \t]+/g, ' ').replace(/\n{3,}/g, '\n\n').trim();
  return `# ${cleanTitle}\n\n> Ingested from NotebookLM on ${date}.\n\n${body}`;
}

// ── Main ──────────────────────────────────────────────────────────────────────

async function main() {
  const manifest = loadManifest();

  // Use a persistent context (real browser profile dir) so Google doesn't flag automation
  mkdirSync(PROFILE_DIR, { recursive: true });

  const context = await chromium.launchPersistentContext(PROFILE_DIR, {
    headless: false,
    ignoreDefaultArgs: ['--enable-automation'],
    args: ['--disable-blink-features=AutomationControlled'],
  });
  const page = context.pages()[0] ?? await context.newPage();

  await getSession(page);

  const titles = await findMatchingNotebooks(page);

  if (titles.length === 0) {
    console.log('No notebooks found with "to add" in the title.');
    console.log('Check ingestion/debug-home.png to inspect the page.\n');
    await browser.close();
    return;
  }

  console.log(`Found ${titles.length} notebook(s):`);
  titles.forEach(t => console.log(`  - ${t}`));
  console.log();

  for (const title of titles) {
    console.log(`Processing: ${title}`);

    try {
      await openNotebook(page, title);
      const content = await extractGuideContent(page, title);

      if (!content) {
        console.log('  No content extracted — check ingestion/debug-notebook.png\n');
        continue;
      }

      const hash = shortHash(content);
      const filename = titleToFilename(title);
      const outPath = join(KNOWLEDGE, `${filename}.md`);

      const existing = manifest.sources.find(s => s.title === title);
      if (existing?.hash === hash) {
        console.log('  Unchanged — skipping\n');
        continue;
      }

      writeFileSync(outPath, content, 'utf8');
      console.log(`  Written → knowledge/${filename}.md\n`);

      const now = new Date().toISOString();
      if (existing) {
        Object.assign(existing, { hash, updatedAt: now, file: `knowledge/${filename}.md` });
      } else {
        manifest.sources.push({
          title,
          file: `knowledge/${filename}.md`,
          hash,
          ingestedAt: now,
          updatedAt: now,
        });
      }
      saveManifest(manifest);

    } catch (err) {
      console.error(`  Error: ${err.message}\n`);
    }
  }

  console.log('Done.');
  await browser.close();
}

main().catch(err => {
  console.error('Fatal:', err.message);
  process.exit(1);
});
