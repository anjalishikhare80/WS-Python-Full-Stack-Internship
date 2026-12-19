
// Task 1: Print a Square of Asterisks
function printSquare(n) {
    for (let i = 1; i <= n; i++) {
        let row = "";
        for (let j = 1; j <= n; j++) {
            row += "* ";
        }
        console.log(row);
    }
}

// Task 2: Print a Right-Angled Triangle
function printTriangle(n) {
    for (let i = 1; i <= n; i++) {
        let row = "";
        for (let j = 1; j <= i; j++) {
            row += "* ";
        }
        console.log(row);
    }
}

// Task 3: Print an Inverted Right-Angled Triangle
function printInvertedTriangle(n) {
    for (let i = n; i >= 1; i--) {
        let row = "";
        for (let j = 1; j <= i; j++) {
            row += "* ";
        }
        console.log(row);
    }
}

// Task 4: Print a Pyramid
function printPyramid(n) {
    for (let i = 1; i <= n; i++) {
        let row = " ".repeat(n - i);
        for (let j = 1; j <= i; j++) {
            row += "* ";
        }
        console.log(row);
    }
}

// Task 5: Print a Diamond
function printDiamond(n) {
    for (let i = 1; i <= n; i++) {
        let row = " ".repeat(n - i);
        for (let j = 1; j <= i; j++) {
            row += "* ";
        }
        console.log(row);
    }

    for (let i = n - 1; i >= 1; i--) {
        let row = " ".repeat(n - i);
        for (let j = 1; j <= i; j++) {
            row += "* ";
        }
        console.log(row);
    }
}

// Task 6: Number Pyramid
function printNumberPyramid(n) {
    for (let i = 1; i <= n; i++) {
        let row = "";
        for (let j = 1; j <= (2 * i - 1); j++) {
            row += i;
        }
        console.log(row);
    }
}

// Task 7: Pascal's Triangle
function printPascalsTriangle(n) {
    let previousRow = [];

    for (let i = 0; i < n; i++) {
        let currentRow = [1];

        for (let j = 1; j < i; j++) {
            currentRow[j] = previousRow[j - 1] + previousRow[j];
        }

        if (i > 0) {
            currentRow.push(1);
        }

        console.log(" ".repeat(n - i) + currentRow.join(" "));
        previousRow = currentRow;
    }
}

// Task 8: Hollow Square
function printHollowSquare(n) {
    for (let i = 1; i <= n; i++) {
        let row = "";

        for (let j = 1; j <= n; j++) {
            if (i === 1 || i === n || j === 1 || j === n) {
                row += "* ";
            } else {
                row += "  ";
            }
        }

        console.log(row);
    }
}

// Task 9: Hourglass Pattern
function printHourglass(n) {
    for (let i = n; i >= 1; i--) {
        let row = " ".repeat(n - i);
        for (let j = 1; j <= (2 * i - 1); j++) {
            row += "*";
        }
        console.log(row);
    }

    for (let i = 2; i <= n; i++) {
        let row = " ".repeat(n - i);
        for (let j = 1; j <= (2 * i - 1); j++) {
            row += "*";
        }
        console.log(row);
    }
}

// Task 10: Zig-Zag Pattern
function printZigZag(n) {
    if (n < 2) {
        console.log("*");
        return;
    }

    let width = 3 * n;
    let period = 2 * (n - 1);

    for (let i = 0; i < n; i++) {
        let row = "";

        for (let j = 0; j < width; j++) {
            let position = j % period;

            if (position === i || position === period - i) {
                row += "* ";
            } else {
                row += "  ";
            }
        }

        console.log(row);
    }
}

// Run Selected Task
let choice = Number(prompt("Enter Task Number (1-10):"));
let n = Number(prompt("Enter the value of n:"));

if (!Number.isInteger(n) || n < 1 || !Number.isInteger(choice) || choice < 1 || choice > 10) {
    console.log("Please enter a valid task number and a positive integer.");
} else {
    console.log("Pattern Assignment - Task " + choice);

    switch (choice) {
        case 1:
            printSquare(n);
            break;
        case 2:
            printTriangle(n);
            break;
        case 3:
            printInvertedTriangle(n);
            break;
        case 4:
            printPyramid(n);
            break;
        case 5:
            printDiamond(n);
            break;
        case 6:
            printNumberPyramid(n);
            break;
        case 7:
            printPascalsTriangle(n);
            break;
        case 8:
            printHollowSquare(n);
            break;
        case 9:
            printHourglass(n);
            break;
        case 10:
            printZigZag(n);
            break;
    }
}
