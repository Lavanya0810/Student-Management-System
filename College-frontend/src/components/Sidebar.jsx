import { NavLink } from 'react-router-dom';

function Sidebar() {
    return (
        <aside className="sidebar">
            <h2>College Admin</h2>

            <p className="menu-title">MAIN MENU</p>

            <NavLink to="/" end>
                Dashboard
            </NavLink>

            <NavLink to="/students">
                Students
            </NavLink>

            <div className="sidebar-bottom">
                Student Management System
            </div>
        </aside>
    );
}

export default Sidebar;