import Header from "./components/Header";
import Footer from "./components/Footer";
import Home from "./pages/Home";
import "./App.css";

function App() {
  const student = {
    name: "Rohit",
    course: "React.js",
    experience: "Fresher",
  };

  return (
    <>
      <Header appName="My Student Portal" tagline="Learn. Practice. Grow." />

      <Home student={student} />

      <Footer companyName="Student Portal" year={2026} />
    </>
  );
}

export default App;
