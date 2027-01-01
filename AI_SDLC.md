AI-Native SDLC Playbook (Claude Code Community)
How Claude Code fits into all six stages of the software development life cycle. The six stages form a loop: Plan, Design, Build, Test, Deploy, Maintain, and then back to Plan.
Source: Louis Claxton, Anthropic.

What slows delivery? Faster code. Faster release?
Claude can shorten the build. A week spent waiting for a reviewer still takes a week. An illustrative comparison of time spent at each stage shows that with AI in the build, only the Build stage gets shorter; Plan, Design, Test, Deploy and Maintain take as long as before.

Measure the wait between stages
Pick a recent change. Compare time spent coding with time waiting for a clear spec, a first review or release approval. Start with the longest delay.

Stage 01 Plan (from idea to approved spec)
Output: intent.md
Describe who has the problem, what limits the solution and how you'll measure success. Ask Claude to flag open questions. The product owner decides whether to proceed.
What to track in Plan: time to capture intent.

Stage 02 Design (from idea to approved spec)
Output: spec.md
Draft requirements and design together. Apply security, UX and brand skills. The product owner resolves conflicts with policy owners and approves the spec.
What to track in Design: spec changes after coding starts.

Stage 03 Build (from plan to tested code)
Output: plan.md + code
Approve the plan before edits. Put repo rules in CLAUDE.md. Use skills for guidance, hooks to block unsafe actions and separate worktrees for independent tasks.
What to track in Build: rework per change.

Stage 04 Test (from plan to tested code)
Output: tests + results
Protect the failing test while Claude fixes the bug. Have a verifier subagent check the fix. Replay 20–50 real tasks in CI when agent settings change.
What to track in Test: first-pass CI success rate.

Stage 05 Deploy (from release to feedback)
Output: reviewed pull request
Check logic, security and scope against REVIEW.md. Run CI in a sandbox. Rehearse rollback in staging. Require a release manager's approval for production.
What to track in Deploy: time to first review.

Stage 06 Maintain (from release to feedback)
Output: incident → intent.md
Monitor errors and schedule code scans. Claude investigates alerts. Send small fixes for review and larger ones back to planning. Turn incidents into evaluation cases.
What to track in Maintain: repeat incidents.

Incident walkthrough: checkout errors spike
An example from Anthropic's playbook shows how a team uses Claude Tag during an incident.
22:04 The engineer raises the alert. Checkout errors have risen since the 21:40 release. An engineer tags Claude to investigate.
22:07 Claude finds a likely cause. A new cache key appears to omit the tenant ID. Claude proposes a rollback tested in staging.

Incident walkthrough, continued: checkout errors spike
22:08 The engineer approves. The engineer authorizes the rollback in the same channel, preserving the decision.
22:12 Claude verifies recovery. Claude rolls back, checks that errors are back within range and records the cause.
Next step: turn the incident into a regression test.

Where should you start?
Choose any of the five starting points, then see which practices you can add next: Capture intent, CLAUDE.md, Test loop, Hooks, Plan mode.

Prerequisites for each practice
Skills need CLAUDE.md. Subagents need CLAUDE.md (a test loop is helpful). Evals need CLAUDE.md and a test loop. Requirements + design need captured intent and skills. PR review needs evals (skills are helpful). CI/CD needs PR review and hooks. Production feedback needs CI/CD and captured intent. Plan mode stands alone.

Try this on your next change
Write intent.md, agree on a success criterion and give Claude one command to test it.
