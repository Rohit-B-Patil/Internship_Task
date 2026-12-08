function Home({ student }) {
  return (
    <main className="home" id="home">
      <h1>Welcome to Student Portal</h1>

      <p>Here are your student details:</p>

      <div className="student-card">
        <h2>{student.name}</h2>
        <p>Course: {student.course}</p>
        <p>Experience: {student.experience}</p>
      </div>
    </main>
  );
}

export default Home;
