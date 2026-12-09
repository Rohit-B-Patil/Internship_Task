
import { useState } from "react";

function StudentForm() {


    const [formData, setFormData] = useState({
        name: "",
        email: "",
        course: ""
    });

    const [errors, setErrors] = useState({});

    const [student, setStudent] = useState(null);

  
    function handleChange(e) {
        const { name, value } = e.target;

        setFormData({
            ...formData,
            [name]: value
        });
    }


    function validateForm() {
        const newErrors = {};

        if (!formData.name.trim()) {
            newErrors.name = "Name is required";
        }

        if (!formData.email.trim()) {
            newErrors.email = "Email is required";
        } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(formData.email)) {
            newErrors.email = "Enter a valid email";
        }

        if (!formData.course) {
            newErrors.course = "Please select a course";
        }

        setErrors(newErrors);

        return Object.keys(newErrors).length === 0;
    }

    function handleSubmit(e) {
        e.preventDefault();

        if (validateForm()) {
            setStudent(formData);

            setFormData({
                name: "",
                email: "",
                course: ""
            });

            setErrors({});
        }
    }

    return (
        <div className="container">

            <h1>Student Registration</h1>

            <form onSubmit={handleSubmit}>

                <div className="form-group">
                    <label>Student Name</label>

                    <input
                        type="text"
                        name="name"
                        placeholder="Enter your name"
                        value={formData.name}
                        onChange={handleChange}
                    />

                    {errors.name && <p className="error">{errors.name}</p>}
                </div>

                <div className="form-group">
                    <label>Email Address</label>

                    <input
                        type="text"
                        name="email"
                        placeholder="Enter your email"
                        value={formData.email}
                        onChange={handleChange}
                    />

                    {errors.email && <p className="error">{errors.email}</p>}
                </div>

                <div className="form-group">
                    <label>Select Course</label>

                    <select
                        name="course"
                        value={formData.course}
                        onChange={handleChange}
                    >
                        <option value="">Select Course</option>
                        <option value="React">React</option>
                        <option value="Python">Python</option>
                        <option value="JavaScript">JavaScript</option>
                    </select>

                    {errors.course && <p className="error">{errors.course}</p>}
                </div>

                <button type="submit">Register Student</button>

            </form>

            {student && (
                <div className="student-details">
                    <h2>Registration Successful!</h2>

                    <p><strong>Name:</strong> {student.name}</p>
                    <p><strong>Email:</strong> {student.email}</p>
                    <p><strong>Course:</strong> {student.course}</p>
                </div>
            )}

        </div>
    );
}

export default StudentForm;
