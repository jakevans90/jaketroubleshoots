/* Progressive enhancement: direct links and the Indeed form work without JS. */
(function () {
  'use strict';

  function searchLinks(role, location) {
    const term = role.trim();
    const place = location.trim();
    const linkedin = new URL('https://www.linkedin.com/jobs/search/');
    linkedin.searchParams.set('keywords', term);
    if (place) linkedin.searchParams.set('location', place);
    const google = new URL('https://www.google.com/search');
    google.searchParams.set('q', [term, 'jobs', place].filter(Boolean).join(' '));
    return { linkedin: linkedin.href, google: google.href };
  }

  function sourceMatches(sourceType, sourceText, type, query) {
    return (!type || sourceType === type) && query.trim().toLowerCase().split(/\s+/).every(term => sourceText.toLowerCase().includes(term));
  }

  function observedWithinDays(value, reference, days) {
    const observed = Date.parse(value);
    const refreshed = Date.parse(reference);
    return Number.isFinite(observed) && Number.isFinite(refreshed) &&
      observed <= refreshed && refreshed - observed <= days * 86400000;
  }

  function postingMatches(posting, filters) {
    const haystack = [posting.title, posting.employer, posting.location, posting.roleCategory].filter(Boolean).join(' ').toLowerCase();
    const words = (filters.keyword || '').trim().toLowerCase().split(/\s+/).filter(Boolean);
    return (!filters.employer || posting.employerId === filters.employer) &&
      (!filters.employerType || posting.employerType === filters.employerType) &&
      (!filters.role || posting.roleCategoryId === filters.role) &&
      (!filters.state || posting.state === filters.state) &&
      (!filters.remote || posting.remote === true) &&
      (!filters.newOnly || observedWithinDays(posting.firstObserved, filters.referenceDate, 7)) &&
      (filters.includeAging || posting.freshness !== 'aging') &&
      words.every(word => haystack.includes(word));
  }

  function validatePulseSnapshot(snapshot) {
    if (!snapshot || snapshot.schemaVersion !== 1 || snapshot.availability !== 'available' || !Array.isArray(snapshot.postings) || !snapshot.postings.length) return false;
    const ids = new Set();
    const urls = new Set();
    return snapshot.postings.every(posting => {
      let url;
      try { url = new URL(posting.url); } catch (_) { return false; }
      if (url.protocol !== 'https:' || !posting.id || !posting.title || !posting.employer || !displayDate(posting.lastObserved) ||
          !['recent', 'retained', 'aging'].includes(posting.freshness) || ids.has(posting.id) || urls.has(url.href)) return false;
      ids.add(posting.id);
      urls.add(url.href);
      return true;
    });
  }

  function displayDate(value) {
    if (!value) return '';
    const parsed = new Date(value.length === 10 ? `${value}T00:00:00Z` : value);
    return Number.isNaN(parsed.valueOf()) ? '' : new Intl.DateTimeFormat('en-US', { month: 'short', day: 'numeric', year: 'numeric', timeZone: 'UTC' }).format(parsed);
  }

  function freshnessText(posting) {
    const observed = displayDate(posting.lastObserved);
    if (!observed) return '';
    if (posting.freshness === 'recent') return `Recently observed · ${observed}`;
    if (posting.freshness === 'aging') return `Aging posting · Last observed ${observed}`;
    return `Last observed ${observed}`;
  }

  function sortPostingsByObservation(postings) {
    return [...postings].sort((left, right) => {
      const dateDifference = new Date(right.lastObserved).valueOf() - new Date(left.lastObserved).valueOf();
      if (dateDifference) return dateDifference;
      return left.employer.localeCompare(right.employer) || left.title.localeCompare(right.title) || left.url.localeCompare(right.url);
    });
  }

  const stateNames = new Map([
    ['AL', 'Alabama'], ['AK', 'Alaska'], ['AZ', 'Arizona'], ['AR', 'Arkansas'], ['CA', 'California'],
    ['CO', 'Colorado'], ['CT', 'Connecticut'], ['DE', 'Delaware'], ['DC', 'District of Columbia'],
    ['FL', 'Florida'], ['GA', 'Georgia'], ['HI', 'Hawaii'], ['ID', 'Idaho'], ['IL', 'Illinois'],
    ['IN', 'Indiana'], ['IA', 'Iowa'], ['KS', 'Kansas'], ['KY', 'Kentucky'], ['LA', 'Louisiana'],
    ['ME', 'Maine'], ['MD', 'Maryland'], ['MA', 'Massachusetts'], ['MI', 'Michigan'], ['MN', 'Minnesota'],
    ['MS', 'Mississippi'], ['MO', 'Missouri'], ['MT', 'Montana'], ['NE', 'Nebraska'], ['NV', 'Nevada'],
    ['NH', 'New Hampshire'], ['NJ', 'New Jersey'], ['NM', 'New Mexico'], ['NY', 'New York'],
    ['NC', 'North Carolina'], ['ND', 'North Dakota'], ['OH', 'Ohio'], ['OK', 'Oklahoma'],
    ['OR', 'Oregon'], ['PA', 'Pennsylvania'], ['RI', 'Rhode Island'], ['SC', 'South Carolina'],
    ['SD', 'South Dakota'], ['TN', 'Tennessee'], ['TX', 'Texas'], ['UT', 'Utah'], ['VT', 'Vermont'],
    ['VA', 'Virginia'], ['WA', 'Washington'], ['WV', 'West Virginia'], ['WI', 'Wisconsin'], ['WY', 'Wyoming'],
  ]);

  function stateSearch(state, roleLabel) {
    const place = stateNames.get(state);
    if (!place) return null;
    const role = roleLabel && roleLabel !== 'All roles'
      ? roleLabel.replace(/^BMET \/ /, '')
      : 'biomedical equipment technician';
    return { place, url: searchLinks(role, place).google };
  }

  function trackOpeningClick(gtag, hostname, posting, placement = 'hiring-pulse') {
    if (typeof gtag !== 'function' || !['jaketroubleshoots.com', 'www.jaketroubleshoots.com'].includes(hostname)) return;
    gtag('event', 'htm_job_click', {
      htm_listing_id: posting.id,
      htm_placement: placement,
      htm_employer: posting.employer,
      htm_employer_type: posting.employerType,
      htm_role: posting.roleCategoryId,
      ...(posting.state ? { htm_state: posting.state } : {}),
    });
  }

  function bindDegreeExampleClicks(root, onClick) {
    if (!root) return;
    root.querySelectorAll('a[data-listing-id]').forEach(link => {
      link.addEventListener('click', () => onClick({
        id: link.dataset.listingId,
        employer: link.dataset.employer,
        employerType: 'health-system',
        roleCategoryId: 'bmet',
        state: link.dataset.state,
      }));
    });
  }

  function stateCountMap(postings) {
    const counts = new Map();
    postings.forEach(posting => {
      if (posting.state) counts.set(posting.state, (counts.get(posting.state) || 0) + 1);
    });
    return counts;
  }

  if (typeof module !== 'undefined' && module.exports) module.exports = { searchLinks, sourceMatches, observedWithinDays, postingMatches, validatePulseSnapshot, displayDate, freshnessText, sortPostingsByObservation, stateCountMap, stateNames, stateSearch, trackOpeningClick, bindDegreeExampleClicks };
  if (typeof document === 'undefined') return;

  bindDegreeExampleClicks(document.getElementById('biomed-without-college'), posting =>
    trackOpeningClick(window.gtag, window.location.hostname, posting, 'degree-flexible'));

  const role = document.getElementById('jobs-role');
  const location = document.getElementById('jobs-location');
  const linkedin = document.getElementById('jobs-linkedin');
  const google = document.getElementById('jobs-google');
  function updateSearches() {
    const links = searchLinks(role.value, location.value);
    linkedin.href = links.linkedin;
    google.href = links.google;
  }
  role.addEventListener('change', updateSearches);
  location.addEventListener('input', updateSearches);
  updateSearches();
  linkedin.hidden = google.hidden = false;

  const filters = document.getElementById('jobs-directory-filters');
  const type = document.getElementById('employer-type');
  const query = document.getElementById('employer-search');
  const cards = Array.from(document.querySelectorAll('.jobs-employer-card'));
  const status = document.getElementById('jobs-directory-status');
  const empty = document.getElementById('jobs-no-employers');
  function filterSources() {
    let shown = 0;
    cards.forEach(card => {
      card.hidden = !sourceMatches(card.dataset.employerType, card.dataset.search, type.value, query.value);
      if (!card.hidden) shown += 1;
    });
    status.textContent = `${shown} of ${cards.length} employer career sources shown. No live vacancy counts.`;
    empty.hidden = shown !== 0;
  }
  filters.addEventListener('submit', event => event.preventDefault());
  type.addEventListener('change', filterSources);
  query.addEventListener('input', filterSources);
  filters.addEventListener('reset', () => {
    type.value = '';
    query.value = '';
    filterSources();
  });
  filters.hidden = false;
  filterSources();

  const pulseFilters = document.getElementById('pulse-filters');
  const pulseList = document.getElementById('pulse-openings-list');
  const pulseStatus = document.getElementById('pulse-openings-status');
  const pulseFallback = document.getElementById('pulse-openings-fallback');
  const pulseLoadMore = document.getElementById('pulse-load-more');
  const pulseStateSearch = document.getElementById('pulse-state-search');

  function addOption(select, value, label) {
    const option = document.createElement('option');
    option.value = value;
    option.textContent = label;
    select.appendChild(option);
  }

  function openingCard(posting) {
    const card = document.createElement('article');
    card.className = 'jobs-opening-card';
    const category = document.createElement('span');
    category.className = 'jobs-card-type';
    category.textContent = posting.roleCategory;
    const heading = document.createElement('h4');
    const link = document.createElement('a');
    link.href = posting.url;
    link.target = '_blank';
    link.rel = 'noopener';
    link.textContent = posting.title;
    link.addEventListener('click', () => trackOpeningClick(window.gtag, window.location.hostname, posting));
    heading.appendChild(link);
    const employer = document.createElement('p');
    employer.className = 'jobs-opening-employer';
    employer.textContent = posting.employer;
    const location = document.createElement('p');
    location.textContent = `${posting.location}${posting.remote ? ' · Remote' : ''}`;
    card.append(category, heading, employer, location);
    const freshness = document.createElement('p');
    freshness.className = `jobs-opening-freshness jobs-opening-freshness-${posting.freshness}`;
    freshness.textContent = freshnessText(posting);
    card.appendChild(freshness);
    const details = [];
    if (posting.salary) details.push(posting.salary);
    if (displayDate(posting.postedDate)) details.push(`Posted ${displayDate(posting.postedDate)}`);
    else if (displayDate(posting.firstObserved)) details.push(`First observed ${displayDate(posting.firstObserved)}`);
    if (details.length) {
      const meta = document.createElement('p');
      meta.className = 'jobs-opening-meta';
      meta.textContent = details.join(' · ');
      card.appendChild(meta);
    }
    return card;
  }

  async function initializePulse() {
    if (!pulseFilters || !pulseList || !pulseStatus || !pulseFallback || !pulseLoadMore) return;
    try {
      const response = await fetch('data/htm-hiring-pulse-public.json', { cache: 'no-cache' });
      if (!response.ok) throw new Error(`HTTP ${response.status}`);
      const snapshot = await response.json();
      if (!validatePulseSnapshot(snapshot)) throw new Error('Invalid Hiring Pulse snapshot');
      const postings = sortPostingsByObservation(snapshot.postings);
      const employerFilter = document.getElementById('pulse-employer');
      const employerTypeFilter = document.getElementById('pulse-employer-type');
      const roleFilter = document.getElementById('pulse-role');
      const stateFilter = document.getElementById('pulse-state');
      const keywordFilter = document.getElementById('pulse-keyword');
      const remoteFilter = document.getElementById('pulse-remote');
      const newFilter = document.getElementById('pulse-new');
      const agingFilter = document.getElementById('pulse-aging');
      const stateChart = document.getElementById('pulse-state-chart');
      const mapStatus = document.getElementById('pulse-map-status');
      const mapReset = document.getElementById('pulse-map-reset');
      const employers = new Map(postings.map(posting => [posting.employerId, posting.employer]));
      [...employers].sort((a, b) => a[1].localeCompare(b[1])).forEach(([id, name]) => addOption(employerFilter, id, name));
      const employerTypes = new Map(postings.map(posting => [posting.employerType, posting.employerTypeLabel]));
      [...employerTypes].sort((a, b) => a[1].localeCompare(b[1])).forEach(([id, name]) => addOption(employerTypeFilter, id, name));
      const roles = new Map(postings.map(posting => [posting.roleCategoryId, posting.roleCategory]));
      [...roles].sort((a, b) => a[1].localeCompare(b[1])).forEach(([id, name]) => addOption(roleFilter, id, name));
      stateNames.forEach((name, code) => addOption(stateFilter, code, `${name} (${code})`));
      let visibleLimit = 24;

      function currentStateCounts() {
        return stateCountMap(postings.filter(posting => postingMatches(posting, {
          newOnly: newFilter.checked,
          referenceDate: snapshot.lastUpdated,
          includeAging: agingFilter.checked,
        })));
      }

      function syncStateChart() {
        if (!stateChart) return;
        const selected = stateFilter.value;
        const stateCounts = currentStateCounts();
        stateChart.querySelectorAll('button[data-state]').forEach(button => {
          const code = button.dataset.state;
          const count = stateCounts.get(code) || 0;
          const active = button.dataset.state === selected;
          button.classList.toggle('is-selected', active);
          button.setAttribute('aria-pressed', String(active));
          button.setAttribute('aria-label', `${stateNames.get(code) || code}: ${count} ${count === 1 ? 'posting' : 'postings'} in the current view`);
          const total = button.querySelector('.jobs-state-count');
          if (total) total.textContent = `${code} · ${count}`;
        });
        if (mapReset) mapReset.hidden = !selected;
        if (mapStatus) {
          const count = stateCounts.get(selected) || 0;
          mapStatus.textContent = selected
            ? `${stateNames.get(selected) || selected}: ${count} ${count === 1 ? 'posting' : 'postings'} in the current view.`
            : `${stateCounts.size} states and districts have postings in the current view. Choose a state to narrow the list.`;
        }
      }

      function initializeStateChart() {
        if (!stateChart) return;
        const buttons = [...stateNames].map(([code, name]) => {
          const button = document.createElement('button');
          button.type = 'button';
          button.className = 'jobs-state-bar';
          button.dataset.state = code;
          button.setAttribute('aria-pressed', 'false');
          const label = document.createElement('span');
          label.className = 'jobs-state-bar-label';
          const fullName = document.createElement('strong');
          fullName.textContent = name;
          const total = document.createElement('span');
          total.className = 'jobs-state-count';
          label.append(fullName, total);
          button.appendChild(label);
          button.addEventListener('click', () => {
            stateFilter.value = code;
            renderOpenings(true);
            document.getElementById('pulse-openings-heading').scrollIntoView({ behavior: 'smooth', block: 'start' });
          });
          return button;
        });
        stateChart.replaceChildren(...buttons);
        stateChart.hidden = false;
        if (mapReset) mapReset.addEventListener('click', () => {
          stateFilter.value = '';
          renderOpenings(true);
        });
        syncStateChart();
      }

      function renderOpenings(resetLimit) {
        if (resetLimit) visibleLimit = 24;
        const currentFilters = {
          employer: employerFilter.value,
          employerType: employerTypeFilter.value,
          role: roleFilter.value,
          state: stateFilter.value,
          keyword: keywordFilter.value,
          remote: remoteFilter.checked,
          newOnly: newFilter.checked,
          referenceDate: snapshot.lastUpdated,
          includeAging: agingFilter.checked,
        };
        const allMatching = postings.filter(posting => postingMatches(posting, { ...currentFilters, includeAging: true }));
        const matches = postings.filter(posting => postingMatches(posting, currentFilters));
        if (newFilter.checked) matches.sort((left, right) => Date.parse(right.firstObserved) - Date.parse(left.firstObserved));
        pulseList.replaceChildren(...matches.slice(0, visibleLimit).map(openingCard));
        const shown = Math.min(matches.length, visibleLimit);
        const agingHidden = allMatching.length - matches.length;
        pulseStatus.textContent = matches.length
          ? `Showing ${shown} of ${matches.length} matching openings.${agingHidden ? ` ${agingHidden} aging ${agingHidden === 1 ? 'posting is' : 'postings are'} hidden.` : ''}`
          : `No listings in our tracked sources match these filters.${agingHidden ? ` ${agingHidden} aging ${agingHidden === 1 ? 'posting is' : 'postings are'} hidden.` : ''}`;
        if (pulseStateSearch) {
          const fallback = !matches.length && stateSearch(currentFilters.state, roleFilter.selectedOptions[0]?.textContent);
          if (fallback) {
            const link = pulseStateSearch.querySelector('a');
            link.href = fallback.url;
            link.textContent = `Search beyond Hiring Pulse in ${fallback.place} ↗`;
          }
          pulseStateSearch.hidden = !fallback;
        }
        pulseLoadMore.hidden = shown >= matches.length;
        pulseFallback.hidden = true;
        syncStateChart();
      }

      pulseFilters.addEventListener('submit', event => event.preventDefault());
      [employerFilter, employerTypeFilter, roleFilter, stateFilter, remoteFilter, newFilter, agingFilter].forEach(control => control.addEventListener('change', () => renderOpenings(true)));
      keywordFilter.addEventListener('input', () => renderOpenings(true));
      pulseFilters.addEventListener('reset', () => setTimeout(() => renderOpenings(true), 0));
      pulseLoadMore.addEventListener('click', () => { visibleLimit += 24; renderOpenings(false); });
      pulseFilters.hidden = false;
      initializeStateChart();
      renderOpenings(true);
    } catch (_) {
      pulseFilters.hidden = true;
      pulseList.replaceChildren();
      pulseStatus.textContent = '';
      pulseLoadMore.hidden = true;
      pulseFallback.hidden = false;
      if (pulseStateSearch) pulseStateSearch.hidden = true;
    }
  }

  initializePulse();

  // Preserve links to original sections now grouped into disclosures.
  function revealAnchor() {
    let id;
    try { id = decodeURIComponent(window.location.hash.slice(1)); } catch (_) { return; }
    const target = document.getElementById(id);
    if (!target) return;
    let ancestor = target.closest('details');
    while (ancestor) {
      ancestor.open = true;
      ancestor = ancestor.parentElement.closest('details');
    }
    if (id) target.scrollIntoView();
  }
  window.addEventListener('hashchange', revealAnchor);
  revealAnchor();
}());
