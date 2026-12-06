# Output Template — Event & Community Opportunity Finder

**Run ID:** {{run_id}}  
**Collected:** {{collected_at}}  
**Actor:** {{actor_id}}  
**Scope:** {{scope}}  
**Status:** {{baseline_current_partial_empty_failed}}

## Reconciliation

- Requested: {{requested}}; returned: {{returned}}; normalized: {{normalized}}; duplicates: {{duplicates}}; excluded: {{excluded}}; unknowns: {{unknowns}}; errors: {{errors}}

## Executive summary

{{two_to_five_evidence_bound_bullets}}

## Findings / results

{{repeat result sections with facts, derived values, interpretation, classification/score, confidence and evidence IDs}}

## Evidence index

| Evidence ID | Record ID | Field path | Source URL or ID | Collected |
|---|---|---|---|---|
| {{evidence_id}} | {{record_id}} | {{field_path}} | {{safe_source}} | {{collected_at}} |

## Unknowns, exclusions and errors

{{explicit_unknowns_and_failures}}

## Methodology and limitations

{{query_or_target_scope}}, {{caps}}, {{rubric_version}}, {{raw_before_analysis_proof}}, and limitations. Missing evidence is not a negative finding.
