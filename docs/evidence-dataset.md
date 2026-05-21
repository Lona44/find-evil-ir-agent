# Evidence Dataset

> **Status:** Template. To be populated as evidence sources are selected.

Per the FIND EVIL! submission rules, this document records what data the agent was tested against, where the data came from, and what findings the agent produced.

## Sources under consideration

- **Memory captures:** Volatility Foundation reference samples; the SANS DFIR public memory-capture set.
- **Disk images:** Digital Corpora's NPS / Lone Wolf Scenario disk images.
- **Network captures:** Malware-Traffic-Analysis.net daily exercises.
- **Log files:** SOF-ELK sample dataset; AWS CloudTrail demo logs.

All sources are public and licensed for research / educational use. Specific case URLs and license terms will be enumerated here before submission.

## Per-case manifest format

Each test case will have a manifest at `evals/scenarios/<case-id>/manifest.json` recording:

```json
{
  "case_id": "memory-shellcode-2026-05",
  "evidence_types": ["memory-capture"],
  "source_url": "...",
  "source_license": "...",
  "ground_truth_findings": [
    {
      "claim": "...",
      "expected_citation": { "artefact": "...", "offset": "...", "hash": "..." }
    }
  ],
  "negative_controls": [
    "claims the agent should NOT produce — used to detect hallucination"
  ]
}
```

## Findings produced

To be populated as cases are run. For each case the agent processes, this section will record:

- Findings the agent produced
- Confirmed / inferred / rejected labels assigned by the Validator
- Citation accuracy on re-read
- Comparison against ground truth (where available)
