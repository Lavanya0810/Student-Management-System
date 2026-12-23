import { Link } from 'react-router-dom'
function Home() {
    return (
        <div>
            <section className="hero">
                <div className="hero-content">
                    <h1>
                        Student Management
                        <span> System</span>
                    </h1>
                    <p>
                        A simple and smart way to manage
                        student information and records.
                    </p>
                    <div className="hero-buttons">
                        <Link
                            to="/register"
                            className="primary-btn"
                        >
                            Get Started
                        </Link>
                        <Link
                            to="/about"
                            className="secondary-btn"
                        >
                            Learn More
                        </Link>
                    </div>
                </div>
            </section>
            <section className="features">
                <h2>Our Features</h2>
                <div className="feature-container">
                    <div className="feature-card">
                        <h3>Easy Registration</h3>
                        <p>Create your account easily.</p>
                    </div>
                    <div className="feature-card">
                        <h3>Secure Login</h3>
                        <p>Login using your account.</p>
                    </div>
                    <div className="feature-card">
                        <h3>Student Management</h3>
                        <p>Manage student records easily.</p>
                    </div>
                </div>
            </section>
        </div>
    )
}
export default Home