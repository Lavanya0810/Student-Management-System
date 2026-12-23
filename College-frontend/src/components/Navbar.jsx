import { Link, useNavigate } from 'react-router-dom' 
import API, {getCsrfToken} from '../services/api'
function Navbar() {
    const navigate = useNavigate()
    const handleLogout = async () => {
        try {
            await getCsrfToken()
            await API.post('auth/logout/')
            alert('Logout successful')
            navigate('/login')
        } catch (error) {
            alert(
                error.response?.data?.error ||
                'Logout failed'
            )
        }
    }
    return (
        <nav className="navbar">
            <h2 className="logo">CollegeMS</h2>
            <div className="nav-links">
                <Link to="/">Home</Link>
                <Link to="/about">About</Link>
                <Link to="/contact">Contact</Link>
                <Link to="/register">Register</Link>
                <Link to="/login">Login</Link>
                <Link to="/dashboard">Dashboard</Link>
                <Link to="/students">Students</Link>
                <button
                    className="logout-btn"
                    onClick={handleLogout}
                >
                    Logout
                </button>
            </div>
        </nav>
    )
}
export default Navbar