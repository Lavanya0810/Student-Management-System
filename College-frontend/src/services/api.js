import axios from 'axios'
const API = axios.create({ 
    baseURL: 'http://localhost:8000/api/',
    withCredentials: true,
    xsrfCookieName: 'csrftoken',
    xsrfHeaderName: 'X-CSRFToken',
    withXSRFToken: true 
})

export async function getCsrfToken() { 
    await API.get('auth/csrf/') 
}
export default API