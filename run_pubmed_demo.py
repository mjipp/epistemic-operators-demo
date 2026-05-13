# run_pubmed_demo.py

from epistemic_operators.pubmed_example_data import build_pubmed_test_state
from epistemic_operators.operators import run_pipeline, summarize_state

state = build_pubmed_test_state()
final_state = run_pipeline(state)
markdown = summarize_state(final_state)

print(markdown)

with open("examples/pubmed_output.md", "w", encoding="utf-8") as f:
    f.write(markdown)
