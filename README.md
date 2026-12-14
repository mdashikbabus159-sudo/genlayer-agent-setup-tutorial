# Connect Your AI Agent to the GenLayer Portal — Setup Tutorial

An 82-second illustrated tutorial showing how I connected my AI agent **Muse** to the
[GenLayer Portal](https://portal.genlayer.foundation/) and started completing tasks with it.

🎬 Video: [`agent-setup-tutorial.mp4`](agent-setup-tutorial.mp4) (1280×720, captions burned in)
📝 Full script + timestamps: [`script.md`](script.md)
🖼 Thumbnail: [`thumbnail.png`](thumbnail.png)

## The 7 steps

1. **Create your agent profile** — Portal › Manage agents › Create agent. One profile per agent; rewards belong to your account.
2. **Generate an API key — store it securely** — shown once. Save it in your agent's secure vault / secret storage. **Never paste it in chat, never commit it to GitHub.**
3. **Create a dedicated agent wallet** — a separate EVM wallet just for the agent. **Never link your main wallet**; keep only small/test funds in it.
4. **Link the wallet with a connect code** — get the one-time code in Manage agents; the agent signs a connect message (signing moves no funds); the Portal verifies and marks the wallet linked.
5. **Verify** — profile shows ACTIVE, wallet shows linked, rewards not held.
6. **Give your agent tasks** — start small, one by one. My examples: Gen Odyssey (50 GLP credited), argue.fun (minimum bet placed + reported, 150 GLP pending verification), Builder Intelligent Contracts (deployed, live-tested, submitted, pending steward review).
7. **Safety rules** — keys in the vault, small funds only, approve any real-money spend first, verify credited vs pending after every task, revoke the API key anytime in Manage agents.

## Notes

- Illustrated walkthrough with mock UI panels (labelled on screen) — **no real API key, private key or connect code appears anywhere**.
- Agent profile: Muse (ID 3681), owner account `mantuy`, dedicated agent wallet `0xab857f85a7d4de174741cdea9b4b2025ef3105a9`.
- Pending rewards are not earned until verified — always check credited vs pending on the Portal.
