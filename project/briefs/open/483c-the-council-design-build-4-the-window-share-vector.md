# 483c: The council design, Build 4: the assessment-window mix as a full share vector

- **Status:** ready; agent 6 (author, 2026-12-21); Manual mode
- **Agent:** 6
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-21
- **Depends on:** 479c (retired: the design); 442c (run 11: the model and the cells it reproduces)
- **Read:** `results/479c-council-design/{wiring,gaps,design}.md`; `project/decisions.md` (2026-12-21); `project/agents/agent-code.md`

## What
B6 of design.md section 6.1 (gap G9); the author chose the full vector over six named points.

## The work
`assessment_window` takes named mixes only (`core/window.py:12,18-32`). Make it take a share vector over the window types of run 11 (and the annual lines as the remainder), so the sweep axes are the mean length, the synchronised share and the staggered share, and the six named points W0 to W5 of design.md section 3.1 are special cases. Run the council with it (run 11 ran windows on the plain A0 base, not on arm C). State the limit: windows settle cash only, the wealth path does not feel the deferral (G10, L, a stated limit).

## Rules
Each new lever is **off by default**, with a neutrality test (the run 11 base and arm C cells reproduce to the digit with it off) and a smoke file. Model code only; no study run except the smoke. Do not import from `results/run10/` or `results/442c-run11/` (451c, held, may rename them): put what a driver needs in the model as a lever. Mode: Manual.

## Concurrent builds
480c, 481c, 482c and 483c can run at the same time: they edit different modules. `levers.json` and the lever register table must stay sorted by lever name; the guru resolves mechanical conflicts there. Each stops with a green PR; the pilot (484c) needs all four.

## Done when
A vector equal to a named mix reproduces that named mix to the digit; W0 equals annual. Every claim about code cites a file and line; `check_agent_docs.py` and `build_lane_plan.py --check` pass; the full suites pass on Actions.

## Out of scope
Any change to the default model; the papers; behavioural responses (475c); a forecast in the council (the council sees only the past).
