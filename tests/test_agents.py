"""Smoke tests — pass once the pipeline is wired up in Phase 1."""

import pytest


@pytest.mark.skip(reason="Phase 1 — pipeline not yet wired up")
def test_pipeline_runs_on_demo_case() -> None:
    """Pipeline executes end-to-end on the demo case without raising."""
    raise NotImplementedError


@pytest.mark.skip(reason="Phase 2 — Validator not yet wired up")
def test_validator_rejects_hallucinated_citation() -> None:
    """A finding with a hash-mismatched citation gets ``rejected``."""
    raise NotImplementedError


@pytest.mark.skip(reason="Phase 3 — Reporter not yet wired up")
def test_reporter_distinguishes_confirmed_from_inferred() -> None:
    """Confirmed findings render as direct statements; inferred get hedged."""
    raise NotImplementedError
