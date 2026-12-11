function Students() {
    const students = [
        { id: 101, name: "Rohit", course: "React" },
        { id: 102, name: "Amit", course: "Python" },
        { id: 103, name: "Sneha", course: "JavaScript" }
    ];

    return (
        <div className="page">
            <h1>Students List</h1>

            {students.map((student) => (
                <div className="student-card" key={student.id}>
                    <h3>{student.name}</h3>
                    <p>Student ID: {student.id}</p>
                    <p>Course: {student.course}</p>
                </div>
            ))}
        </div>
    );
}

export default Students;