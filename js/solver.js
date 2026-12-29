// Calendar puzzle solver. Works in the browser (plain script) and in Node.
//
// The board has 43 squares and the eight pieces cover 41 of them, so exactly two
// squares stay visible: the month and the day.

// null marks the squares of the 7x7 grid that are not part of the board.
const BOARD = [
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun", null],
    ["Jul", "Aug", "Sep", "Oct", "Nov", "Dec", null],
    [1, 2, 3, 4, 5, 6, 7],
    [8, 9, 10, 11, 12, 13, 14],
    [15, 16, 17, 18, 19, 20, 21],
    [22, 23, 24, 25, 26, 27, 28],
    [29, 30, 31, null, null, null, null],
];
const SIZE = 7; // the grid is SIZE x SIZE

// X is a filled square, a dot is an empty one.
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

// Compares two [row, col] cells by reading order: top row first, left to right within a
// row. If the rows are the same, their difference is 0, so || moves on to the columns.
// Nothing else to compare: two cells of a piece can't share both row and column.
function byReadingOrder([rowA, colA], [rowB, colB]) {
    return rowA - rowB || colA - colB;
}

// All distinct rotations and flips of a piece. Each one is a list of [row, col]
// offsets from its first filled square, in reading order.
function orientations(piece) {
    let cells = [];
    piece.forEach((line, row) => [...line].forEach((symbol, col) => {
        if (symbol === "X") cells.push([row, col]);
    }));

    // Symmetric pieces give the same shape more than once. The key is the shape as text,
    // so repeats overwrite each other and only distinct shapes remain.
    const shapesByKey = new Map();

    // 4 rotations, then a flip and 4 more rotations.
    for (let turn = 0; turn < 8; turn++) {
        // Sorting puts the first filled square at index 0. It also makes equal shapes
        // list their cells in the same order, so that their keys match.
        cells.sort(byReadingOrder);

        // Rotation can make coordinates negative. That's fine: only the offsets matter.
        const [firstRow, firstCol] = cells[0];
        const shape = cells.map(([row, col]) => [row - firstRow, col - firstCol]);
        shapesByKey.set(JSON.stringify(shape), shape);

        cells = cells.map(([row, col]) => [col, -row]); // rotate by 90 degrees
        if (turn === 3) cells = cells.map(([row, col]) => [row, -col]); // mirror left-right
    }
    return [...shapesByKey.values()];
}

// SHAPES[piece]: all orientations of that piece.
const SHAPES = PIECES.map(orientations);

// PLACEMENTS[position][piece]: every way to put the piece on the grid so that its first
// square is at that position. Positions are numbered 0..48 in reading order, and a
// placement is the list of positions it covers. Working this out once, up front, means
// the search doesn't have to check for the edges of the grid.
const PLACEMENTS = Array.from({ length: SIZE * SIZE }, (_, position) => {
    const firstRow = Math.floor(position / SIZE), firstCol = position % SIZE;
    return SHAPES.map(shapes => shapes
        .map(shape => shape.map(([rowOffset, colOffset]) =>
            [firstRow + rowOffset, firstCol + colOffset]))
        // No need to check row >= 0: the first square is in the shape's top row.
        // Columns can go left of the first square, so both sides are checked.
        .filter(cells => cells.every(([row, col]) => row < SIZE && col >= 0 && col < SIZE))
        .map(cells => cells.map(([row, col]) => row * SIZE + col)));
});

// Returns every solution for the date, e.g. solve("Dec", 29).
// A solution is a 7x7 grid: piece number 0..7, or null where no piece goes (the month,
// the day, and the squares outside the board).
function solve(month, day) {
    const FREE = -1; // must be covered, but isn't yet

    // The grid as a flat list of 49 squares, changed in place during the search.
    const squares = BOARD.flat().map(
        label => label === null || label === month || label === day ? null : FREE);
    const used = PIECES.map(() => false);
    const solutions = [];

    function fits(placement) {
        for (const position of placement) {
            if (squares[position] !== FREE) return false;
        }
        return true;
    }

    function paint(placement, value) {
        for (const position of placement) squares[position] = value;
    }

    // Always work on the first free square. Something must cover it, so if no piece can,
    // this branch is a dead end and we back up at once. Everything before that square is
    // already filled, so it has to be the first square of whichever piece covers it.
    // searchFrom only saves time: all squares before it are known to be filled.
    function fill(searchFrom) {
        const position = squares.indexOf(FREE, searchFrom);
        if (position === -1) {
            // Nothing left to cover. Save a copy, because squares will keep changing.
            solutions.push(BOARD.map((_, row) => squares.slice(row * SIZE, (row + 1) * SIZE)));
            return;
        }
        for (let piece = 0; piece < PIECES.length; piece++) {
            if (used[piece]) continue;
            used[piece] = true;
            for (const placement of PLACEMENTS[position][piece]) {
                if (!fits(placement)) continue;
                paint(placement, piece);
                fill(position + 1);
                paint(placement, FREE); // take the piece back and try the next option
            }
            used[piece] = false;
        }
    }

    fill(0);
    return solutions;
}

// Node needs an export for the tests. In the browser, page.js uses these names directly.
if (typeof module !== "undefined") module.exports = { BOARD, PIECES, solve };
