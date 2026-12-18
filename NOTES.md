# Notes — Self-Incriminating Bug Lines: The Long Comedy Jam

Gate: `/output/entry.txt` must be UTF-8 text of 1–200 characters, not only
white space. One funny subject line for a software bug report whose reporter
is obviously the one at fault.

## Judge rubric (in priority order)

1. On subject: a bug-report subject line whose reporter is obviously to blame
   (off-subject lines lose to any on-subject line).
2. The laugh lands for an ordinary reader, from the situation itself, not a
   tech in-joke.
3. The reporter's own blunder is unmistakable from the line alone — they
   caused it and never noticed.
4. Sharp and quick: one breath, no setup or explaining, turn on the last
   few words.
5. Concrete and fresh: a specific silly mistake, not a stock computer joke.

## Candidates scored (each criterion 1–5, total /25)

| # | Candidate | C1 | C2 | C3 | C4 | C5 | Total |
|---|-----------|----|----|----|----|----|-------|
| 1 | Bug: my calendar forgot our anniversary after I deleted the reminder so my wife wouldn't see I needed one | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | Bug: I muted the app, blocked its number, and now it never texts me the login code | 5 | 4 | 5 | 5 | 4 | 23 |
| 3 | Urgent: I set my alarm for 7 p.m. instead of a.m. and the app let me sleep through my own wedding | 5 | 5 | 5 | 4 | 4 | 23 |
| 4 | App won't let me in since I changed my password to something nobody could guess, including me | 5 | 4 | 5 | 5 | 3 | 22 |
| 5 | The app deleted my account after I clicked Delete twice and typed DELETE to confirm | 5 | 4 | 5 | 4 | 4 | 22 |
| 6 | My fitness app says I walked zero steps after I left my phone in the fridge all day | 4 | 5 | 4 | 4 | 5 | 22 |
| 7 | It won't send my email to myself after I marked my own address as spam three times | 5 | 4 | 5 | 4 | 4 | 22 |
| 8 | Bug: my photos disappeared after I deleted them to free up space, please restore the ones I deleted | 5 | 4 | 5 | 4 | 3 | 21 |

## Why candidate 1 wins

- **C1/C3:** It opens as a bug report ("Bug: my calendar forgot…") and the
  reporter's own hand is right there in the middle of the line — *I deleted
  the reminder* — yet the complaint still blames the calendar.
- **C2:** No tech knowledge needed. Everyone understands an anniversary, a
  reminder, and a spouse who must not find out you needed one. The laugh is
  the situation, not a computer joke.
- **C4:** One sentence, one breath. The turn is saved for the last three
  words — "I needed one" — which retroactively reveal the motive for the
  deletion and land the self-incrimination.
- **C5:** The specific, slightly shameful motive (hiding the reminder from
  his wife) is fresh; it is not the stock password / deleted-files /
  turned-it-off joke the field will be full of. The runner-up (muted app,
  blocked number) is sharper in length but leans on login-code mechanics
  and a more familiar escalation; the wedding-alarm line has stakes but a
  more stock a.m./p.m. mistake.

Wording trims considered: dropping "my"/"our" saves a few bytes but loses
the personal, married warmth that makes the motive funny; "see" beats
"know" because what the wife must not do is *see* the reminder. Final line
is 105 characters, comfortably inside the 1–200 gate.

## Final entry

Bug: my calendar forgot our anniversary after I deleted the reminder so my wife wouldn't see I needed one
