const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const HubCanonical = require('../hub-canonical.js');

const root = path.resolve(__dirname, '..');
const cases = [
  ['model', 'MAC VU360', 'mac-vu360'],
  ['model', 'Progressa', 'progressa'],
  ['manufacturer', 'GE Healthcare', 'ge-healthcare'],
  ['manufacturer', 'Hillrom', 'hillrom'],
  ['asset', 'Electrocardiograph (EKG) Machine', 'ekg-machine'],
  ['asset', 'Hospital Bed', 'hospital-bed'],
];

function documentMock() {
  const head = [];
  return {
    head: { appendChild(node) { head.push(node); } },
    createElement(tag) { return { tag, remove() { head.splice(head.indexOf(this), 1); } }; },
    querySelector(selector) {
      if (selector === 'meta[name="robots"]') return head.find(node => node.tag === 'meta' && node.name === 'robots');
      return null;
    },
    querySelectorAll(selector) {
      if (selector === 'link[rel="canonical"]') return head.filter(node => node.tag === 'link' && node.rel === 'canonical');
      return [];
    },
  };
}

test('representative published hubs get exactly one preferred canonical', () => {
  for (const [kind, name, slug] of cases) {
    const inventory = require(`../data/hub-${kind}.json`);
    assert.ok(inventory.some(hub => hub.name === name && hub.slug === slug));
    const doc = documentMock();
    assert.equal(HubCanonical.apply(doc, kind, slug, inventory), true);
    assert.equal(HubCanonical.apply(doc, kind, slug, inventory), true);
    const links = doc.querySelectorAll('link[rel="canonical"]');
    assert.equal(links.length, 1);
    assert.equal(links[0].href, `https://jaketroubleshoots.com/hub-${kind}.html?slug=${slug}`);
    assert.equal(doc.querySelector('meta[name="robots"]'), undefined);
  }
});

test('tracking and fragments are excluded; missing, empty, malformed and duplicate slugs are rejected', () => {
  assert.equal(HubCanonical.readSlug('?slug=mac-vu360&utm_source=email#extra'), 'mac-vu360');
  for (const search of ['', '?slug=', '?slug=bad%2Fslug', '?slug=a&slug=b', '?slug=%20mac-vu360']) {
    assert.equal(HubCanonical.readSlug(search), null, search);
  }
});

test('nonexistent, unpublished and duplicate catalog records cannot self-canonicalize', () => {
  const inventory = require('../data/hub-model.json');
  const doc = documentMock();
  assert.equal(HubCanonical.apply(doc, 'model', 'not-a-real-model', inventory), false);
  assert.equal(doc.querySelectorAll('link[rel="canonical"]').length, 0);
  assert.equal(doc.querySelector('meta[name="robots"]').content, 'noindex,follow');
  assert.equal(HubCanonical.canonicalFor('model', 'mac-vu360', [
    { slug: 'mac-vu360', url: 'hub-model.html?slug=mac-vu360', flags: { exists: false } },
  ]), null);
  const record = inventory.find(hub => hub.slug === 'mac-vu360');
  assert.equal(HubCanonical.canonicalFor('model', 'mac-vu360', [record, record]), null);
});

test('shared templates contain no conflicting initial canonical or static noindex', () => {
  for (const kind of ['model', 'manufacturer', 'asset']) {
    const html = fs.readFileSync(path.join(root, `hub-${kind}.html`), 'utf8');
    assert.doesNotMatch(html, /<link\s+rel="canonical"/i);
    assert.doesNotMatch(html, /<meta\s+name="robots"\s+content="noindex/i);
    assert.match(html, /<script src="hub-canonical\.js"><\/script>/);
  }
  const legacy = fs.readFileSync(path.join(root, 'add-canonicals.js'), 'utf8');
  for (const kind of ['model', 'manufacturer', 'asset']) {
    assert.match(legacy, new RegExp(`hub-${kind}\\.html`));
  }
});

test('published static equipment links use known hub slugs', () => {
  const known = Object.fromEntries(['model', 'manufacturer', 'asset'].map(kind => [
    kind,
    new Set(require(`../data/hub-${kind}.json`).filter(hub => hub.flags?.exists).map(hub => hub.slug)),
  ]));
  const invalid = [];
  for (const directory of ['.', 'guides', 'preventive-maintenance', 'biomed-basics', 'directory']) {
    for (const file of fs.readdirSync(path.join(root, directory)).filter(name => name.endsWith('.html'))) {
      const html = fs.readFileSync(path.join(root, directory, file), 'utf8');
      for (const match of html.matchAll(/href=["'][^"']*hub-(model|manufacturer|asset)\.html\?slug=([^"'&#]+)/g)) {
        if (!known[match[1]].has(match[2])) invalid.push(`${directory}/${file}: ${match[1]}/${match[2]}`);
      }
    }
  }
  assert.deepEqual(invalid, []);
});
