let student = {
    name: "Rohit",
    age: 25,
    course: "Python Full Stack",
    marks: 85
};

console.log(student);

// Access object properties
// Dot notation
console.log(student.name);

// Bracket notation
console.log(student["age"]);

// Add a new property
student.city = "Kolhapur";
console.log(student);

// Update an existing property
student.age = 26;
console.log(student.age); // 26

// Loop through object properties
let studentObj = {
    name: "Rohit",
    age: 25,
    course: "Python"
};

for (let key in studentObj) {
    console.log(key + ":", studentObj[key]);
}