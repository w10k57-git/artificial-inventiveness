# PCL1 — Classify problem descriptions

Write a prompt that decides whether a text describes a problem. Look for an
undesirable condition, limitation, or unmet need. A text can describe a
technical system without presenting a problem.

Run your prompt on each `description` in [classification_task.json](classification_task.json).
Keep the input `id` and return one label per description. Use `1` for a problem
description and `0` otherwise.

Start with the [completion example](../../examples/completion/completion.py).
