# Calendar Puzzle Solver

**Try it: [ikriv.com/calendar](https://ikriv.com/calendar/)**

The calendar puzzle is a wooden board with a square for each month and each day of the month, plus eight flat pieces that can be rotated and flipped. To solve it for a given date, cover the whole board with the pieces so that only that month and that day stay visible.

| Empty board | Solved for December 29 |
|:---:|:---:|
| <img src="images/empty.webp" width="280" alt="Empty board"> | <img src="images/solved.webp" width="280" alt="Board solved for December 29"> |

Every date has a solution, and usually many.

## How the solvers work

All the solvers here use the same idea:

1. Find the first empty square, going left to right, top to bottom.
2. Try every unused piece that can cover it, in every rotation and flip.
3. If one fits, place it and repeat from step 1. If none fits, take back the last piece and try the next option.

Steps 1 and 2 make it much faster than naïve brute force. Each square has to be covered by *something*, so if nothing fits, there is no point in trying the rest of the board. This is what makes the search fast: a solution takes less than 0.1 seconds.

## How many solutions are there?

It depends on the date. The chart shows how many of the 366 dates (including February 29) have a given number of solutions, in groups of 5:

<img src="images/histogram.svg" width="640" alt="Chart of the number of solutions per date. Most dates have a few dozen solutions, a few have up to 216.">

- **Hardest date:** October 6, with only 7 solutions.
- **Easiest date:** January 25, with 216.
- **Typical date:** half of all dates have between 40 and 84 solutions, and the median is 59.
- **The 6th is hard:** in 7 months out of 12, no other day has fewer solutions. The 24th is about as bad. In both cases, the visible day cuts off a corner of the board (the 7 or the 31), so that it can be reached from one side only. This is probably what makes these days hard.

The shape is close to the *log-normal* distribution: the one you get when the logarithms of the numbers, rather than the numbers themselves, follow a bell curve. It is common when many random factors multiply. That may be what happens here, since each piece you place multiplies the number of options by some factor, but this is a guess, not a proof.

## What's in the repo

| Folder | What it is |
|---|---|
| `js` | The web page: pick a date and browse all its solutions |
| `python/human` | Python solver written by a human, with fixes by Claude |
| `python/claude` | Python solver written by Claude from scratch |

### Why two Python solvers?

I wrote the first one by hand, but it ran forever. I asked Claude for ideas, and it found two problems:

- **Off by one bug: pieces could never touch the bottom or right edge**, so there was no solution to find.
- **The search didn't stop at dead ends.** If nothing fit the first empty square, it moved on to the next one, although the first one could never be filled.

With these fixed, it worked. Then I asked Claude what it would have done differently, and the second solver is the answer.

### Python: the human version

The code is meant to look like the puzzle. The board is laid out as a grid, and you can see the shape of each piece:

```python
(
    (X, X, _),
    (_, X, _),
    (_, X, X)
),
```

I thought of using strings instead, which take less typing, but by then there was too much code to change.

There is one board, and the program changes it as it goes: it puts a piece down, and removes it if that didn't work out. I did this to avoid copying the board at every step. That turned out to be premature optimization: Claude's version makes copies and is just as fast. Finding a solution for each month and day combination takes about 2 seconds in total with either one.

It took me about 2 hours 40 minutes to write the initial (broken) version, and then Claude fixed it in about 5 minutes. I had tests, but writing them was extremely annoying, as I had to generate expected and actual solutions by hand, and it was a lot of typing. This is how I missed the off-by-one error when trying to fit the pieces: I had a test for the fitting function, but I didn't verify the edge case.

### Python: the Claude version

Here each piece is a single line of text, with slashes between the rows. It's compact, but harder to picture:

```python
"XX. / .X. / .XX",
```

The program turns it into a set of (row, column) pairs. The board is also a set: the squares that still need to be covered. A piece fits if all its squares are in that set, and this one check takes care of both the board edges and the other pieces.

The solution is purely functional, in a sense that we don't modify data in place. Each step starts with a modified read-only copy of the previous position. If it turns out to be a dead-end, we just discard it, there is no need to undo changes.

### The JavaScript version

Written by Claude. It changes one board in place, like the human version, but finds all the solutions rather than just one. Before searching, it lists every position where each piece fits on the empty board, so the search only has to check that the squares are free.

### Side by side Comparison

Each variant of the project does the job, but they vary slightly by their approach.

| | Python: human | Python: Claude | JavaScript |
|---|---|---|---|
| **Piece in the source code** | Grid, looks like the piece | One line of text | One string per row |
| **Piece during the search** | Grid | Set of offsets from its first square | List of board squares it covers |
| **Board during the search** | 7x7 grid | Set of free squares, read-only | List of 49 squares |
| **Rotations and flips prepared in advance** | Yes | Yes | Yes |
| **Positions on the board prepared in advance** | No | No | Yes |
| **Rotation can produce negative offsets\*** | No | Yes | Yes |
| **Check that a piece doesn't stick out of the grid** | On every attempt, by comparing coordinates | On every attempt, by comparing sets: squares outside the grid are never in the free set | Once, when precomputing valid piece positions |
| **Trying a piece** | Changes the board, then undoes it | Makes a new set | Changes the board, then undoes it |
| **Solutions found** | The first one | Iterator generates solutions one by one | Returns a list of solutions |
| **Choosing the date** | Edit the code | Command line | Web page |
| **What the tests check** | Individual functions | One solution for every date, all solutions for three dates | All solutions for every date: the right date is visible and each piece covers the right number of squares. Doesn't check the shapes, or that no solution is missing |
| **Lines of code\*\*: solver** | 89 | 47 | 65 |
| **Lines of code\*\*: board and pieces** | 48 | 19 | 19 |
| **Lines of code\*\*: tests** | 272 | 26 | 25 |

\* An offset is the distance from the piece's first square: the leftmost one in its top row. If a lower row sticks out to the left of it, the column offset is negative. The human version keeps each piece in a grid that starts at zero, and shifts the whole grid to the left instead.

\*\* Without blank lines and comments. The solver lines don't include printing the result, choosing the date, or the web page.

### Features Proposed by Claude

* Go back as soon as the first empty square can't be covered
* Store a piece as a list of squares, not a grid
* One try per rotation: the first filled square of the piece must cover the first empty square of the board
* Use one set comparison to check overlap with both taken squares and the edges of the grid (Python only)
* Prepare all valid piece positions in advance (JavaScript only)
* Test that solutions follow the rules, instead of typing in the expected boards

The last one comes with an asterisk: tests generated by Claude check only general properties of the solution, such as "there are no unfilled squares", and invalid solutions can slip through.

## Running it

- **Web page:** open `js/index.html` in a browser. No server is needed.
- **Human version:** `python python/human/puzzle.py`. The date is set in `main()`.
- **Claude version:** `python python/claude/solver.py Dec 29`, or leave out the date to use today's.
- **Tests:** `pytest` for Python (install it with `pip install pytest`), `node --test js/solver_test.js` for JavaScript.
