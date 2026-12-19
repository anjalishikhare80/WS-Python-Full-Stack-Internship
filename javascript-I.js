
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

// Exercise 11: Count Vowels and Consonants
function countVowelsAndConsonants() {
    let sentence = prompt("Enter a string:");
    let vowels = 0;
    let consonants = 0;

    for (let i = 0; i < sentence.length; i++) {
        let character = sentence[i].toLowerCase();

        if (character >= "a" && character <= "z") {
            if ("aeiou".includes(character)) {
                vowels++;
            } else {
                consonants++;
            }
        }
    }

    console.log("Vowels:", vowels);
    console.log("Consonants:", consonants);
}

// Exercise 12: Reverse a Number
function reverseNumber() {
    let number = Number(prompt("Enter a number:"));
    let reversed = 0;

    while (number > 0) {
        let digit = number % 10;
        reversed = reversed * 10 + digit;
        number = Math.floor(number / 10);
    }

    console.log("Reversed number:", reversed);
}

// Exercise 13: Sum of Odd and Even Numbers
function sumOddAndEvenNumbers() {
    let evenSum = 0;
    let oddSum = 0;

    for (let number = 1; number <= 100; number++) {
        if (number % 2 === 0) {
            evenSum += number;
        } else {
            oddSum += number;
        }
    }

    console.log("Sum of even numbers:", evenSum);
    console.log("Sum of odd numbers:", oddSum);
}

// Exercise 14: Factorial Using While Loop
function calculateFactorial() {
    let number = Number(prompt("Enter a number:"));
    let original = number;
    let factorial = 1;
    let series = [];

    while (number > 0) {
        factorial *= number;
        series.push(number);
        number--;
    }

    console.log("Factorial of " + original + ":", factorial);
    console.log(series.join(" * "));
}

// Exercise 15: Average of N Numbers
function calculateAverage() {
    let count = Number(prompt("How many numbers?"));
    let sum = 0;

    for (let i = 1; i <= count; i++) {
        let number = Number(prompt("Enter number " + i + ":"));
        sum += number;
    }

    let average = count > 0 ? sum / count : 0;

    console.log("Sum:", sum);
    console.log("Average:", average);
}

// Exercise 16: Leap Year Checker
function checkLeapYear() {
    let year = Number(prompt("Enter a year:"));

    if (year % 400 === 0 || (year % 4 === 0 && year % 100 !== 0)) {
        console.log(year + " is a leap year.");
    } else {
        console.log(year + " is not a leap year.");
    }
}

// Exercise 17: Find Divisors of a Number
function findDivisors() {
    let number = Number(prompt("Enter a number:"));
    let divisors = [];

    for (let i = 1; i <= number; i++) {
        if (number % i === 0) {
            divisors.push(i);
        }
    }

    console.log("Divisors of " + number + ":", divisors.join(", "));
}

// Exercise 18: Fibonacci Sequence
function generateFibonacciSequence() {
    let terms = Number(prompt("How many terms?"));
    let first = 0;
    let second = 1;
    let sequence = [];

    for (let i = 1; i <= terms; i++) {
        sequence.push(first);

        let next = first + second;
        first = second;
        second = next;
    }

    console.log("Fibonacci sequence:", sequence.join(", "));
}

// Exercise 19: Armstrong Number Checker
function checkArmstrongNumber() {
    let number = Number(prompt("Enter a number:"));
    let digits = String(number).split("");
    let power = digits.length;
    let sum = 0;

    for (let i = 0; i < digits.length; i++) {
        sum += Number(digits[i]) ** power;
    }

    if (sum === number) {
        console.log(number + " is an Armstrong number.");
    } else {
        console.log(number + " is not an Armstrong number.");
    }
}

// Exercise 20: Number Pyramid
function generateNumberPyramid() {
    let rows = 5;

    for (let row = 1; row <= rows; row++) {
        let line = "";

        for (let space = 1; space <= rows - row; space++) {
            line += " ";
        }

        for (let number = 1; number <= row; number++) {
            line += number;
        }

        for (let number = row - 1; number >= 1; number--) {
            line += number;
        }

        console.log(line);
    }
}

// Select an Exercise
let choice = Number(prompt("Enter Exercise Number (4 to 20):"));

switch (choice) {
    case 4:
        printEvenNumbers();
        break;
    case 5:
        sumOfDigits();
        break;
    case 6:
        fizzBuzzProblem();
        break;
    case 7:
        checkPrimeNumber();
        break;
    case 8:
        printStarPattern();
        break;
    case 9:
        findLargestNumber();
        break;
    case 10:
        checkPalindrome();
        break;
    case 11:
        countVowelsAndConsonants();
        break;
    case 12:
        reverseNumber();
        break;
    case 13:
        sumOddAndEvenNumbers();
        break;
    case 14:
        calculateFactorial();
        break;
    case 15:
        calculateAverage();
        break;
    case 16:
        checkLeapYear();
        break;
    case 17:
        findDivisors();
        break;
    case 18:
        generateFibonacciSequence();
        break;
    case 19:
        checkArmstrongNumber();
        break;
    case 20:
        generateNumberPyramid();
        break;
    default:
        console.log("Please enter a valid exercise number.");
}
