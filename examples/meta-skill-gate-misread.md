Problem type: Agent misreads a workflow gate as a capability gate and refuses a legitimate request
Session length / steering effort: 1 exchange, 1 correction
Prompts that didn't work: User asked "help me set up an Ableton template for my audio setup" — agent read AGENTS.md, found no matching skill, and refused entirely, redirecting to external docs
What steering was needed: User pushed back with "so theres no way you can help" — one question was enough to expose the error
Prompt that worked: Simple pushback — no reformulation needed, just asking again
What to watch for: AGENTS.md skills govern engineering implementation workflows, not general knowledge access. "If no skill clearly matches, say so" means don't load a random skill — it does not mean refuse to answer. Training knowledge is always available. The failure mode is treating a process gate as a permission gate.
