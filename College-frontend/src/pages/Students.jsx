import { useEffect, useState } from 'react';
import API from '../services/api';
import StudentForm from '../components/StudentForm';
import StudentTable from '../components/StudentTable';

function Students() {
    const [students, setStudents] = useState([]);
    const [editingStudent, setEditingStudent] = useState(null);
    const [showForm, setShowForm] = useState(false);
    const [search, setSearch] = useState('');
    const [message, setMessage] = useState('');
    const [error, setError] = useState('');
    const [loading, setLoading] = useState(false);

    function loadStudents() {
        setLoading(true);
        setError('');

        API.get('students/')
            .then(response => {
                const data = response.data;
                setStudents(Array.isArray(data) ? data : data.results || []);
            })
            .catch(() => {
                setError('Unable to fetch students.');
            })
            .finally(() => {
                setLoading(false);
            });
    }

    useEffect(() => {
        loadStudents();
    }, []);

    function saveStudent(data) {
        setMessage('');
        setError('');

        const request = editingStudent
            ? API.patch(`students/update/${editingStudent.id}/`, data)
            : API.post('students/create/', data);

        request
            .then(() => {
                setMessage(
                    editingStudent
                        ? 'Student updated successfully!'
                        : 'Student added successfully!'
                );

                setShowForm(false);
                setEditingStudent(null);
                loadStudents();
            })
            .catch(error => {
                setError(
                    JSON.stringify(error.response?.data || 'Unable to save student.')
                );
            });
    }

    function editStudent(student) {
        setEditingStudent(student);
        setShowForm(true);
        setMessage('');
        setError('');
    }

    function deleteStudent(id) {
        const confirmDelete = window.confirm(
            'Are you sure you want to delete this student?'
        );

        if (!confirmDelete) return;

        API.delete(`students/${id}/delete/`)
            .then(() => {
                setMessage('Student deleted successfully!');
                loadStudents();
            })
            .catch(() => {
                setError('Unable to delete student.');
            });
    }

    const filteredStudents = students.filter(student =>
        student.name.toLowerCase().includes(search.toLowerCase()) ||
        student.email.toLowerCase().includes(search.toLowerCase())
    );

    function openAddForm() {
        setEditingStudent(null);
        setShowForm(true);
        setMessage('');
        setError('');
    }

    return (
        <div>
            <div className="page-heading">
                <div>
                    <h2>Students</h2>
                    <p className="muted">Manage all student records here.</p>
                </div>

                <button className="primary-btn" onClick={openAddForm}>
                    + Add Student
                </button>
            </div>

            {message && <p className="success">{message}</p>}
            {error && <p className="error">{error}</p>}

            {showForm && (
                <StudentForm
                    initialData={editingStudent}
                    onSave={saveStudent}
                    onCancel={() => {
                        setShowForm(false);
                        setEditingStudent(null);
                    }}
                />
            )}

            <div className="search-box">
                <input
                    type="text"
                    placeholder="Search by name or email..."
                    value={search}
                    onChange={event => setSearch(event.target.value)}
                />
            </div>

            {loading ? (
                <p>Loading students...</p>
            ) : (
                <StudentTable
                    students={filteredStudents}
                    onEdit={editStudent}
                    onDelete={deleteStudent}
                />
            )}
        </div>
    );
}

export default Students;