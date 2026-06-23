# 💭 Reflection: Game Glitch Investigator

Answer each question in 3 to 5 sentences. Be specific and honest about what actually happened while you worked. This is about your process, not trying to sound perfect.

## 1. What was broken when you started?

When I first ran the game, it did just look like a normal guessing game, but a few of the parts/sections behaved incorrectly. I think that the biggest problems were that the hint logic would become inconsistent and that the difficulty range text did not always match the actual secret number range, and the session state did not reset cleanly when starting a new game. I also noticed that the game logic was mixed into app.py, which made it harder to test and understand. Of course for me as well the hints/hint logic was also backward, which took me an embarassingly long time to realize haha.


**Bug Reproduction Log**

Document at least 3 bugs you found. Add rows as needed.

| Input | Expected Behavior | Actual Behavior | Console Output / Error |
|-------|-------------------|-----------------|------------------------|
| Guess 60 when secret was 50 | "Too High" | Hint could behave inconsistently depending on attempt flow | none |
| Select Hard difficulty | Range should be 1 to 50 | UI still showed 1 to 100 in the guess prompt | none |
| Click New Game | Secret should reset using selected difficulty | Secret reset to a random 1 to 100 value instead | none |

---

## 2. How did you use AI as a teammate?

I used copilot to help me out thoughout this project as I was refamiliarizing myself with python and it's logic

I used copilot also to help explain the buggy logic step by step and to suggest how to separate the game rules from the Streamlit interface. One correct suggestion was moving parse_guess, check_guess, and update_score into logic_utils.py, which did definitely made the code a lot  easier to test and verify. I made sure to test that it was correct by running pytest and by manually playing the game after the refactor.

One misleading suggestion I thought was copilot said to keep changing the secret value into a string on some attempts. That did not actually fix the bug and made the comparison logic a loit harder to trust. I did double check that it was wrong because the game behavior became inconsistent, especially around hint generation and checking guesses.

---

## 3. Debugging and testing your fixes

I decided a bug was fixed only after I tested it both in the browser and with automated tests. For example, after I changed the difficulty range and reset logic, I ran the game in Streamlit and confirmed that the displayed range matched the actual secret number range. I also ran pytest and checked that the logic functions returned the expected values for high, low, win, and invalid input cases. AI helped me think of what to test, but I verified the results myself.

---

## 4. What did you learn about Streamlit and state?

Streamlit reruns the app from top to bottom every time you interact with an actual widget. all it means is that the variables don't persist the way you might expect in a regular Python script. the regular session state is how you keep values like the secret number, score, attempts, and history between reruns so the game can continue properly.

---

## 5. Looking ahead: your developer habits

One habit I want to keep is writing tests for logic before trusting that a fix is complete. I also want to make sure that I keep separating UI code from actual hard logic just because it makes debugging so much easier (where I don't have to get super confused when I'm asking for help!). Next time I work with AI, I'd definitely need to be a bit more specific when asking for help and less likely to accept a suggestion without checking it against the actual code behavior.  Of course, this project made me realize that AI can speed things up, yes, but it still needs (a lot of) human review to avoid some of the smaller more subtle bugs.