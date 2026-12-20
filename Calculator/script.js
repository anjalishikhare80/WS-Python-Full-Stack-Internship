
let display = document.getElementById("display");
let previousDisplay = document.getElementById("previousDisplay");

let firstNumber = "";
let operator = "";
let isNewNumber = false;

function addNumber(number) {
    if (display.value === "Error") {
        clearDisplay();
    }

    if (isNewNumber) {
        display.value = "0";
        isNewNumber = false;
    }

    if (number === "." && display.value.includes(".")) {
        return;
    }

    if (display.value === "0" && number !== ".") {
        display.value = number;
    } else {
        display.value += number;
    }
}

function chooseOperator(selectedOperator) {
    if (display.value === "Error") {
        return;
    }

    if (operator !== "" && !isNewNumber) {
        calculateResult();
    }

    firstNumber = display.value;
    operator = selectedOperator;

    previousDisplay.textContent = firstNumber + " " + selectedOperator;
    isNewNumber = true;
}

function calculateResult() {
    if (operator === "" || isNewNumber || display.value === "Error") {
        return;
    }

    let secondNumber = Number(display.value);
    let num1 = Number(firstNumber);
    let result;

    switch (operator) {
        case "+":
            result = num1 + secondNumber;
            break;

        case "-":
            result = num1 - secondNumber;
            break;

        case "*":
            result = num1 * secondNumber;
            break;

        case "/":
            result = secondNumber === 0 ? "Error" : num1 / secondNumber;
            break;
    }

    if (typeof result === "number") {
        result = Number(result.toPrecision(12));
    }

    previousDisplay.textContent = firstNumber + " " + operator + " " + secondNumber + " =";
    display.value = String(result);

    firstNumber = "";
    operator = "";
    isNewNumber = true;
}

function clearDisplay() {
    display.value = "0";
    previousDisplay.textContent = "";

    firstNumber = "";
    operator = "";
    isNewNumber = false;
}

function deleteNumber() {
    if (isNewNumber || display.value === "Error") {
        display.value = "0";
        isNewNumber = false;
        return;
    }

    display.value = display.value.slice(0, -1);

    if (display.value === "" || display.value === "-") {
        display.value = "0";
    }
}

function calculatePercentage() {
    if (display.value === "Error") {
        return;
    }

    display.value = String(Number(display.value) / 100);
    isNewNumber = false;
}

function changeSign() {
    if (display.value === "Error" || display.value === "0") {
        return;
    }

    display.value = String(Number(display.value) * -1);
}
