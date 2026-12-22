
let tasks = [];

function addTask() {
    let task = document.getElementById("taskInput").value;

    if (task.trim() === "") {
        alert("Please enter a task");
        return;
    }

    tasks.push(task);

    document.getElementById("taskInput").value = "";

    displayTasks();
}

function displayTasks() {
    let list = document.getElementById("taskList");
    list.innerHTML = "";

    tasks.forEach(function(task, index) {
        let li = document.createElement("li");

        li.textContent = task;

        let btn = document.createElement("button");
        btn.textContent = "Delete";

        btn.onclick = function() {
            tasks.splice(index, 1);
            displayTasks();
        };

        li.appendChild(btn);
        list.appendChild(li);
    });
}

function clearTasks() {
    tasks = [];
    displayTasks();
}


let marks = [];

function addMarks() {
    let mark = document.getElementById("marksInput").value;

    if (mark === "" || Number(mark) < 0 || Number(mark) > 100) {
        alert("Enter marks between 0 and 100");
        return;
    }

    marks.push(Number(mark));

    document.getElementById("marksInput").value = "";
    document.getElementById("marksResult").innerHTML = "";
}

function calculateMarks() {
    if (marks.length === 0) {
        alert("Please add marks first");
        return;
    }

    let total = marks.reduce(function(sum, value) {
        return sum + value;
    }, 0);

    let average = total / marks.length;
    let highest = Math.max(...marks);
    let lowest = Math.min(...marks);

    document.getElementById("marksResult").innerHTML =
        "Total Marks: " + total + "<br>" +
        "Average Marks: " + average.toFixed(2) + "<br>" +
        "Highest Mark: " + highest + "<br>" +
        "Lowest Mark: " + lowest;
}

function resetMarks() {
    marks = [];

    document.getElementById("marksInput").value = "";
    document.getElementById("marksResult").innerHTML = "";
}


let cars = ["Audi", "BMW", "Toyota", "Honda", "Hyundai"];

function searchArray() {
    let value = document.getElementById("searchInput").value.trim();

    let result = document.getElementById("searchResult");

    if (value === "") {
        result.textContent = "Please enter a name";
        return;
    }

    let found = cars.find(function(car) {
        return car.toLowerCase() === value.toLowerCase();
    });

    if (found) {
        result.innerHTML = '<span class="found">' + found + '</span>';
    } else {
        result.textContent = "No matches found";
    }
}


let numbers = [];

function addNumber() {
    let value = document.getElementById("numberInput").value;
    let error = document.getElementById("numberError");

    if (value === "" || !Number.isInteger(Number(value))) {
        error.textContent = "Please enter a valid whole number.";
        return;
    }

    numbers.push(Number(value));

    document.getElementById("numberInput").value = "";
    error.textContent = "";

    displayNumbers();
}

function displayNumbers() {
    document.getElementById("originalArray").textContent = numbers.join(", ");
}

function showEven() {
    let even = numbers.filter(function(num) {
        return num % 2 === 0;
    });

    document.getElementById("evenArray").textContent = even.join(", ");
}

function showOdd() {
    let odd = numbers.filter(function(num) {
        return num % 2 !== 0;
    });

    document.getElementById("oddArray").textContent = odd.join(", ");
}

function clearNumbers() {
    numbers = [];

    document.getElementById("numberInput").value = "";
    document.getElementById("numberError").textContent = "";
    document.getElementById("originalArray").textContent = "";
    document.getElementById("evenArray").textContent = "";
    document.getElementById("oddArray").textContent = "";
}


let names = [];

function addName() {
    let name = document.getElementById("nameInput").value.trim();

    if (name === "") {
        alert("Please enter a name");
        return;
    }

    names.push(name);

    document.getElementById("nameInput").value = "";

    displayNames();
}

function displayNames() {
    document.getElementById("nameList").textContent = names.join(", ");
}

function sortNames() {
    names.sort(function(a, b) {
        return a.localeCompare(b);
    });

    displayNames();
}

function resetNames() {
    names = [];

    document.getElementById("nameInput").value = "";
    displayNames();
}
