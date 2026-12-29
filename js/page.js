// Where the 7x7 grid sits inside puzzle.png, in image pixels.
const GRID_LEFT = 85.5, GRID_TOP = 77.5, CELL = 93.1;

const COLORS = ["#d94f45", "#f0913a", "#f2cb45", "#63ad57", "#36a3a0", "#4679c4", "#8a5fb5", "#dc7ba6"];
const DAYS_IN_MONTH = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
const MONTHS = BOARD.slice(0, 2).flat().filter(Boolean);

const byId = id => document.getElementById(id);
const monthSelect = byId("month"), daySelect = byId("day");

let solutions = [];
let current = 0;

// Fill for all cells of a piece, plus a line along its outer edges only.
function drawPiece(grid, piece) {
    let fill = "", outline = "";
    grid.forEach((row, r) => row.forEach((value, c) => {
        if (value !== piece) return;
        const x = GRID_LEFT + c * CELL, y = GRID_TOP + r * CELL;
        const x2 = x + CELL, y2 = y + CELL;
        fill += `M${x} ${y}H${x2}V${y2}H${x}Z`;
        if (grid[r - 1]?.[c] !== piece) outline += `M${x} ${y}H${x2}`;
        if (grid[r + 1]?.[c] !== piece) outline += `M${x} ${y2}H${x2}`;
        if (row[c - 1] !== piece) outline += `M${x} ${y}V${y2}`;
        if (row[c + 1] !== piece) outline += `M${x2} ${y}V${y2}`;
    }));
    const color = COLORS[piece];
    return `<path d="${fill}" fill="${color}" stroke="${color}"/>` +
        `<path d="${outline}" stroke="#3b2a1a" stroke-width="3" stroke-linecap="round"/>`;
}

function show() {
    const grid = solutions[current];
    byId("pieces").innerHTML = PIECES.map((_, piece) => drawPiece(grid, piece)).join("");
    byId("status").textContent = `${current + 1} of ${solutions.length}`;
}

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
    daySelect.replaceChildren(...Array.from({ length: count }, (_, i) => new Option(i + 1)));
    daySelect.value = Math.min(selected, count);
}

const today = new Date();
monthSelect.replaceChildren(...MONTHS.map(m => new Option(m)));
monthSelect.selectedIndex = today.getMonth();
fillDays(today.getDate());
solveSelected();

monthSelect.addEventListener("change", () => { fillDays(Number(daySelect.value)); solveSelected(); });
daySelect.addEventListener("change", solveSelected);
byId("left").addEventListener("click", () => step(-1));
byId("right").addEventListener("click", () => step(1));
