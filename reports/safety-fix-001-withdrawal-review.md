# SAFETY-FIX-001 — Temporary guide withdrawal record

Withdrawal date: 2026-12-17. Status: **withdrawn; qualified technical review pending**. No technical approval is implied. The original HTML and full catalog records are preserved in Git history at commit `126cd985` (before this withdrawal). These records are not republished at alternate URLs.

| Original URL | Reason and affected claims | Manufacturer evidence | Required correction before restoration |
| --- | --- | --- | --- |
| `https://jaketroubleshoots.com/guides/physio-control-lifepak-15-touchscreen.html` | The article assumes LIFEPAK 15 touchscreen input throughout its symptom, cleaning, response-testing, fault, and CCR instructions. | Physio-Control, *LIFEPAK 15 Monitor/Defibrillator Operating Instructions* (©2019), pp. 27 and 39, identifies physical buttons and the Speed Dial for screen/menu navigation. https://www.stryker.com/content/dam/stryker/ems/resources/operating-instructions/lifepak_15_operating_instructions_en.pdf | Qualified reviewer must establish the actual complaint and applicable hardware/software revision, author and verify model-supported instructions, and approve the final page and catalog metadata. A LIFEPAK 35 touchscreen procedure must not be transferred to LIFEPAK 15. |
| `https://jaketroubleshoots.com/guides/drager-perseus-bellows-not-cycling.html` | The article assumes a cycling bellows assembly and gas-driven ventilation; its bellows inspection, gas-supply explanation, alarm examples, and CCR text inherit this premise. | Dräger, *Perseus A500 Technical Data*, p. 2, identifies the electrically driven TurboVent2 blower: https://www.draeger.com/Content/Documents/Products/perseus-a500-electronical-pi-9069003-en-us.pdf . Dräger, *Instructions for use Perseus A500 SW 2.0n*, p. 184, states the ventilator does not require drive gas: https://www.draeger.com/Content/Documents/Products/perseus-a500-sw-203-ifu-9510595-en.pdf | Qualified reviewer must confirm the exact installed model/version, verify the reported failure and alarm wording, and author and approve an applicable procedure. Do not adapt conventional bellows guidance. |

## Restoration gate

1. Obtain qualified technical review against manufacturer documentation for the exact model and applicable version. Record reviewer, date, source revisions/pages, and approval in this review record.
2. Replace each notice only with an approved, model-accurate article. Review all visible instructions and the catalog metadata together; preserve the existing URL unless a separately reviewed URL decision is made.
3. Remove only the approved URL from `data/withdrawn-guides.json`, restore its reviewed record to the appropriate active manufacturer shard, and regenerate guide discovery, content directory, and sitemap using the repository's publishing workflow.
4. Verify that the approved guide appears once in active listings and sitemap, its `noindex,follow` directive is removed, and the full Python/JavaScript/validator/audit/crawl/browser checks pass before any deployment.

Until all four conditions are met, leave the notice and withdrawal register in place. Do not infer approval from an SEO or formatting review.
