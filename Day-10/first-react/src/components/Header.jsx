function Header({ appName, tagline }) {
  return (
    <header className="header">
      <h2>{appName}</h2>
      <p>{tagline}</p>

      <nav>
        <a href="#home">Home</a>
        <a href="#about">About</a>
        <a href="#contact">Contact</a>
      </nav>
    </header>
  );
}

export default Header;
