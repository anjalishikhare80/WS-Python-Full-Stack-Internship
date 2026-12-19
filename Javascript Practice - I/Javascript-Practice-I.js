
// Exercise 4: Print Even Numbers
function printEvenNumbers() {
    for (let number = 2; number <= 20; number += 2) {
        console.log(number);
    }
}

// Exercise 5: Sum of Digits
function sumOfDigits() {
    let number = Number(prompt("Enter a number:"));
    let sum = 0;
    let digits = [];

    do {
        let digit = number % 10;
        sum += digit;
        digits.unshift(digit);
        number = Math.floor(number / 10);
    } while (number > 0);

    console.log(digits.join("+"));
    console.log("Sum of digits:", sum);
}

// Exercise 6: FizzBuzz Problem
function fizzBuzzProblem() {
    for (let number = 1; number <= 50; number++) {
        if (number % 3 === 0 && number % 5 === 0) {
            console.log("FizzBuzz");
        } else if (number % 3 === 0) {
            console.log("Fizz");
        } else if (number % 5 === 0) {
            console.log("Buzz");
        } else {
            console.log(number);
        }
    }
}

// Exercise 7: Prime Number Checker
function checkPrimeNumber() {
    let number = Number(prompt("Enter a number:"));
    let isPrime = number > 1;

    for (let i = 2; i < number; i++) {
        if (number % i === 0) {
            isPrime = false;
            break;
        }
    }

    if (isPrime) {
        console.log(number + " is a prime number.");
    } else {
        console.log(number + " is not a prime number.");
    }
}

// Exercise 8: Star Pattern
function printStarPattern() {
    for (let row = 1; row <= 5; row++) {
        let pattern = "";

        for (let star = 1; star <= row; star++) {
            pattern += "*";
        }

        console.log(pattern);
    }
}

// Exercise 9: Find the Largest of Three Numbers
function findLargestNumber() {
    let first = Number(prompt("Enter first number:"));
    let second = Number(prompt("Enter second number:"));
    let third = Number(prompt("Enter third number:"));

    let largest = first;

    if (second > largest) {
        largest = second;
    }

    if (third > largest) {
        largest = third;
    }

    console.log("The largest number is " + largest + ".");
}

// Exercise 10: Palindrome Checker
function checkPalindrome() {
    let word = prompt("Enter a string:");
    let reversed = word.split("").reverse().join("");

    if (word.toLowerCase() === reversed.toLowerCase()) {
        console.log(word + " is a palindrome.");
    } else {
        console.log(word + " is not a palindrome.");
    }
}

