# Test scenarios

Each subdirectory under `scenarios/` is one test case — a packaged piece of evidence + a ground-truth manifest the eval harness compares the agent's output against.

Manifest format documented in `docs/evidence-dataset.md`.

## Planned cases

- `memory-shellcode-baseline/` — Volatility 3 memory capture with a known shellcode injection. Phase 1.
- `network-c2-beacon/` — pcap with a known C2 beacon pattern. Phase 2.
- `log-credential-stuffing/` — log file with a credential-stuffing attempt. Phase 2.
- `multi-evidence-apt/` — multi-evidence case requiring cross-artefact reasoning. Phase 3.
