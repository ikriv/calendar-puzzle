// Calendar puzzle solver. Works in the browser (plain script) and in Node.

const BOARD = [
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun", null],
    ["Jul", "Aug", "Sep", "Oct", "Nov", "Dec", null],
    [1, 2, 3, 4, 5, 6, 7],
    [8, 9, 10, 11, 12, 13, 14],
    [15, 16, 17, 18, 19, 20, 21],
    [22, 23, 24, 25, 26, 27, 28],
    [29, 30, 31, null, null, null, null],
];
const SIZE = 7;

const PIECES = [
    ["XX.", ".X.", ".XX"],
    ["XXXX", "X..."],
    ["XXXX", ".X.."],
    ["XXX.", "..XX"],
    ["XXX", "XXX"],
    ["XXX", "X.X"],
    ["XXX", "XX."],
    ["XXX", "X..", "X.."],
];

// All distinct rotations and flips of a piece. Each one is a list of [row, col]
// offsets from its first filled square, in reading order.
function orientations(piece) {
    let cells = [];
    piece.forEach((line, r) => [...line].forEach((ch, c) => {
        if (ch === "X") cells.push([r, c]);
    }));

    const result = new Map();
    for (let i = 0; i < 8; i++) {
        cells.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
        const [r0, c0] = cells[0];
        const shape = cells.map(([r, c]) => [r - r0, c - c0]);
        result.set(JSON.stringify(shape), shape);
        cells = cells.map(([r, c]) => [c, -r]); // rotate
        if (i === 3) cells = cells.map(([r, c]) => [r, -c]); // flip
    }
    return [...result.values()];
}

const SHAPES = PIECES.map(orientations);

// PLACEMENTS[pos][piece]: every way to put the piece on the board so that its first
// square is at pos. Cells are numbered 0..48 in reading order.
const PLACEMENTS = Array.from({ length: SIZE * SIZE }, (_, pos) => {
    const row = Math.floor(pos / SIZE), col = pos % SIZE;
    return SHAPES.map(shapes => shapes
        .map(shape => shape.map(([dr, dc]) => [row + dr, col + dc]))
        .filter(cells => cells.every(([r, c]) => r < SIZE && c >= 0 && c < SIZE))
        .map(cells => cells.map(([r, c]) => r * SIZE + c)));
});

// Returns every solution for the date, e.g. solve("Dec", 29).
// A solution is a 7x7 grid: piece number 0..7, or null where the board shows.
function solve(month, day) {
    const FREE = -1;
    const board = BOARD.flat().map(
        item => item === null || item === month || item === day ? null : FREE);
    const used = PIECES.map(() => false);
    const solutions = [];

    function fits(cells) {
        for (const cell of cells) if (board[cell] !== FREE) return false;
        return true;
    }

    function paint(cells, value) {
        for (const cell of cells) board[cell] = value;
    }

    // The first empty cell must be covered by something: try every piece there.
    function fill(start) {
        const pos = board.indexOf(FREE, start);
        if (pos === -1) {
            solutions.push(BOARD.map((_, r) => board.slice(r * SIZE, (r + 1) * SIZE)));
            return;
        }
        for (let piece = 0; piece < PIECES.length; piece++) {
            if (used[piece]) continue;
            used[piece] = true;
            for (const cells of PLACEMENTS[pos][piece]) {
                if (!fits(cells)) continue;
                paint(cells, piece);
                fill(pos + 1);
                paint(cells, FREE);
            }
            used[piece] = false;
        }
    }

    fill(0);
    return solutions;
}

if (typeof module !== "undefined") module.exports = { BOARD, PIECES, solve };
