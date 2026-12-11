import { Link } from "react-router-dom";

function NotFound() {
    return (
        <div className="page">
            <h1>404 - Page Not Found</h1>

            <p>The page you are looking for doesn't exist.</p>

            <Link to="/">Go Back Home</Link>
        </div>
    );
}

export default NotFound;