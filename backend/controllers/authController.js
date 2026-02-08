const jwt = require('jsonwebtoken');
const db = require('../config/db');

// --- LOGIN ---
exports.login = async (req, res) => {
    const { username, password } = req.body;
    try {
        const [users] = await db.query('SELECT * FROM users WHERE username = ?', [username]);
        
        if (users.length === 0) return res.status(404).json({ message: 'ไม่พบผู้ใช้งานนี้' });

        const user = users[0];
        // Note: Production should use bcrypt.compare
        if (password !== user.password) return res.status(401).json({ message: 'รหัสผ่านไม่ถูกต้อง' });

        const token = jwt.sign(
            { id: user.id, role: user.role, name: user.name },
            process.env.JWT_SECRET || 'secret',
            { expiresIn: '4h' }
        );

        res.json({
            status: 'success',
            message: 'Login successful',
            token,
            user: { id: user.id, name: user.name, role: user.role, department: user.department, status: user.status }
        });
    } catch (err) {
        console.error(err);
        res.status(500).json({ message: 'Database Error' });
    }
};

// --- REGISTER ---
exports.register = async (req, res) => {
    const { username, password, name, department, role } = req.body;

    // Validate Input
    if (!username || !password || !name) {
        return res.status(400).json({ message: 'กรุณากรอกข้อมูลให้ครบถ้วน' });
    }

    try {
        // 1. Check if user exists
        const [existing] = await db.query('SELECT id FROM users WHERE username = ?', [username]);
        if (existing.length > 0) {
            return res.status(400).json({ message: 'ชื่อผู้ใช้นี้มีอยู่ในระบบแล้ว' });
        }

        // 2. Insert new user (Default role: user if not specified)
        // Note: Password saved as plain text for demo. Use bcrypt.hash() in production.
        const userRole = role || 'user';
        const userDept = department || 'ทั่วไป';

        await db.query(
            'INSERT INTO users (username, password, name, role, department, status) VALUES (?, ?, ?, ?, ?, ?)',
            [username, password, name, userRole, userDept, 'pending']
        );

        res.status(201).json({ status: 'success', message: 'ลงทะเบียนสำเร็จ' });

    } catch (err) {
        console.error("Register Error:", err);
        res.status(500).json({ message: 'เกิดข้อผิดพลาดในการบันทึกข้อมูล' });
    }
};