import { Link } from 'react-router-dom'
function Dashboard() {
    return (
        <div className="content-page">
            <div className="content-card">
                <h1>Welcome to Dashboard</h1>
                <p>
                    Manage your student information here.
                </p>
                <Link
                    to="/students"
                    className="primary-btn"
                >
                    Manage Students
                </Link>
            </div>
        </div>
    )
}
export default Dashboard