
const num1Elmt = document.getElementById("num1");
const num2Elmt = document.getElementById("num2");
const resultElmt = document.getElementById("result");

const calculator = {
    n1: 0,
    n2: 0,

    addition: function() {
        return this.n1 + this.n2;
    },

    subtraction: function() {
        return this.n1 - this.n2;
    },

    multiplication: function() {
        return this.n1 * this.n2;
    },

    division: function() {
        if (this.n2 === 0) {
            return "Cannot divide by zero";
        }

        return this.n1 / this.n2;
    }
};

function getNumbers() {
    if (num1Elmt.value === "" || num2Elmt.value === "") {
        resultElmt.textContent = "Please enter both numbers";
        return false;
    }

    calculator.n1 = Number(num1Elmt.value);
    calculator.n2 = Number(num2Elmt.value);

    return true;
}

document.getElementById("add").addEventListener("click", function() {
    if (getNumbers()) {
        resultElmt.textContent = calculator.addition();
    }
});

document.getElementById("sub").addEventListener("click", function() {
    if (getNumbers()) {
        resultElmt.textContent = calculator.subtraction();
    }
});

document.getElementById("mul").addEventListener("click", function() {
    if (getNumbers()) {
        resultElmt.textContent = calculator.multiplication();
    }
});

document.getElementById("div").addEventListener("click", function() {
    if (getNumbers()) {
        resultElmt.textContent = calculator.division();
    }
});

document.getElementById("clear").addEventListener("click", function() {
    num1Elmt.value = "";
    num2Elmt.value = "";
    resultElmt.textContent = "0";
});
