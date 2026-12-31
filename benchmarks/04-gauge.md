# 04 — Native bounded meter (not run)

Use a minimal parent and a controllable demo. Record each ID as pass, fail, blocked or not run in templates/verification-report.md under benchmarks/results with revision, date, environment, expected vs observed and evidence. Resting screenshots cannot prove motion.

- G1: Supply only label and 72. Expect 72%, bounds 0–100. Set 15/20: expect 75%, accessible current value 15 and maximum 20.
- G2: Test -1, 0, 100 and 101 against 0–100. Expect clamped readings, no foreground dot at zero and a complete 270° sweep at 100.
- G3: Supply unsorted bands Critical 90, Healthy 0, Filling up 70. Move 69 → 70 → 90 → 89 → 69. Expect inclusive labels in both directions. Rename a reached band without changing the value; accessible and settled visible text must agree.
- G4: Scroll through half visibility twice. Record one entrance. Interrupt an update with 95 → 12 → 81; expect 81 settled, no overshoot or ongoing animation. Inspect meter semantics during animation: target, not frame announcements.
- G5: Enable reduced motion before mounting and during an update. Expect immediate target. Unmount mid-animation and check for lingering observers or callbacks.
- G6: Capture narrow and wide parents in every theme, including long labels and 9 → 10 → 100. Check overlap and measure contrast.

Fail on incorrect units, stale state or duplicate announcements. Missing interaction evidence leaves runtime open.
