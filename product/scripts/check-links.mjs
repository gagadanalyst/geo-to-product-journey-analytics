#!/usr/bin/env node
/**
 * Validate links in the generated Astro site.
 *
 * Internal page, asset and fragment links are hard failures. External HTTP links
 * are checked as well; 403/429 and network-level blocks are reported as warnings
 * because many documentation hosts rate-limit automated requests.
 */
import { readdir, readFile, access } from "node:fs/promises";
import path from "node:path";

const root = process.cwd();
const dist = path.join(root, "dist");
const config = await readFile(path.join(root, "astro.config.mjs"), "utf8");
const baseMatch = config.match(/base:\s*["']([^"']+)["']/);
const siteMatch = config.match(/site:\s*["']([^"']+)["']/);
if (!baseMatch || !siteMatch) {
  throw new Error("Could not read site and base from astro.config.mjs");
}
const basePath = "/" + baseMatch[1].replace(/^\/+|\/+$/g, "");
const siteOrigin = new URL(siteMatch[1]).origin;
const siteBase = siteOrigin + basePath + "/";
const htmlFiles = [];

async function walk(directory) {
  for (const entry of await readdir(directory, { withFileTypes: true })) {
    const absolute = path.join(directory, entry.name);
    if (entry.isDirectory()) await walk(absolute);
    else if (entry.isFile() && entry.name.endsWith(".html")) htmlFiles.push(absolute);
  }
}

function decodeEntities(value) {
  return value.replaceAll("&amp;", "&").replaceAll("&#39;", "'").replaceAll("&quot;", '"').replaceAll("&lt;", "<").replaceAll("&gt;", ">");
}

function localFileForUrl(url) {
  let pathname = decodeURIComponent(url.pathname);
  if (pathname === basePath || pathname === basePath + "/") pathname = "/";
  else if (pathname.startsWith(basePath + "/")) pathname = pathname.slice(basePath.length);
  else return null;
  if (pathname.endsWith("/")) pathname += "index.html";
  else if (!path.posix.extname(pathname)) pathname += "/index.html";
  return path.join(dist, pathname.replace(/^\/+/, ""));
}

await access(dist);
await walk(dist);
if (htmlFiles.length === 0) throw new Error("No generated HTML files found in product/dist");

const internalErrors = [];
const externalUrls = new Set();
let internalCount = 0;
let externalCount = 0;

for (const htmlFile of htmlFiles) {
  const html = await readFile(htmlFile, "utf8");
  const ids = new Set([...html.matchAll(/\bid=["']([^"']+)["']/g)].map((match) => decodeEntities(match[1])));
  const relative = path.relative(dist, htmlFile).split(path.sep).join("/");
  const pagePath = relative.endsWith("index.html") ? relative.slice(0, -"index.html".length) : relative;
  const pageUrl = siteBase + pagePath;
  const attributes = [...html.matchAll(/\b(?:href|src)=["']([^"']+)["']/g)];

  for (const match of attributes) {
    const tagStart = html.lastIndexOf("<", match.index);
    const tagEnd = html.indexOf(">", match.index);
    const tag = tagStart >= 0 && tagEnd >= 0 ? html.slice(tagStart, tagEnd + 1) : "";
    if (/^<link\\b/i.test(tag) && /rel=["'][^"']*(?:preconnect|dns-prefetch)/i.test(tag)) continue;
    const raw = decodeEntities(match[1].trim());
    if (!raw || /^(?:mailto:|tel:|javascript:|data:)/i.test(raw)) continue;
    let url;
    try {
      url = new URL(raw, pageUrl);
    } catch {
      internalErrors.push(`${relative}: invalid URL "${raw}"`);
      continue;
    }

    if (url.origin !== siteOrigin) {
      if (url.protocol === "http:" || url.protocol === "https:") externalUrls.add(url.href);
      continue;
    }

    const target = localFileForUrl(url);
    if (!target) {
      internalErrors.push(`${relative}: internal URL is outside configured base path: ${url.href}`);
      continue;
    }
    internalCount += 1;
    try {
      const targetHtml = target.endsWith(".html");
      await access(target);
      if (targetHtml && url.hash) {
        const targetContent = target === htmlFile ? html : await readFile(target, "utf8");
        const targetIds = new Set([...targetContent.matchAll(/\bid=["']([^"']+)["']/g)].map((item) => decodeEntities(item[1])));
        const fragment = decodeURIComponent(url.hash.slice(1));
        if (!targetIds.has(fragment)) internalErrors.push(`${relative}: missing fragment ${url.hash} in ${path.relative(dist, target)}`);
      }
    } catch {
      internalErrors.push(`${relative}: missing internal target ${url.pathname}`);
    }
  }
}

async function checkExternal(urlString) {
  const url = new URL(urlString);
  try {
    let response = await fetch(url, { method: "HEAD", redirect: "follow", signal: AbortSignal.timeout(12000) });
    if (response.status === 404 || response.status === 405 || response.status === 501) {
      response = await fetch(url, { method: "GET", redirect: "follow", signal: AbortSignal.timeout(12000) });
    }
    if (response.status === 403 || response.status === 429) {
      return { kind: "warning", message: `${response.status} (host blocks or rate-limits automated checks)` };
    }
    if (!response.ok) return { kind: "error", message: `HTTP ${response.status}` };
    return { kind: "ok" };
  } catch (error) {
    return { kind: "warning", message: error.name === "TimeoutError" ? "request timed out" : error.message };
  }
}

const externalEntries = [...externalUrls];
const externalResults = [];
for (let index = 0; index < externalEntries.length; index += 6) {
  const batch = externalEntries.slice(index, index + 6);
  externalResults.push(...await Promise.all(batch.map(async (url) => [url, await checkExternal(url)])));
}
const externalErrors = externalResults.filter(([, result]) => result.kind === "error");
const externalWarnings = externalResults.filter(([, result]) => result.kind === "warning");
externalCount = externalUrls.size;

console.log(`Checked ${htmlFiles.length} generated pages, ${internalCount} internal links/assets and ${externalCount} unique external URLs.`);
if (internalErrors.length) {
  console.error("\nInternal link failures:");
  for (const error of internalErrors) console.error(`- ${error}`);
}
if (externalErrors.length) {
  console.error("\nExternal HTTP failures:");
  for (const [url, result] of externalErrors) console.error(`- ${url}: ${result.message}`);
}
if (externalWarnings.length) {
  console.warn(`\nExternal URLs not fully verifiable (${externalWarnings.length}; treated as warnings):`);
  for (const [url, result] of externalWarnings) console.warn(`- ${url}: ${result.message}`);
}
if (internalErrors.length || externalErrors.length) process.exitCode = 1;
else console.log("Link validation passed (automated-access warnings are non-blocking).");
