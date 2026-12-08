"""Idea-generation pipeline: payer-first, gate-checked, MAP-Elites archive.

No LLM is bundled. The default `stub` backend generates candidates
combinatorially (mechanism x payer-decision x angle) so the pipeline runs
end-to-end offline; plug a real LLM in via backends (see generators.py).
No verification result is ever faked: verification hooks return 'not_run'.
"""
__version__ = "0.1.0"
