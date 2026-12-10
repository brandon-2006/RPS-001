# RPS-001 — Rock, Paper, Scissors
## Creative Project Plan (IS218)

**Student:** Brandon Guaman  
**Project:** RPS-001 — Play a Round  
**Course:** IS218

## 1. Project Overview

RPS-001 is a browser-based Rock, Paper, Scissors game that allows a player to compete against the computer.

The goal is to create a functional game that follows the traditional rules, accepts player input, generates a computer choice, and displays the correct outcome.

The initial project focuses on one round at a time. Scoring, accounts, and permanent game history are not part of the original RPS-001 requirements.

## 2. Target Audience

The target audience is casual players who want a simple game that is easy to understand and play.

The application should be suitable for users with limited technical experience. Players should be able to select a move, understand the result, and play another round.

## 3. User Stories

- As a player, I want to select rock, paper, or scissors so I can play against the computer.
- As a player, I want to see the computer's choice so I can understand the result.
- As a player, I want the application to identify wins, losses, and ties.
- As a player, I want to play another round without restarting the application.
- As a player, I want invalid input to be rejected.

## 4. User Account Workflow — Future Design Research

The following workflow explores how a future version of a game platform could support user accounts. It is not part of the original RPS-001 implementation.

**Sign in:** A returning user enters an email and password through a secure sign-in page.

**Perform a useful action:** The user plays a game.

**Save a result:** A future account-enabled version could save the round result to the user's account.

**Private history:** The user could visit a private history page to review previously saved results.

**Update account:** The user could update their display name or password through account settings.

These features would require additional requirements, authentication, database storage, and privacy protections before implementation.

## 5. Technology Choices

- **Python:** Implements the game logic and determines game outcomes.
- **HTML:** Provides the browser interface.
- **CSS:** Styles the application.
- **JavaScript:** Supports browser-side interaction where needed.
- **Pytest:** Tests game behavior and expected outcomes.
- **Playwright:** Supports browser-based testing.
- **Git and GitHub:** Track project changes and store the source code.

These tools fit the project because they support a small web-based Python application and provide ways to test its behavior.

## 6. System Architecture and Data Flow

The application uses a browser and server architecture.

1. The player selects a move in the browser.
2. The browser sends the move to the server.
3. The server validates the player's selection.
4. The game logic generates or receives the computer's move.
5. The server determines the outcome.
6. The application returns the result to the browser.

The original game only needs the information required for the current round. It does not need to retain personal information or permanent game history.

## 7. Privacy and Security

The application should reject invalid input and avoid collecting unnecessary personal information.

The server should validate incoming requests rather than trusting browser input.

If account functionality is added in a separate future version, passwords should be securely hashed, authentication should use secure sessions, and private history should only be accessible to the account owner.

## 8. Design Pattern Comparison

### Option A: Simple function-based design

A function receives the player's choice and computer's choice and determines the result.

Advantages:
- Simple to understand.
- Easy to test.
- Appropriate for three possible moves.
- Requires less unnecessary code.

### Option B: Strategy design pattern

A strategy pattern could separate different game rules into individual components.

Advantages:
- Supports more complicated rule systems.
- Makes alternative game behaviors easier to organize.

Disadvantages:
- Adds complexity.
- Is unnecessary for the current three-choice game.

### Final decision

The simple function-based approach is more appropriate for RPS-001 because the application has a small number of rules and outcomes.

## 9. Planned Testing

The following checks are planned and have not been marked as completed.

| Check | Expected result |
|---|---|
| Rock against rock | Tie |
| Rock against scissors | Player wins |
| Rock against paper | Player loses |
| All nine move combinations | Correct result |
| Invalid input | Rejected with a helpful response |
| Browser round | Both choices and outcome displayed |
| Replay | Player can start another round |
| Keyboard accessibility | Controls can be reached and used |
| Phone compatibility | Interface remains usable on a small screen |

The full automated check command specified by the project is:

`.venv/bin/python check.py`

## 10. AI Review and User Feedback

AI assistance can review the project requirements, suggest improvements, and identify missing test cases.

A real classmate review is also planned. The reviewer will be asked to play a round, understand the displayed result, and try another round.

**Classmate reviewer:** Pending.

**Feedback link:** To be added after the actual review.

**Changes based on feedback:** To be documented after feedback is received.

## 11. Measurement Plan

A useful measurement would be the percentage of tested game combinations that produce the correct result.

This can be measured by comparing actual test results with the expected outcomes in the project specification.

The goal is to verify that the game consistently follows the traditional rules.

## 12. Project Scope

The current RPS-001 scope includes:

- Accepting rock, paper, or scissors.
- Generating a computer choice.
- Determining wins, losses, and ties.
- Displaying the outcome.
- Allowing another round.
- Rejecting invalid input.

Account registration, saved history, scoring, and account management are outside the original project scope.

## 13. Project Resources

- Repository: https://github.com/brandon-2006/RPS-001
- Specification: https://github.com/brandon-2006/RPS-001/blob/main/SPEC.md
- Issues: https://github.com/brandon-2006/RPS-001/issues
- Career research site: https://brandon-2006.github.io/portfolio-review-1/research.html

## 14. Work Record

**Project:** RPS-001 — Play a Round

**Current status:** Planning and implementation progress should reflect the actual repository.

**Issue:** Add the actual project issue link.

**Pull request:** Add the actual pull request link when available.

**Automated checks:** Planned until the full check command has been run.

**Next steps:**
1. Review the project specification.
2. Implement the agreed game behavior.
3. Run automated checks.
4. Test the game in a browser.
5. Complete keyboard and phone checks.
6. Obtain classmate feedback.
7. Record actual revisions and test results.
7. Record actual revisions and test results.
