"""Citation coverage — floor metric on what fraction of report claims have a citation.

If the Investigator agent emits a finding without a citation tuple, the
pipeline drops it. This module computes the rate at which that happens
per case so the trend is observable across the test corpus.
"""

# TODO(phase-2): Citation-presence audit
# TODO(phase-2): Per-case coverage metric
