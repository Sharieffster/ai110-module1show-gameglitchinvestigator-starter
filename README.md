# 🎮 Game Glitch Investigator: The Impossible Guesser

## 🚨 The Situation

You asked an AI to build a simple "Number Guessing Game" using Streamlit.
It wrote the code, ran away, and now the game is unplayable. 

- You can't win.
- The hints lie to you.
- The secret number seems to have commitment issues.

## 🛠️ Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Run the broken app: `python -m streamlit run app.py`

## 🕵️‍♂️ Your Mission

1. **Play the game.** Open the "Developer Debug Info" tab in the app to see the secret number. Try to win.
2. **Find the State Bug.** Why does the secret number change every time you click "Submit"? Ask ChatGPT: *"How do I keep a variable from resetting in Streamlit when I click a button?"*
3. **Fix the Logic.** The hints ("Higher/Lower") are wrong. Fix them.
4. **Refactor & Test.** - Move the logic into `logic_utils.py`.
   - Run `pytest` in your terminal.
   - Keep fixing until all tests pass!

## 📝 Document Your Experience

I found and repaired several bugs in the original AI-generated game:

- The difficulty range text and actual game range did not always match
- New games were resetting the secret number incorrectly
- The hint logic and secret comparison flow were inconsistent
- The game logic was mixed into app.py instead of being reusable and testable

- The game is a Streamlit number guessing game with difficulty levels, score tracking, and attempt limits.
- The main issues I found were incorrect state handling, inconsistent hint logic, and range mismatch problems.
- I fixed the logic by refactoring functions into logic_utils.py, cleaning up session state, and removing the incorrect string/int comparison flow.

## 📸 Demo Walkthrough

Describe your fixed game in numbered steps so a reader can follow along without watching a video:

1. The user selects a difficulty level, such as Normal.
2. The game displays the correct number range for that difficulty.
3. The user enters a guess of 40.
4. The game responds with "Too Low."
5. The user enters a guess of 70.
6. The game responds with "Too High."
7. The user enters the correct secret number.
8. The game shows a win message, updates the score, and ends the round.

**Screenshot** *(optional)*: <!-- Insert a screenshot of your fixed, winning game here -->

## 🧪 Test Results

```
# Paste your pytest output here, e.g.:
# pytest tests/
# ========================= X passed in 0.XXs =========================
```
==================================================================================== test session starts ====================================================================================
platform win32 -- Python 3.13.13, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\VS Code\ai110-module1show-gameglitchinvestigator-starter-main
plugins: anyio-4.14.0
collected 7 items                                                                                                                                                                            

tests\test_game_logic.py .......                                                                                                                                                       [100%]

===================================================================================== 7 passed in 0.02s =====================================================================================
PS C:\VS Code\ai110-module1show-gameglitchinvestigator-starter-main> 

## 🚀 Stretch Features

- [ ] [If you choose to complete Challenge 4, describe the Enhanced UI changes here — a screenshot is optional]
