# Maintain model-to-code correspondence

Compare the actual diff with model states, transitions, properties and their implementation mapping. Apply the [model evidence reuse criteria](../../../standard/3-workflow/3.2-requirements-and-design.md#when-to-reuse-model-evidence) to cite the original result or rerun the affected checks. Retain original failures, successful results and the inputs compared.

Repair implementation that violates a valid property and replay critical counterexamples at the candidate's actual entry. Review changed specifications or critical assumptions before updating the model and checks. Record failures or gaps and hold dependent actions.

Source: adapted from pinned pstack maintain-formal-verification-skill under standard sections 3.2.1 and 3.7.
