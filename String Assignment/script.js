
const inputParaElmt = document.getElementById("inputPara");
const resultElmt = document.getElementById("result");

function toCapitalize() {
    const str = inputParaElmt.value;
    resultElmt.textContent = str.toUpperCase();
}

function toSmallCase() {
    const str = inputParaElmt.value;
    resultElmt.textContent = str.toLowerCase();
}

function titleCase() {
    const str = inputParaElmt.value;

    const result = str.toLowerCase().replace(/\b\w/g, function(char) {
        return char.toUpperCase();
    });

    resultElmt.textContent = result;
}

function countSpaces() {
    const str = inputParaElmt.value;
    const count = (str.match(/ /g) || []).length;

    resultElmt.textContent = "Total Spaces: " + count;
}

function replaceSpaces() {
    const str = inputParaElmt.value;
    resultElmt.textContent = str.replace(/ /g, "-");
}

function countLines() {
    const str = inputParaElmt.value;

    if (str === "") {
        resultElmt.textContent = "Total Lines: 0";
    } else {
        const count = str.split(/\r\n|\r|\n/).length;
        resultElmt.textContent = "Total Lines: " + count;
    }
}

function countVowels() {
    const str = inputParaElmt.value;
    const count = (str.match(/[aeiou]/gi) || []).length;

    resultElmt.textContent = "Total Vowels: " + count;
}

function countConsonants() {
    const str = inputParaElmt.value;
    const count = (str.match(/[bcdfghjklmnpqrstvwxyz]/gi) || []).length;

    resultElmt.textContent = "Total Consonants: " + count;
}

function reverseString() {
    const str = inputParaElmt.value;
    const result = str.split("").reverse().join("");

    resultElmt.textContent = result;
}

function checkPalindrome() {
    const str = inputParaElmt.value;
    const cleanStr = str.toLowerCase().replace(/[^a-z0-9]/g, "");
    const reverseStr = cleanStr.split("").reverse().join("");

    if (cleanStr === "") {
        resultElmt.textContent = "Please enter some text.";
    } else if (cleanStr === reverseStr) {
        resultElmt.textContent = "It is a Palindrome.";
    } else {
        resultElmt.textContent = "It is not a Palindrome.";
    }
}

function sortString() {
    const str = inputParaElmt.value;

    if (str.trim() === "") {
        resultElmt.textContent = "Please enter some text.";
        return;
    }

    const words = str.trim().split(/\s+/);
    words.sort();

    resultElmt.textContent = words.join(" ");
}

function extractFirstWord() {
    const str = inputParaElmt.value;

    if (str.trim() === "") {
        resultElmt.textContent = "No word found.";
        return;
    }

    const words = str.trim().split(/\s+/);

    resultElmt.textContent = words[0];
}

function reverseSentence() {
    const str = inputParaElmt.value;

    if (str.trim() === "") {
        resultElmt.textContent = "Please enter some text.";
        return;
    }

    const words = str.trim().split(/\s+/);
    const result = words.reverse().join(" ");

    resultElmt.textContent = result;
}
