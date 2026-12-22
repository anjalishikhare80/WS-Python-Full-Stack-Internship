
function printSquare(n) {
    for (let i = 1; i <= n; i++) {
        let row = "";
        for (let j = 1; j <= n; j++) {
            row += "* ";
        }
        console.log(row);
    }
}

function printTriangle(n) {
    for (let i = 1; i <= n; i++) {
        let row = "";
        for (let j = 1; j <= i; j++) {
            row += "* ";
        }
        console.log(row);
    }
}

function printInvertedTriangle(n) {
    for (let i = n; i >= 1; i--) {
        let row = "";
        for (let j = 1; j <= i; j++) {
            row += "* ";
        }
        console.log(row);
    }
}

function printPyramid(n) {
    for (let i = 1; i <= n; i++) {
        let row = " ".repeat(n - i);
        for (let j = 1; j <= i; j++) {
            row += "* ";
        }
        console.log(row);
    }
}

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

function printNumberPyramid(n) {
    for (let i = 1; i <= n; i++) {
        let row = "";
        for (let j = 1; j <= (2 * i - 1); j++) {
            row += i;
        }
        console.log(row);
    }
}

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

const readline = require("readline");

const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
});

rl.question("Enter Task Number (1-10): ", function(choice) {
    rl.question("Enter the value of n: ", function(value) {
        choice = Number(choice);
        let n = Number(value);

        if (!Number.isInteger(n) || n < 1 || !Number.isInteger(choice) || choice < 1 || choice > 10) {
            console.log("Please enter a valid task number and a positive integer.");
        } else {
            console.log("\nPattern Assignment - Task " + choice + "\n");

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

        rl.close();
    });
});
