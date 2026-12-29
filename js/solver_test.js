// Run with: node --test js/solver_test.js
const test = require("node:test");
const assert = require("node:assert");
const { BOARD, PIECES, solve } = require("./solver.js");

const labels = BOARD.flat();
const months = BOARD.slice(0, 2).flat().filter(Boolean);
// Number of squares in each piece, joined into text so it's easy to compare.
const pieceSizes = PIECES.map(piece => piece.join("").replaceAll(".", "").length).join();

for (const month of months) {
    test(`every day of ${month} has valid, distinct solutions`, () => {
        for (let day = 1; day <= 31; day++) {
            const solutions = solve(month, day);
            assert.ok(solutions.length > 0, `${month} ${day} has no solution`);
            assert.equal(new Set(solutions.map(String)).size, solutions.length);

            for (const grid of solutions) {
                // Collect the labels left uncovered and count the squares of each piece.
                const visible = [];
                const sizes = PIECES.map(() => 0);
                grid.flat().forEach((piece, position) => {
                    if (piece !== null) sizes[piece]++;
                    else if (labels[position] !== null) visible.push(labels[position]);
                });
                assert.equal(visible.join(), `${month},${day}`);
                assert.equal(sizes.join(), pieceSizes);
            }
        }
    });
}
