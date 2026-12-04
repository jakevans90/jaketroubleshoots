const test = require('node:test');
const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const { join } = require('node:path');
const { searchLinks, sourceMatches, observedWithinDays, postingMatches, validatePulseSnapshot, displayDate, freshnessText, sortPostingsByObservation, stateCountMap, stateNames, stateSearch, trackOpeningClick, bindDegreeExampleClicks } = require('../jobs.js');

test('searches encode user text as query parameters, not URL structure', () => {
  const links = searchLinks('imaging service engineer', 'A&B #1 / PA');
  const linkedin = new URL(links.linkedin);
  assert.equal(linkedin.origin, 'https://www.linkedin.com');
  assert.equal(linkedin.searchParams.get('keywords'), 'imaging service engineer');
  assert.equal(linkedin.searchParams.get('location'), 'A&B #1 / PA');
  assert.equal(new URL(links.google).searchParams.get('q'), 'imaging service engineer jobs A&B #1 / PA');
});
test('blank location does not narrow the search', () => {
  assert.equal(new URL(searchLinks('BMET', '  ').linkedin).searchParams.has('location'), false);
});
test('employer type and all search words combine; clearing matches all', () => {
  assert.ok(sourceMatches('oem_manufacturer', 'GE HealthCare imaging field service', 'oem_manufacturer', 'IMAGING ge'));
  assert.equal(sourceMatches('dialysis', 'DaVita biomedical', 'oem_manufacturer', ''), false);
  assert.equal(sourceMatches('dialysis', 'DaVita biomedical', '', 'no such company'), false);
  assert.ok(sourceMatches('dialysis', 'DaVita biomedical', '', ''));
});

const posting = {
  id: 'job_1',
  title: 'Biomedical Equipment Technician II',
  employer: 'Example Health',
  employerId: 'emp_1',
  employerType: 'health-system',
  employerTypeLabel: 'Hospital / Health System',
  location: 'Pittsburgh, PA',
  state: 'PA',
  remote: true,
  roleCategory: 'BMET / Biomedical Equipment Technician',
  roleCategoryId: 'bmet',
  salary: null,
  postedDate: null,
  firstObserved: '2026-10-21T12:00:00Z',
  lastObserved: '2026-11-22T12:00:00Z',
  freshness: 'recent',
  url: 'https://example.com/jobs/1',
};

test('Hiring Pulse filters combine employer, role, state, keyword, and remote', () => {
  assert.ok(postingMatches(posting, { employer: 'emp_1', employerType: 'health-system', role: 'bmet', state: 'PA', keyword: 'equipment pittsburgh', remote: true }));
  assert.equal(postingMatches(posting, { employer: '', employerType: 'oem', role: '', state: '', keyword: '', remote: false }), false);
  assert.equal(postingMatches(posting, { employer: '', role: 'imaging-service', state: '', keyword: '', remote: false }), false);
  assert.equal(postingMatches(posting, { employer: '', role: '', state: '', keyword: '', remote: false }), true);
});

test('aging postings stay hidden unless explicitly included', () => {
  const aging = { ...posting, freshness: 'aging', lastObserved: '2026-10-01T12:00:00Z' };
  assert.equal(postingMatches(aging, { employer: '', role: '', state: '', keyword: '', remote: false, includeAging: false }), false);
  assert.equal(postingMatches(aging, { employer: '', role: '', state: '', keyword: '', remote: false, includeAging: true }), true);
  assert.equal(freshnessText(aging), 'Aging posting · Last observed Oct 1, 2026');
});

test('new-to-Pulse filter uses first observation relative to the snapshot refresh', () => {
  const referenceDate = '2026-11-25T12:00:00Z';
  const filters = { newOnly: true, referenceDate };
  assert.equal(observedWithinDays('2026-11-18T12:00:00Z', referenceDate, 7), true);
  assert.equal(observedWithinDays('2026-11-18T11:59:59Z', referenceDate, 7), false);
  assert.equal(observedWithinDays('2026-11-26T12:00:00Z', referenceDate, 7), false);
  assert.equal(observedWithinDays(null, referenceDate, 7), false);
  assert.equal(postingMatches({ ...posting, firstObserved: '2026-11-25T09:00:00Z' }, filters), true);
  assert.equal(postingMatches(posting, filters), false);
  assert.equal(postingMatches({ ...posting, firstObserved: null }, filters), false);
  assert.equal(postingMatches({ ...posting, firstObserved: '2026-11-25T09:00:00Z', freshness: 'aging' }, filters), false);
});

test('postings sort by most recent observation without mutating the catalog', () => {
  const older = { ...posting, id: 'job_older', lastObserved: '2026-11-20T12:00:00Z' };
  const original = [older, posting];
  const sorted = sortPostingsByObservation(original);
  assert.deepEqual(sorted.map(item => item.id), ['job_1', 'job_older']);
  assert.deepEqual(original.map(item => item.id), ['job_older', 'job_1']);
});

test('Hiring Pulse snapshot validation rejects duplicate and unsafe canonical URLs', () => {
  const snapshot = { schemaVersion: 1, availability: 'available', postings: [posting] };
  assert.ok(validatePulseSnapshot(snapshot));
  assert.equal(validatePulseSnapshot({ ...snapshot, postings: [posting, { ...posting }] }), false);
  assert.equal(validatePulseSnapshot({ ...snapshot, postings: [{ ...posting, url: 'http://example.com/jobs/1' }] }), false);
  assert.equal(validatePulseSnapshot({ ...snapshot, postings: [{ ...posting, lastObserved: null }] }), false);
  assert.equal(validatePulseSnapshot({ ...snapshot, postings: [{ ...posting, lastObserved: 'not-a-date' }] }), false);
  assert.equal(validatePulseSnapshot({ ...snapshot, postings: [{ ...posting, freshness: 'unknown' }] }), false);
  assert.equal(validatePulseSnapshot({ schemaVersion: 1, availability: 'unavailable', postings: [] }), false);
});

test('optional dates render only when valid and missing values stay blank', () => {
  assert.equal(displayDate(null), '');
  assert.equal(displayDate('not-a-date'), '');
  assert.equal(displayDate('2026-10-21'), 'Oct 21, 2026');
});

test('state browser counts postings and lists every state alphabetically', () => {
  const counts = stateCountMap([posting, { ...posting, id: 'job_2' }, { ...posting, id: 'job_3', state: 'OH' }]);
  assert.equal(counts.get('PA'), 2);
  assert.equal(counts.get('OH'), 1);
  assert.equal(stateNames.size, 51);
  assert.equal(stateNames.get('PA'), 'Pennsylvania');
  const names = [...stateNames.values()];
  assert.deepEqual(names, [...names].sort((a, b) => a.localeCompare(b)));
});

test('a state fallback searches beyond the observed sample without losing the role', () => {
  const result = stateSearch('WV', 'BMET / Biomedical Equipment Technician');
  assert.equal(result.place, 'West Virginia');
  assert.equal(new URL(result.url).searchParams.get('q'), 'Biomedical Equipment Technician jobs West Virginia');
  assert.equal(new URL(stateSearch('WY', 'All roles').url).searchParams.get('q'), 'biomedical equipment technician jobs Wyoming');
  assert.equal(stateSearch('', 'Imaging Service'), null);
});

test('homepage and jobs hero link directly to the existing postings heading', () => {
  const home = readFileSync(join(__dirname, '../index.html'), 'utf8');
  const jobs = readFileSync(join(__dirname, '../biomed-jobs.html'), 'utf8');
  assert.match(home, /href="biomed-jobs.html#pulse-openings-heading"[^>]*>Browse Current Openings/);
  assert.match(jobs, /href="#pulse-openings-heading"[^>]*>Explore Live Openings/);
  assert.match(jobs, /<h3 id="pulse-openings-heading">/);
  assert.match(jobs, /href="#hiring-pulse">Hiring Pulse/);
});

test('posting clicks send only listing metadata through existing production analytics', () => {
  const calls = [];
  const send = (...args) => calls.push(args);
  trackOpeningClick(undefined, 'jaketroubleshoots.com', posting);
  trackOpeningClick(send, 'localhost', posting);
  assert.deepEqual(calls, []);
  trackOpeningClick(send, 'jaketroubleshoots.com', posting);
  assert.deepEqual(calls[0], ['event', 'htm_job_click', {
    htm_listing_id: posting.id, htm_placement: 'hiring-pulse',
    htm_employer: 'Example Health', htm_employer_type: 'health-system', htm_role: 'bmet', htm_state: 'PA',
  }]);
  trackOpeningClick(send, 'www.jaketroubleshoots.com', { ...posting, state: null });
  assert.equal(Object.hasOwn(calls[1][2], 'htm_state'), false);
});

test('degree-flexible clicks use the same event with distinct posting IDs and placement', () => {
  const jobs = readFileSync(join(__dirname, '../biomed-jobs.html'), 'utf8');
  const snapshot = JSON.parse(readFileSync(join(__dirname, '../data/htm-hiring-pulse-public.json'), 'utf8'));
  const section = jobs.split('<section id="biomed-without-college"')[1].split('</section>')[0];
  const links = [...section.matchAll(/data-listing-id="([^"]+)" data-employer="([^"]+)" data-state="([^"]+)" href="([^"]+)"/g)]
    .map(([, listingId, employer, state, url]) => ({
      dataset: { listingId, employer, state },
      url,
      addEventListener(name, click) { assert.equal(name, 'click'); this.click = click; },
    }));
  assert.equal(links.length, 3);
  assert.equal(new Set(links.map(link => link.dataset.listingId)).size, links.length);
  const calls = [];
  const send = (...args) => calls.push(args);
  bindDegreeExampleClicks({
    querySelectorAll(selector) { assert.equal(selector, 'a[data-listing-id]'); return links; },
  }, posting => trackOpeningClick(send, 'jaketroubleshoots.com', posting, 'degree-flexible'));
  assert.equal(calls.length, 0);
  for (const link of links) link.click();
  assert.equal(calls.length, 3);
  links.forEach((link, i) => {
    const event = calls[i];
    assert.deepEqual(event, ['event', 'htm_job_click', {
      htm_listing_id: link.dataset.listingId, htm_placement: 'degree-flexible',
      htm_employer: link.dataset.employer, htm_employer_type: 'health-system', htm_role: 'bmet', htm_state: 'MD',
    }]);
    const feedPosting = snapshot.postings.find(posting => posting.url.replace(/\/$/, '') === link.url.replace(/\/$/, ''));
    if (feedPosting) assert.equal(event[2].htm_listing_id, feedPosting.id);
  });
});

test('the no-degree pilot is reachable and dates its employer examples', () => {
  const jobs = readFileSync(join(__dirname, '../biomed-jobs.html'), 'utf8');
  assert.match(jobs, /href="#biomed-without-college"/);
  const section = jobs.match(/<section id="biomed-without-college"[\s\S]*?<\/section>/)?.[0];
  assert.ok(section);
  assert.equal((section.match(/<li>/g) || []).length, 3);
  assert.equal((section.match(/href="https:\/\//g) || []).length, 3);
  assert.match(section, /<time datetime="2026-12-02">/);
  assert.match(section, /href="#find-jobs"/);
});
