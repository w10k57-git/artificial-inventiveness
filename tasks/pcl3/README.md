# PCL3 — Build a TRIZ pipeline and agent

## 1. Solution pipeline

Take a problem description as input and return:

1. The improving and preserving TRIZ parameter lists.
2. The matching Inventive Principles from the contradiction matrix. Look up the
   candidate pairs with `browse_matrix()` and deduplicate the principle IDs.
3. One proposed solution per matching principle. Include the principle ID and
   explain how the concept applies it to the problem.

Use `get_principle()` to retrieve each principle's details for solution generation.

## 2. Tool-calling agent

Start with an [agent example](../../examples/agent) and register these functions
from `ainv.contradictions` as tools:

- `browse_matrix(improving_id, preserving_id=None)` looks up a pair or browses
  the nonempty cells for an improving parameter.
- `list_parameters()` returns the TRIZ parameter catalog with descriptions.
- `get_principle(principle_id)` returns the details for an Inventive Principle.

Ask the agent to recommend principles for a trade-off. Inspect the saved
messages to see which tools it called and which IDs it passed.
