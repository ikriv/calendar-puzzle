// Where the 7x7 grid sits inside puzzle.webp, in image pixels.
const GRID_LEFT = 85.5, GRID_TOP = 77.5, CELL = 93.1;

// One color per piece, in the order of PIECES in solver.js.
const COLORS = ["#d94f45", "#f0913a", "#f2cb45", "#63ad57", "#36a3a0", "#4679c4", "#8a5fb5", "#dc7ba6"];
// February has 29, because the page doesn't ask for a year.
const DAYS_IN_MONTH = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
const MONTHS = BOARD.slice(0, 2).flat().filter(Boolean);

const byId = id => document.getElementById(id);
const monthSelect = byId("month"), daySelect = byId("day");

let solutions = [];
let current = 0; // index of the solution on screen

// Returns the SVG for one piece: a colored area plus a line along its outer edges.
// In the path strings, M = move to, H/V = horizontal/vertical line to, Z = close.
function drawPiece(grid, piece) {
    let area = "", outline = "";
    grid.forEach((line, row) => line.forEach((value, col) => {
        if (value !== piece) return;
        const left = GRID_LEFT + col * CELL, right = left + CELL;
        const top = GRID_TOP + row * CELL, bottom = top + CELL;
        area += `M${left} ${top}H${right}V${bottom}H${left}Z`;

        // A side is an outer edge if the neighbor there isn't the same piece.
        // Outside the grid the neighbor is undefined, which also counts.
        if (grid[row - 1]?.[col] !== piece) outline += `M${left} ${top}H${right}`;
        if (grid[row + 1]?.[col] !== piece) outline += `M${left} ${bottom}H${right}`;
        if (line[col - 1] !== piece) outline += `M${left} ${top}V${bottom}`;
        if (line[col + 1] !== piece) outline += `M${right} ${top}V${bottom}`;
    }));
    const color = COLORS[piece];
    // The area's own thin stroke hides hairline gaps between neighboring squares.
    return `<path d="${area}" fill="${color}" stroke="${color}"/>` +
        `<path d="${outline}" stroke="#3b2a1a" stroke-width="3" stroke-linecap="round"/>`;
}

// Draws the current solution and updates the "1 of 54" counter.
function show() {
    const grid = solutions[current];
    byId("pieces").innerHTML = PIECES.map((_, piece) => drawPiece(grid, piece)).join("");
    byId("status").textContent = `${current + 1} of ${solutions.length}`;
}

// Moves by delta solutions, wrapping around at both ends. Adding the length keeps the
// number positive: in JavaScript, -1 % 54 is -1, not 53.
function step(delta) {
    current = (current + delta + solutions.length) % solutions.length;
    show();
}

function solveSelected() {
    solutions = solve(monthSelect.value, Number(daySelect.value));
    current = 0;
    show();
}

// Offer only the days the month has, keeping the selected day if possible.
function fillDays(selected) {
    const count = DAYS_IN_MONTH[monthSelect.selectedIndex];
    daySelect.replaceChildren(...Array.from({ length: count }, (_, index) => new Option(index + 1)));
    daySelect.value = Math.min(selected, count);
}

// Start with today's date.
const today = new Date();
monthSelect.replaceChildren(...MONTHS.map(month => new Option(month)));
monthSelect.selectedIndex = today.getMonth();
fillDays(today.getDate());
solveSelected();

monthSelect.addEventListener("change", () => { fillDays(Number(daySelect.value)); solveSelected(); });
daySelect.addEventListener("change", solveSelected);
byId("left").addEventListener("click", () => step(-1));
byId("right").addEventListener("click", () => step(1));
