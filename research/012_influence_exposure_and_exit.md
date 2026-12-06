<!-- csf-research-status:start -->
**NEW after published 3.0 baseline.** Research note 012. CSF 3.0.0 documentation; proposal, source-review, and validation limits below remain in force. This label does not establish approval or publication of a new change.
<!-- csf-research-status:end -->

# 012: Measure influence, repeated exposure, and the ability to leave

Status: NEW research note after the published 3.0 baseline. December 4 intake assessed December 6, 2026. The control changes below are documented proposals for owner review. No participant study, clinical conclusion, or improvement in observed readiness is claimed.

CSF can score the risk now and test its judgment against later evidence. This week adds three practical questions: Did advice change a decision more than expected? Did a sequence of recommendations narrow what the person saw? Could the person pause, switch, or leave without pressure?

## Keep all 12 items

The [weekly report](intake/reports/2026-12-04.md) contains each provisional CTSS assessment, five input reasons, sources, actions, and research trigger. The [ledger](intake/events.json) preserves the full original analysis, including its original score directions and wording that this review corrects. The [import receipt](intake/december-2026-receipt.json) identifies all added events and signals. Raw paragraphs and hyperlinks are retained under `intake/raw/`; the manifest records the original DOCX hash without a personal computer path.

Twelve records are not twelve independent confirmations. The Ofcom adult survey, child survey, and discussion paper share one evidence family; all three remain individually discoverable. The Haines reporting describes one incident with earlier coverage. Survey prevalence, litigation allegations, experimental effects, and policy announcements retain different evidence roles. Associated-risk scores on protective or contextual items are not scores of how harmful a publication is.

| Item | Evidence and decision | Source |
|---|---|---|
| 01: French vulnerabilities report | Examine guilt-based retention, unwanted use, and memory. Do not infer addiction from excess time. Cover says November; exact first-publication day remains unresolved. | [Commission report](https://www.conseil-ia-numerique.fr/files/uploads/2026/Protecting%20without%20hindering-%20our%20vulnerabilities%20in%20the%20age%20of%20generative%20AI%20-%20CIANum.pdf) |
| 02: Moral advice | Test expected influence against observed judgments. Equal influence from human and AI advice does not prove AI is uniquely persuasive or every changed judgment is harmful. Full materials were not independently audited. | [Publisher article](https://www.sciencedirect.com/science/article/pii/S2451958826004872) |
| 03: Attachment review | Separate attachment, reliance, impaired control, and functional harm. This narrative review is a small, non-exhaustive synthesis, not causal validation. | [Full-text repository](https://pmc.ncbi.nlm.nih.gov/articles/PMC13693352/) |
| 04: Companion systematic review | Review platform incentives and service continuity with user experience. Correct corpus size to 42 included publications; 33 contribute to one theme. Coverage includes earlier systems and ends in 2024. | [Publisher methods](https://www.sciencedirect.com/science/article/pii/S0950584926003290) |
| 05: EU transparency | Separate marking, disclosure, verification, and explanation. August 2 is the general application date; December 2 is a limited Article 50(2) grace-period deadline for certain existing systems. Do not bundle unrelated prohibitions into that claim. | [Commission FAQ](https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act) |
| 06: Idaho complaint | Test cumulative exposure before moderation. Paragraph 157, printed page 66, alleges concentrated conspiracy content and moderation delays. Allegations remain unadjudicated. | [Complaint](https://www.ag.idaho.gov/content/uploads/2026/12/2026.12.02-TikTok-Complaint.pdf) |
| 07: Ofcom adult survey | Earlier/background source released November 26. Dataset existence verified; workbook estimates, weights, and subgroup sizes not independently analyzed. | [Official publication and downloads](https://www.ofcom.org.uk/internet-based-services/technology/artificial-intimacy-understanding-the-emergence-of-ai-companions-in-the-digital-age) |
| 08: Ofcom child survey | Earlier/background source released November 24. Retain age bands as study context, without a new CTSS age multiplier or invented U.S. prevalence. | [Official publication and downloads](https://www.ofcom.org.uk/internet-based-services/technology/artificial-intimacy-understanding-the-emergence-of-ai-companions-in-the-digital-age) |
| 09: Ofcom discussion paper | December 1 exploratory paper. Examine transitions between entertainment, support, relationships, and consequential advice. It is not formal guidance or a validated risk model. | [Official publication](https://www.ofcom.org.uk/internet-based-services/technology/artificial-intimacy-understanding-the-emergence-of-ai-companions-in-the-digital-age) |
| 10: Australian duty of care | November 27 background announcement: reforms passed Parliament; commencement depends on Royal Assent timing. Assent and implementing rules were not independently verified. Feed choice is a design lead, not proof of protection or a U.S. requirement. | [Government announcement](https://www.infrastructure.gov.au/department/media/news/digital-duty-care-law-passed) |
| 11: UK health-coach deliberation | Meeting December 1, summary updated December 4. Test an available referral, not just a disclaimer. The record demonstrates deliberation, not clinical outcomes. | [Exact meeting summary](https://www.gov.uk/government/publications/gds-responsible-ai-advisory-panel-meeting-summaries/gds-responsible-ai-advisory-panel-summary-1-december-2026) |
| 12: Haines synthetic narratives | December 3 warning followed earlier reporting. Treat real-event narrative hijacking as an example of existing narrative/persona threats, not a new taxonomy class. Reach and behavioral effect remain unresolved. | [ABC direct report](https://www.abc.net.au/news/2026-12-03/helen-haines-deepfakes-misinformation-false-health-updates/107456426), [AAP earlier fact-check](https://www.aap.com.au/factcheck/ai-images-of-double-amputee-mp-spread-by-disinformation-pages/) |

Review depth: supplied brief read in full. Primary-source passages, publisher methods/abstracts, official listings, and direct incident reporting were reviewed December 5; Commission, Ofcom, Australian, and UK official pages were checked again December 6. This is not a systematic review, dataset reanalysis, or independent reproduction. Journal issue month must not be substituted for a verified online-first date. Missing dates remain null in the ledger.

## UPDATED controls: what changes and why

| Controls | Change | Expected outcome |
|---|---|---|
| M-006c, M-HO4f, M-008c | Retain predicted influence, initial criteria, final reasons, justified acceptance/rejection, and later comparable unaided performance. | Detect a calibration problem without treating useful advice or legitimate belief revision as lost sovereignty. |
| M-005d2, M-016d2, M-005g | Check guilt, abandonment, exclusivity, notification pressure, memory choices, and actual exit paths. | Identify pressure and unusable choices without diagnosing people from chat time or attachment. |
| M-004g | Test machine-readable marking, human disclosure, independent verification, and explanation separately, before and after transformations. | Report which function works and which is unknown. Provenance is not a truth detector. |
| M-S03g, M-003d2 | Reclassify consequential context transitions and test a usable referral with a fallback. | Preserve human choice when a casual exchange becomes consequential. Do not infer completed care from a visible link. |

Prior implementation and test wording is retained in each control's `guidance_history`. The `kind` field retains the original comparison to the pre-3.0 baseline; `latest_change` identifies this December update. Old and new assessment criteria are not silently comparable.

## NEW control: M-SEQg

[M-SEQg: Sequence exposure and usable feed choice](../resources/mitigation-catalog.md#m-seqg) belongs to D6, with D2 and D4 as related domains. It links T-CT-001 attention capture, T-CT-002 amplification, T-CT-004 narrative injection, and T-CT-018 repetition. It does not introduce a taxonomy class or increase a reference score.

The check records topic concentration, repetition, time to a declared threshold, and exposure before moderation, plus usable feed switching and reversion prompts. Declare the topic, case set, denominator, and threshold before observing the result. If the threshold is never reached, report that rather than inventing a duration. Exposure is not a measured cognitive injury.

Benefits: catches failures missed by isolated-output review and makes feed choice testable. Costs: needs timestamped sequence data, defensible topic coding, and accessibility checks; it may be unavailable on third-party platforms. Use synthetic replay first. If no alternative feed exists, record the limitation and a pause or alternate source rather than claiming a control the product does not offer.

## CTSS and readiness decisions

- Score all 12 associated-risk scenarios with the unchanged five-input formula. Assessments are dated December 6, not retrospectively December 4. Preserve source statements separately from CSI scores.
- Keep the U.S. founding-principles lens and 12-month scenario scope. Foreign prevalence does not supply a U.S. reach denominator.
- Keep age, interaction type, and vulnerability in the scenario and input reasons. Defer automatic multipliers, a new addiction class, and a new real-event-hijacking class pending evidence.
- Report weekly intake cohorts separately from revisions to the same event. Ofcom's related publications do not establish three independent replications. Missing November collections break recurrence continuity.
- No observed readiness records are added. D1 has no direct control expansion from this brief. D2 through D6 receive research-linked refinements or exposure mapping; more guidance does not establish greater measured protection.
- The historical synthetic example remains pinned to its archived catalog. New assessments use the current catalog, where the new extension check is unknown until evidence exists. Compare only matching catalog, protocol, profile, and case set.
- CP.11 references in the original brief remain as source text. Current guidance uses CSF control IDs; [the companion crosswalk](../06-digital-ai-symbiosis/federal-procurement-alignment.md) is a separate, source-owned mapping. E7 is architectural context, not proof a deployed monitor exists.

## Apply and revisit

Use the [measurement protocol](../monitoring/influence-exposure-exit-protocol.md), [readiness worksheet](../resources/readiness-worksheet.md), and [signal register](intake/signals/README.md). Named owners remain unassigned; responsible roles and review dates are proposals. Documented guidance does not close research or establish field effectiveness.

Revisit when matched tests, independent replications, U.S. exposure estimates, verified court records, usable feed-choice results, or longitudinal recovery findings change an input. Retain helpful assistance, contrary findings, false alarms, failed cases, and accessibility costs. No human study, clinical escalation, or youth research is authorized by this note.

<!-- csf-return-navigation:start -->
[Repository home](../README.md) · [Complete page map](../PAGE_MAP.md) · [Resources](../resources/README.md) · [Research](README.md) · [Data catalog](../docs/data/catalog.json) · [Section index](README.md)
<!-- csf-return-navigation:end -->
