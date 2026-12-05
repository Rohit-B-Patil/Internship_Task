
// Initial student data
let students = [
    {
        id: 1,
        name: "Tony",
        email: "tony@example.com",
        course: "Python"
    },
    {
        id: 2,
        name: "Jarvis",
        email: "jarvis@example.com",
        course: "React"
    },
    {
        id: 3,
        name: "Bruce",
        email: "bruce@example.com",
        course: "Java"
    }
];

// Selecting HTML elements
const studentForm = document.getElementById("studentForm");
const studentList = document.getElementById("studentList");
const searchInput = document.getElementById("searchInput");
const filterCourse = document.getElementById("filterCourse");
const studentCount = document.getElementById("studentCount");
const loadUsers = document.getElementById("loadUsers");
const apiStatus = document.getElementById("apiStatus");

// Display students on the webpage
function displayStudents() {

    const searchText = searchInput.value.toLowerCase().trim();
    const selectedCourse = filterCourse.value;

    // Search and filter students
    const filteredStudents = students.filter(student => {

        const matchesSearch =
            student.name.toLowerCase().includes(searchText) ||
            student.email.toLowerCase().includes(searchText);

        const matchesCourse =
            selectedCourse === "All" ||
            student.course === selectedCourse;

        return matchesSearch && matchesCourse;
    });

    // Clear previous records
    studentList.replaceChildren();

    // Update student count
    studentCount.textContent =
        `Showing ${filteredStudents.length} of ${students.length} students`;

    // Display message when no students are found
    if (filteredStudents.length === 0) {
        studentList.textContent = "No students found.";
        return;
    }

    // Create student cards dynamically
    filteredStudents.forEach(student => {

        const card = document.createElement("div");
        card.className = "student-item";

        const info = document.createElement("div");
        info.className = "student-info";

        const name = document.createElement("h3");
        name.textContent = student.name;

        const email = document.createElement("p");
        email.textContent = student.email;

        const course = document.createElement("p");
        course.textContent = `Course: ${student.course}`;

        const deleteButton = document.createElement("button");
        deleteButton.textContent = "Delete";
        deleteButton.className = "delete-btn";

        // Delete student when button is clicked
        deleteButton.addEventListener("click", () => {
            students = students.filter(
                item => item.id !== student.id
            );

            displayStudents();
        });

        info.append(name, email, course);
        card.append(info, deleteButton);

        studentList.appendChild(card);
    });
}

// Form submission event
studentForm.addEventListener("submit", function(event) {

    // Prevent page refresh
    event.preventDefault();

    const name = document.getElementById("name").value.trim();
    const email = document.getElementById("email").value.trim();
    const course = document.getElementById("course").value;

    // Create new student object
    const newStudent = {
        id: Date.now(),
        name: name,
        email: email,
        course: course
    };

    // Add student to array
    students.push(newStudent);

    // Reset form
    studentForm.reset();

    // Refresh student list
    displayStudents();

    console.log("Student added:", newStudent);
});

// Search event
searchInput.addEventListener("input", displayStudents);

// Course filter event
filterCourse.addEventListener("change", displayStudents);

// Fetch users from external API
async function fetchUsers() {

    try {

        apiStatus.textContent = "Loading users...";
        loadUsers.disabled = true;

        const response = await fetch(
            "https://jsonplaceholder.typicode.com/users"
        );

        // Check HTTP response status
        if (!response.ok) {
            throw new Error("Failed to fetch users");
        }

        // Convert JSON response into JavaScript data
        const users = await response.json();

        // Convert API users into our student format
        const apiStudents = users.map(user => ({
            id: `api-${user.id}`,
            name: user.name,
            email: user.email,
            course: "API User"
        }));

        // Add API data to our existing array
        students = [
            ...students.filter(student =>
                !String(student.id).startsWith("api-")
            ),
            ...apiStudents
        ];

        displayStudents();

        apiStatus.textContent =
            `Successfully loaded ${apiStudents.length} users from API.`;

    } catch (error) {

        apiStatus.textContent = `Error: ${error.message}`;

    } finally {

        loadUsers.disabled = false;

    }
}

// Button click event for API
loadUsers.addEventListener("click", fetchUsers);

// Display initial student records
displayStudents();
