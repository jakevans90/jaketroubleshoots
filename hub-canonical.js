/* Canonicals for the three query-driven equipment hubs. */
(function (root) {
  'use strict';

  const base = 'https://jaketroubleshoots.com';
  const types = new Set(['model', 'manufacturer', 'asset']);
  const slugPattern = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;

  function readSlug(search) {
    const params = new URLSearchParams(search);
    const slugs = params.getAll('slug');
    return slugs.length === 1 && slugPattern.test(slugs[0]) ? slugs[0] : null;
  }

  function canonicalFor(type, slug, inventory) {
    if (!types.has(type) || !slug || !slugPattern.test(slug) || !Array.isArray(inventory)) return null;
    const path = `hub-${type}.html?slug=${slug}`;
    const matches = inventory.filter(hub =>
      hub.slug === slug && hub.url === path && hub.flags && hub.flags.exists === true
    );
    return matches.length === 1 ? `${base}/${path}` : null;
  }

  function reject(doc) {
    if (!doc.querySelector('meta[name="robots"]')) {
      const robots = doc.createElement('meta');
      robots.name = 'robots';
      robots.content = 'noindex,follow';
      doc.head.appendChild(robots);
    }
  }

  function apply(doc, type, slug, inventory) {
    const url = canonicalFor(type, slug, inventory);
    if (!url) {
      reject(doc);
      return false;
    }
    doc.querySelectorAll('link[rel="canonical"]').forEach(link => link.remove());
    const link = doc.createElement('link');
    link.rel = 'canonical';
    link.href = url;
    doc.head.appendChild(link);
    return true;
  }

  root.HubCanonical = { readSlug, canonicalFor, reject, apply };
  if (typeof module !== 'undefined' && module.exports) module.exports = root.HubCanonical;
})(typeof window !== 'undefined' ? window : globalThis);
