function Footer({ companyName, year }) {
  return (
    <footer className="footer">
      <p>
        © {year} {companyName}. All rights reserved.
      </p>
    </footer>
  );
}

export default Footer;
