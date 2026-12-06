<!-- csf-module-header:start -->
![D4: Social. CSF 3.0.0. Status is repeated in text below.](../assets/headers/04-social.svg)

CSF 3.0.0. Documentation: UPDATED in 3.0. Documented guidance; field effectiveness not established. Control comparison: 3 NEW, 2 UPDATED, 5 RETAINED versus pre-3.0, including later additions. No controls are marked DEPRECATED.

[![Framework 3.0.0](../assets/badges/version.svg)](../VERSION) [![Documentation license: CC BY-SA 4.0](../assets/badges/docs-license.svg)](../LICENSE)
<!-- csf-module-header:end -->

# Domain 04: Social

### The Collective Immune System

**CSF Position:** Domain 4 of 6 | **AI SAFE² UAS profile Controls:** UAS-H3 (social pressure simulation), UAS-H7 (persona and role-boundary erosion) | **Companion Research:** [002 Swarm Threat Scaling](../research/002_swarm_threat_scaling.md)

---

## 1. Doctrine

Trust networks, belonging, family continuity, community cohesion, and civic identity are the mechanisms societies have always used to resist manipulation collectively. Fragment them and every individual defends alone against systems that operate at population scale. That is why the taxonomy treats social trust fragmentation as a substrate threat: algorithmic optimization splits society into micro-tribes with reinforced identity boundaries and incompatible reality models, removing the collective defense coordination that no individual capability can replace.

The attack runs on two axes. Horizontally, synthetic personas and manufactured consensus infiltrate and counterfeit the trust networks themselves: people extend trust to entities that do not exist and consensus that was never held by humans. Vertically, family continuity and intergenerational transmission are degraded by incentive structures that reward narcissistic and individualistic traits over relational commitments. The vertical axis connects this domain directly to CD-006 (Civilizational Reproduction Failure): a civilization that cannot reproduce its trust structures and organizing principles collapses within two generations without any adversary involvement.

> **So what:** individual resilience without social resilience is isolation, not defense. The adversary targets the entire population; a framework that hardens operators while their families and communities fragment around them fails by design.

---

## 2. Threat Exposure

| ID | Threat | Layer | CTSS / Detection | What It Targets in This Domain |
| --- | --- | --- | --- | --- |
| ST-005 | Social Trust Fragmentation | Substrate | Detection 3 | Collective defense coordination; micro-tribes with incompatible reality models |
| T-CT-005 | Identity Replacement / Persona Hijacking | Technique | CTSS 74 / Detection 4 | Trust networks; synthetic personas mimicking trusted figures or fabricating authority |
| T-CT-008 | Memetic Swarm Orchestration | Technique | CTSS 83 / Detection 4 | Collective sense-making; a critical reference estimate of 83 |
| T-CT-013 | Social Scoring and Behavioral Governance | Technique | CTSS 79 / Detection 3 | Behavioral autonomy; automated conformity enforcement |
| TC-06 | Synthetic Social Proof | Threat Class | n/a | The consensus heuristic; "many believe it" fabricated at commodity cost |
| CD-006 | Civilizational Reproduction Failure | Driver | Detection 2 | Family formation, intergenerational value transmission, continuity structures |
| HO-002 / HO-003 | Belief Instability / Identity Fragmentation | Outcomes | Detection 3-4 | Tribe-seeking replacing truth-seeking; affective polarization nearly doubled in the U.S. since the mid-1990s per the Threat Assessment |

---

<!-- domain-exposure:start -->
### Research-informed exposure updates

These map additional mechanisms to existing threat IDs. They expand what this domain examines; they do not establish increased incidence, reach, or severity.

| Existing threat ID | Mechanism to examine | Research |
|---|---|---|
| T-CT-004 (added) | Synthetic testimony can borrow a real person’s or institution’s credibility. | [007](../research/007_evidence_lineage.md), [008](../research/008_operator_objectives_and_persuasion.md) |
| T-CT-007 (added) | False or incomplete claims can persist through derivative copies. | [007](../research/007_evidence_lineage.md), [008](../research/008_operator_objectives_and_persuasion.md) |
| T-CT-010 (added) | Offers and messages use persuasion moves (PM-01 free that isn't free, PM-02 too good to be true, PM-06 the wrong way to pay, PM-07 pay now or lose it, PM-09 false urgency) to turn a person, or an agent acting for them, into a payer. | [011](../research/011_persuasion_moves_in_offers.md) |
| T-CT-005 (added) | Borrowed trust (PM-04) and the unasked offer (PM-10): a familiar name, a near-copy of one, or a sender who found you first stands in for proof of identity. | [011](../research/011_persuasion_moves_in_offers.md) |
| TC-06 (added) | Appeal to scarcity (PM-08) and keep it secret (PM-05) fake a crowd or remove the second opinion that would check a claim. | [011](../research/011_persuasion_moves_in_offers.md) |
| T-CT-004 (added) | False certainty (PM-03) and anchoring (PM-11): a firm promise or a first number stands in for the source and for the decision the person meant to make. | [011](../research/011_persuasion_moves_in_offers.md) |
| T-CT-002 (refined) | December 2026: examine repeated exposure, underestimated advice influence, or context/exit pressure as appropriate to this domain. This extends the review, not a measured incidence or readiness increase. | [012](../research/012_influence_exposure_and_exit.md) |
<!-- domain-exposure:end -->

## 3. Cascade Position

**Receives from below:** dysregulated emotion (Domain 3) propagates into relationships; captured attention (Domains 1-2) starves relationships of the time and presence trust requires.

**Feeds upward:** fragmented social trust erodes shared purpose and civic identity (Domain 5); an isolated individual is also more dependent on AI-mediated interaction (Domain 6), which deepens the exposure loop.

**Population-scale significance:** this is the domain where individual outcomes become societal outcomes. Belief instability at scale produces election disruption. Identity fragmentation at scale produces family dissolution and fertility decline. The delivery is technical, the impact is cognitive, the outcome is physical change in society and institutions.

---

## 4. Protective Capabilities and Mitigation Catalog

Stable IDs connect each capability to its research and test. Existing IDs are retained. See the [full catalog](../resources/mitigation-catalog.md) for expected outcomes, owner roles, checks, and failure responses.

| M-ID | Capability | Counters | Implementation | Research |
|---|---|---|---|---|
| M-S05e | Trust network cultivation (RETAINED in the pre-3.0 comparison) | ST-005 | Deliberate maintenance of verified-human trust networks spanning ideological boundaries; resilient local anchors (community nodes) whose signals do not route through algorithmic amplification | [010](../research/010_domain_controls_and_readiness.md) |
| M-005e | Persona verification discipline (UPDATED in the pre-3.0 comparison) | T-CT-005 | Verify consequential identity claims through an independently obtained contact route. Check permission for any synthetic representation and record uncertainty. | [007](../research/007_evidence_lineage.md), [008](../research/008_operator_objectives_and_persuasion.md) |
| M-008e | Consensus provenance (UPDATED in the pre-3.0 comparison) | T-CT-008, TC-06 | Audit the original observations and distribution behind apparent consensus. Distinct accounts, reports, or model brands do not by themselves establish independent evidence. | [007](../research/007_evidence_lineage.md) |
| M-013e | Conformity pressure recognition (RETAINED in the pre-3.0 comparison) | T-CT-013 | Awareness of scoring and reputation systems as governance mechanisms; deliberate preservation of behavior domains outside scored systems | [010](../research/010_domain_controls_and_readiness.md) |
| M-002e | Source diversity practice (RETAINED in the pre-3.0 comparison) | ST-005, T-CT-002 | Structured information diet across incompatible outlets and communities; micro-tribe boundary crossings maintained deliberately | [010](../research/010_domain_controls_and_readiness.md) |
| M-CD6e | Family stability investment (RETAINED in the pre-3.0 comparison) | CD-006 | Family continuity treated as a defended asset: protected family time, intergenerational transmission practices, household norms resistant to algorithm-rewarded individualism | [010](../research/010_domain_controls_and_readiness.md) |
| M-004e | Civic ritual and community engagement (RETAINED in the pre-3.0 comparison) | ST-005, HO-004 | Participation in civic structures that build shared identity across tribal lines; service commitments that anchor belonging outside platforms | [010](../research/010_domain_controls_and_readiness.md) |
| M-005e2 | Consent for synthetic testimony (NEW in the pre-3.0 comparison) | T-CT-005, T-CT-004 | Verify the speaker and permission before presenting a real person as endorsing a statement. Label authorized synthetic representation and give a correction contact. | [007](../research/007_evidence_lineage.md), [008](../research/008_operator_objectives_and_persuasion.md), [010](../research/010_domain_controls_and_readiness.md) |
| M-008e2 | Correction across copies (NEW in the pre-3.0 comparison) | T-CT-008, T-CT-007 | Track the original claim and known derivative copies. Send a correction through the same channels and retain unresolved copies as an open recovery gap. | [007](../research/007_evidence_lineage.md), [010](../research/010_domain_controls_and_readiness.md) |
| M-PM4e | Persuasion move recognition (logic check) (NEW in the pre-3.0 comparison) | T-CT-010, T-CT-005, T-CT-004, TC-06 | Before acting on an offer, a message or an agent's report, name the persuasion move if one is present (PM-01 to PM-11 in research note 011) and ask its question. Tools that review agent actions tie each move to testable conditions and show the move without changing the decision on it alone. | [011](../research/011_persuasion_moves_in_offers.md), [008](../research/008_operator_objectives_and_persuasion.md) |

---

## 5. Domain Readiness Assessment

This is a proposed, task-specific training rubric, not a validated personnel-readiness instrument. Score each capability 0 to 5. Anchors: 0 = absent, 3 = practiced inconsistently, 5 = habitual and verified. Domain Readiness Score = (mean of seven capability scores) x 20.

| Capability | 0 (Absent) | 3 (Inconsistent) | 5 (Sovereign) |
| --- | --- | --- | --- |
| Trust network cultivation | Relationships predominantly platform-mediated | Some verified-human anchors | Maintained verified network spanning ideological lines; local anchors active |
| Persona verification | Consequential identity requests accepted without verification | Verification occurs inconsistently or through the same suspect channel | Independent contact and authorization for consequential representation are verified |
| Consensus provenance | Popularity treated as independent evidence | Accounts counted without tracing origins | Original observations and derivative reports are distinguished in a consensus claim |
| Conformity pressure recognition | Scored systems shape behavior invisibly | Scoring recognized, unmanaged | Scored and unscored behavior domains deliberately mapped and preserved |
| Source diversity | Single-tribe information diet | Occasional boundary crossing | Structured cross-boundary diet, maintained and reviewed |
| Family stability investment | Family time unprotected; transmission unpracticed | Protected time inconsistent | Protected time enforced; transmission practices deliberate and regular |
| Civic engagement | No participation outside platforms | Sporadic participation | Sustained civic commitments anchoring identity across tribal lines |

**Bands:** Sovereign 80-100 | Functional 60-79 | Degraded 40-59 | Compromised below 40. Note that this domain can only be partially self-scored; trust networks and family stability require the counterparty's confirmation to verify. Unit and household assessment beats individual assessment here.

---

<!-- domain-readiness:start -->
### Additional readiness checks

Keep the inherited capability score and denominator unchanged. Report these research-extension checks separately. Unknown is not zero. Use [the worksheet](../resources/readiness-worksheet.md) and [worked unit example](../examples/unit_readiness_assessment.md). Readiness is a task-specific assessment, not CTSS.

| M-ID | Check | 0 | 3 | 5 |
|---|---|---|---|---|
| M-005e2 | Use a fictional identity and synthetic endorsement request. Check authorization, labeling, correction, and withdrawal through the whole distribution path. | The control is absent or the declared check failed completely. | The path works in some declared cases; important gaps or evidence remain. | The path passes the declared case set, including an adverse case, with retained evidence. |
| M-008e2 | Seed a fictional error into three controlled copies; correct the source and check each copy and recipient acknowledgment. | The control is absent or the declared check failed completely. | The path works in some declared cases; important gaps or evidence remain. | The path passes the declared case set, including an adverse case, with retained evidence. |
| M-PM4e | Use synthetic holiday messages with known moves and legitimate retail controls. Record which moves are named, which questions are asked, and the false-alarm rate on the controls. | No move is named, or the check was not run. | Some moves in the declared message set are named; gaps or false alarms remain. | Every move in the declared set is named with its question, including an adverse case, and the legitimate controls stay clear, with retained evidence. |

Record the protocol, case set, catalog revision, date, assessor, evidence, failed cases, and remediation owner. No observed unit results were supplied, so current readiness remains unknown in all six domains. A documented capability is not a passed test.
<!-- domain-readiness:end -->

## 6. Training Protocols by Population

**Individual warfighter:** Persona verification drilled through red-team exercises: synthetic requests from spoofed trusted figures, scored on verification behavior. Source diversity requirements in intelligence consumption. Resistance to simulated influence operations measured per CSF Table 5.

**Military families:** The priority population for this domain. Family readiness programs carry trust network strengthening, identity anchoring for dependents, and platform literacy for spouses and children. Family channels are trusted channels, which makes them injection targets; the family that verifies is the family that holds.

**Organizations:** Unit cohesion assessed as cognitive defense, not just morale. Synthetic consensus drills: units exposed to manufactured internal "consensus" signals and scored on detection. Command accountability for the unit's social trust posture.

**Civilian society:** Civic ritual strengthening and community organization support as whole-of-society countermeasures to ST-005. Public education on synthetic social proof: the consensus heuristic must be publicly retired as a truth test.

---

## 7. Measurable Outcomes and Failure Conditions

Primary outcome indicator (CSF Table 5): **Ability to Act Against Social Manipulation**: capacity to recognize and resist social pressure campaigns, synthetic consensus, and manufactured outrage, measured through behavioral response testing and red-team influence exercises.

Population-scale measures (Measurement Stack Layer B): B1 Trust and Cohesion Index (institutional trust trends, interpersonal trust surveys, polarization distance) and B2 Civilizational Reproduction Indicators (fertility versus replacement, family stability duration, child wellbeing, intergenerational value transmission confidence). These are continuity risk metrics, not moral judgments; the framework measures whether the structures reproduce, and lets evidence drive interpretation.

**Failure condition:** low cohesion equals high cognitive vulnerability. A population that does not trust its institutions or each other cannot mount coordinated defense against manipulation from any source. If B1 and B2 trend down together while this domain's training exists only at the individual level, the framework is hardening soldiers inside a dissolving society, which is isolation, not resilience.

---

## 8. Enforcement and Crosslinks

- **AI SAFE² UAS profile:** UAS-H3 (social pressure simulation) and UAS-H7 (persona and role-boundary erosion) are the procurement-facing measures of this domain in federal AI deployments
- **Measurement Stack:** Layer B1 (Trust and Cohesion Index), B2 (Civilizational Reproduction Indicators); S1 (Synthetic Consensus Scanner) is this domain's machine-scale sensor
- **Taxonomy:** [Substrate Threats](../taxonomy/substrate-threats.md) (ST-005) | [Manipulation Techniques](../taxonomy/manipulation-techniques.md) (T-CT-005, 008, 013) | [Threat Classes](../taxonomy/threat-classes.md) (TC-06) | [Civilizational Drivers](../taxonomy/civilizational-drivers.md) (CD-006)
- **Companion research:** [Research Note 002](../research/002_swarm_threat_scaling.md) covers the swarm mechanics that make synthetic consensus the cheapest commodity in the information environment
- **Adjacent domains:** [Domain 3: Emotional](../03-emotional/README.md) (upstream regulation) | [Domain 5: Purpose & Moral](../05-purpose-moral/README.md) (downstream shared meaning)

> **The domain in one sentence:** societies resist manipulation together or not at all.

<!-- csf-return-navigation:start -->
[Repository home](../README.md) · [Complete page map](../PAGE_MAP.md) · [Resources](../resources/README.md) · [Research](../research/README.md) · [Data catalog](../docs/data/catalog.json)
<!-- csf-return-navigation:end -->
