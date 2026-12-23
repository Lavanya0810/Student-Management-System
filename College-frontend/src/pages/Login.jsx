import { useState } from 'react' 
import { Link, useNavigate } from
    'react-router-dom'
import API, { getCsrfToken } from '../services/api'
function Login() {
    const navigate = useNavigate()
    const [formData, setFormData] = useState({
        username: '',
        password: ''
    })
    const handleChange = (e) => {
        setFormData({
            ...formData,
            [e.target.name]: e.target.value
        })
    }
    const handleSubmit = async (e) => {
        e.preventDefault()
        try {
            await getCsrfToken()
            const response = await API.post(
                'auth/login/',
                formData
            )
            alert(response.data.message)
            navigate('/dashboard')
        } catch (error) {
            alert(
                error.response?.data?.error ||
                'Login failed'
            )
        }
    }
    return (
        <div className="auth-page">
            <form
                className="auth-card"
                onSubmit={handleSubmit}
            >
                <h1>Welcome Back</h1>
                <p>Login to your account</p>
                <input
                    type="text"
                    name="username"
                    placeholder="Enter username"
                    value={formData.username}
                    onChange={handleChange}
                    required
                />
                <input
                    type="password"
                    name="password"
                    placeholder="Enter password"
                    value={formData.password}
                    onChange={handleChange}
                    required
                />
                <button type="submit">
                    Login
                </button>
                <p>
                    Don't have an account?
                    <Link to="/register"> Register</Link>
                </p>
            </form>
        </div>
    )
}
export default Login