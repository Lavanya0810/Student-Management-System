import { useEffect, useState } from 'react';

function StudentForm({ initialData, onSave, onCancel }) {
    const [formData, setFormData] = useState({
        name: '',
        age: '',
        email: '',
        gender: 'M',
        course: 'PYFS'
    });

    useEffect(() => {
        if (initialData) {
            setFormData({
                name: initialData.name || '',
                age: initialData.age || '',
                email: initialData.email || '',
                gender: initialData.gender || 'M',
                course: initialData.course || 'PYFS'
            });
        }
    }, [initialData]);

    function handleChange(event) {
        const { name, value } = event.target;

        setFormData({
            ...formData,
            [name]: value
        });
    }

    function handleSubmit(event) {
        event.preventDefault();
        onSave({
            ...formData,
            age: Number(formData.age)
        });
    }

    return (
        <form className="student-form" onSubmit={handleSubmit}>
            <h3>{initialData ? 'Edit Student' : 'Add New Student'}</h3>

            <label>Student Name</label>
            <input
                name="name"
                value={formData.name}
                onChange={handleChange}
                required
            />

            <label>Age</label>
            <input
                type="number"
                name="age"
                value={formData.age}
                onChange={handleChange}
                required
            />

            <label>Email</label>
            <input
                type="email"
                name="email"
                value={formData.email}
                onChange={handleChange}
                required
            />

            <label>Gender</label>
            <select
                name="gender"
                value={formData.gender}
                onChange={handleChange}
            >
                <option value="M">Male</option>
                <option value="F">Female</option>
                <option value="O">Other</option>
            </select>

            <label>Course</label>
            <select
                name="course"
                value={formData.course}
                onChange={handleChange}
            >
                <option value="PYFS">Python Full Stack</option>
                <option value="JFS">Java Full Stack</option>
                <option value="MERN">MERN Stack</option>
            </select>

            <div className="form-actions">
                <button type="submit" className="primary-btn">
                    {initialData ? 'Update Student' : 'Save Student'}
                </button>

                <button type="button" className="cancel-btn" onClick={onCancel}>
                    Cancel
                </button>
            </div>
        </form>
    );
}

export default StudentForm;