# Rock, Paper, Scissors

## RPS-001: Play a round

**Purpose:** one person plays a quick round against the computer.

- Choose rock, paper, or scissors. The computer chooses one move for that round.
- Display both choices and the result: **You win!**, **Computer wins**, or **It’s a tie**.
- Choosing again starts an independent round. No score or saved history.
- Keep the supplied interface and server. Name/color changes can wait until the rules work.

### Expected results

Results are from the **player’s perspective**. `determine_winner(player, computer)` in `game.py` returns `win`, `lose`, or `tie`. Inputs are the lowercase moves below; the supplied server rejects other choices.

| Player | Computer | Expected return |
| --- | --- | --- |
| rock | rock | tie |
| rock | paper | lose |
| rock | scissors | win |
| paper | rock | win |
| paper | paper | tie |
| paper | scissors | lose |
| scissors | rock | lose |
| scissors | paper | win |
| scissors | scissors | tie |

### Agreed plan

### Agreed plan

The selected customer is a casual player who wants a simple and easy-to-use Rock, Paper, Scissors game against the computer.

**Scope comparison:**

- **Scope 1 — Basic Game:** Allow the player to choose rock, paper, or scissors, generate a computer move, determine the winner, and display the result.
- **Scope 2 — Expanded Game:** Add features such as scoring, player accounts, saved game history, and statistics.

**Decision:** We will focus on Scope 1 because it provides the essential game experience and keeps the project small, manageable, and easy to test. Scope 2 features will remain outside the current project.

**Implementation plan:**

1. Implement the `determine_winner(player, computer)` function in `game.py`.
2. Compare the player's move with the computer's move.
3. Return `win`, `lose`, or `tie` based on the nine possible combinations.
4. Display both moves and the correct result through the existing interface.
5. Allow the player to start another independent round.
6. Reject missing or unsupported moves with an HTTP 400 response and a helpful error message.

**Testing plan:**

- Unit test all nine possible move combinations using literal expected results.
- Integration test a real game round and verify both moves and the result.
- Integration test invalid and missing inputs.
- End-to-end test a real browser round and replay.
- Run `.venv/bin/python check.py` to perform formatting, code analysis, automated tests, and browser checks.

**Design decisions:**

We will keep the existing Flask server and supplied interface. We will not add a database, accounts, scoring, saved history, or additional frameworks. The priority is to make one complete round work correctly before considering future improvements.

### Checks

Before coding, agree this small test plan with AI:

| Level | Cases and evidence |
| --- | --- |
| Unit — positive | All nine literal expected results above, including valid losses and ties. |
| Integration — positive | A submitted round uses the real rule function and displays both choices and the correct result. Fix the computer choice for the test. |
| Integration — negative | Reuse supplied missing/unsupported-move tests: HTTP 400 and a helpful explanation, without calling the rules. A crash is not the intended result. |
| E2E — positive | Add a real-browser round and replay in tests/e2e/test_round.py using the supplied live_server/page fixtures. Fix only the computer choice; use real rules and real HTTP. |

Use `unit`, `integration`, and `e2e` pytest markers. Run `.venv/bin/python check.py` for Black, Pylint, fast tests, and browser checks; then review the diff. Keep shared settings and meaningful assertions intact. The student still plays, inspects a rule and its test, and gives feedback. Browser automation does not establish every aspect of usability or application performance.

### Work record

- Issue: https://github.com/brandon-2006/RPS-001/issues/1
- Pull request / CI: add actual URLs when they exist.
- Implementation: **Not implemented.** The shell is supplied; `game.py` is unfinished.
- Checks: **Rules not verified.** Supplied request/browser tests cover the shell only. After implementation, record actual full-check results and your browser observations here; put detailed results in the PR. Passing formatting and analysis alone is not evidence of correct rules.
