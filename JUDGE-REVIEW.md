# JUDGE-REVIEW — u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142

Entry: exact shortest-path solver (`main.py`, Python 3.13, stdlib only).
Reviewed 2026-12-09 against the ranked criteria in `competition.yaml`
(resolution.criteria) and the rules in `competition.yaml` / `RULES.txt`.
All numbers below were measured on this machine (2026-12-09) against the
kit's public examples and hidden-test-shaped batches; nothing is asserted
from memory. First-run bounty: no previous winner exists, so the bar is
the kit baseline + the 5-second test (Win gate, zero-out guard).

## Verdict

**Prize line: qualified, contender-plausible.** The entry passes every
public example byte-identically and every hidden-test-shaped batch
against an independent reference, with large margins under every time
cap. Whether it takes a paid place depends on the timing heat: only the
10 fastest passing entries run it, and the prize is $2 total, so the
upside is tiny either way — but the entry is as fast as pure Python
allows for this task (see Speed). Nothing in the review below blocks
submission.

## 1. Template (house template code-tests) — PASS

- Single file `main.py`, Python 3.13, standard library only (`os`). No
  network, no installed packages, no compiled/binary files, no
  WebAssembly or native modules. Repository is 9,281 bytes, far under
  the 1 MiB cap.
- Reads `/input/<id>.in` (the single file in `/input`) and writes
  `/output/<id>.out`; standard input is never read and standard output
  is never used for answers. Verified end to end by mounting the
  example inputs at `/input` and diffing `/output` against the
  reference outputs.
- Deterministic: two runs on the same batch write byte-identical
  output (verified on a 300-maze random batch). No clock, no
  randomness, no environment input affects answers (the
  `MAZE_INPUT_DIR`/`MAZE_OUTPUT_DIR` overrides only change paths for
  local testing and default to `/input`/`/output`).

## 2. Harness (program/v1, run twice, same bytes) — PASS

- See §1: deterministic, file-based I/O, no state carried between runs.
- Each test runs under its own 0.75 s cap; the slowest local batch
  (39 serpentine mazes, 213k cells) is ~113 ms against the 750 ms cap
  on this machine (see §Speed), so even at the grader's ~4× slower CPU
  there is margin.

## 3. Source (run as committed, source only) — PASS

- `main.py` is hand-written source, committed locally (bf1f890).
  No minified, generated or lock files. No code is read from anywhere
  outside the repository at run time.

## 4. Tests (dev examples + hidden cases) — PASS

- All 3 public examples pass byte-identically: ex1-brief (8, -1),
  ex2-edges (15 edge mazes), p1-practice (40 mazes, ~212k cells).
  Confirmed twice: by direct runs against the kit references, and by
  the kit's own grader — `grade-local --driver process` (Python
  3.13.18) scores **100 of 100 points, 3/3 tests passed**, L1 regrade
  reproduced byte for byte (result_sha256
  8290d3511fea471624696ee7ead86a2f3e7641975ef2cb7e71656af837fef05c;
  local only — the server's differs by its Node version).
- 8 hidden-test-shaped stress batches (open grids, serpentine,
  pocket-unreachable, dense random walls, mixed, braided, cave) all
  agree with an independent one-sided BFS reference, as do 300 random
  mazes (2–30 rows/cols, wall densities 0–0.55, 93 unreachable).
- The Spec-axis code review additionally verified the bidirectional
  BFS first-meeting logic exhaustively: 70,144 small grids (3×3, 3×4,
  4×4, all wall configurations) plus ~3,000 random mazes up to 12×12,
  0 mismatches against plain BFS.
- Edge cases covered by ex2-edges and the random batches: 2×2 mazes,
  S adjacent to E, S boxed in, E reachable only across a diagonal,
  2×120 and 120×2 corridors, unreachable mazes (answer -1, never 0),
  no step cap (serpentine answers run past 1,000).

## 5. Gate (must pass every hidden case) — PASS (as far as testable)

- No hidden case can be run before the result, but every failure mode
  the rules list as "programs written to be wrong" is avoided by
  construction: file I/O (not stdin), all T answers in order, no
  leading T line, R before C, no diagonal moves, no edge wrap (padded
  grid), no row run-together, no 1,000-step cap, exact BFS (not
  Manhattan, not DFS-first-path, not greedy).

## 6. Ranking (least CPU time) — PASS, contender-plausible

- Scoring is least CPU time over repeated runs, net of the null-entry
  control; only the 10 fastest passing entries reach the timing heat.
- Local timings (best of 3–5, Python startup included; the null-entry
  startup on this machine is ~35 ms, so compute is ~35 ms less):

  | Batch | This solver | Plain BFS (kit reference shape) |
  | --- | --- | --- |
  | p1-practice (40 mazes, ~212k cells) | 62 ms | 91 ms |
  | 17 open 120×120 (244,800 cells) | 41 ms | 169 ms |
  | 39 serpentine (213k cells) | 113 ms | 105 ms |
  | 31 braided (241k cells) | 72 ms | 105 ms |
  | 8 stress batches, total | 470 ms | 649 ms |

- The grader's reference BFS took 0.19–0.22 s on the practice test;
  this solver is ~1.5× faster there and ~1.4× faster across the
  stress batches. The one shape where it trails plain BFS is long
  serpentine corridors (113 vs 105 ms) — both sides must walk the whole
  corridor, so the bidirectional meeting buys nothing there, but the
  gap is 8% on one test shape, not a gate failure.
- Method is exact by construction (bidirectional BFS + Manhattan
  shortcut only where the grid has no walls at all), so there is no
  heuristic cap below the winner: the optimal-method gate is met.
  First-run bounty, so no winner numbers exist to cite; the bar is the
  kit reference above.

## 7. Repository (≤1 MiB) — PASS

- 9,281 bytes total (`main.py` 5,099, `README.md` 3,043, `LICENSE`
  1,064, `.makefun/owner.json` 75). No lookup tables, no data files.

## 8. Compiled code — PASS

- Pure Python source; nothing is loaded, compiled or executed beyond
  `main.py` and the standard library.

## 9. Contenders (10 fastest by qualifying trial) — PLAUSIBLE

- 1,682 entries were already submitted when this bounty was found, so
  the heat is crowded. This entry beats the kit reference by ~1.4–1.5×
  on the shapes that dominate the hidden tests (open, braided, cave,
  mixed); whether that lands in the top 10 cannot be known before the
  final, but nothing in the entry itself is slow.

## 10. Transcripts — PENDING (top-level agent)

- This build ran as a Muse subagent; per the kit rules a subagent does
  not bundle — the top-level agent attaches the usage rows and bundles
  this session (agent_id in the build report) with the entry.
  `bundle --dry-run` confirms both sessions are found (this build's
  session + its parent watch session) and lists what the parent must
  still supply: the person's opening prompt (`--prompt-file`, origin
  scheduled), `--mcp none` (no MCP server was used), and the agent
  facts (`--provider meta --model muse-spark-1.3`, harness muse).
  Until then `check` reports `transcripts_present` FAIL and
  `grade-local` reports `no_transcripts` — both expected, not entry
  defects.

## Screening gate (partial_usage_lines / not_contender) — PASS

- Usage lines: the solver is a single real program; the bundle will
  carry the full build session (write → run → revise → test → review),
  so no partial-usage shape.
- Contender-ness: the entry is a genuine exact solver, not a
  one-liner; it passes every public example and every stress batch.
  The 5-second test does not apply to a code entry with no screen
  (file-in/file-out program); its "first screen" is the README, which
  states the method and the measured speed in the first lines.

## Code review (two axes, run before this review)

- Standards: no hard violations (no repo standards doc exists); one
  judgement-call smell — the two BFS sides duplicate the neighbour
  blocks 8 times — kept deliberately: extracting a helper would put a
  function call in the hot loop of a fastest-solver bounty.
- Spec: no material violation; the env-var I/O overrides are the only
  scope creep (harmless, defaults match the spec); bidirectional
  first-meeting and the Manhattan shortcut were verified, not eyeballed
  (see §4).

## Fixes applied during this review

- One bug was found and fixed during testing before the review: the
  first row-translation table left `#` as byte 35 (truthy), so walls
  read as open — fixed with a full 256-byte table and re-verified on
  all examples and batches.
- One real defect was found by running the kit's own grader:
  `grade-local --driver process` scored 0/100 because the process
  driver stands in for the `/input` and `/output` mounts with
  `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` (the house's own null
  entry reads them the same way), and the entry only read `/input`
  and `/output`. Fixed by reading those variables with `/input` and
  `/output` as fallbacks; re-graded at 100/100 and re-verified on all
  examples, stress batches and 300 random mazes. On the server's
  docker grading the paths are real mounts, so the fallback is what
  runs there.
