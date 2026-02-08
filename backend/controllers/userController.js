const db = require('../config/db');

exports.getAllUsers = async (req, res) => {
    try {
        const [users] = await db.query('SELECT id, username, name, role, department, status FROM users');
        const [evaluations] = await db.query('SELECT user_id, indicator_id, self_score, evaluator_score, evidence_path FROM evaluations');
        
        const usersWithScores = users.map(user => {
            const selfScore = {};
            const evaluatorScore = {};
            const evidence = {}; // เก็บ path ไฟล์หลักฐาน
            
            const userEvals = evaluations.filter(e => e.user_id === user.id);
            userEvals.forEach(e => { 
                if (e.self_score) selfScore[e.indicator_id] = e.self_score; 
                if (e.evaluator_score) evaluatorScore[e.indicator_id] = e.evaluator_score;
                if (e.evidence_path) evidence[e.indicator_id] = e.evidence_path;
            });
            return { ...user, selfScore, evaluatorScore, evidence };
        });
        res.json(usersWithScores);
    } catch (err) { res.status(500).json({ message: 'Error' }); }
};

// ฟังก์ชันอัปโหลดไฟล์
exports.uploadEvidence = async (req, res) => {
    const { userId, indicatorId } = req.body;
    const file = req.file;

    if (!file) {
        return res.status(400).json({ message: 'กรุณาเลือกไฟล์' });
    }

    try {
        const filePath = '/uploads/' + file.filename;
        
        // บันทึก Path ลง Database (ใช้ Insert On Duplicate Update เพื่อรองรับทั้งสร้างใหม่และอัปเดต)
        await db.query(`
            INSERT INTO evaluations (user_id, indicator_id, evidence_path, self_score) 
            VALUES (?, ?, ?, NULL) 
            ON DUPLICATE KEY UPDATE evidence_path = ?
        `, [userId, indicatorId, filePath, filePath]);

        res.json({ status: 'success', filePath: filePath });
    } catch (err) {
        console.error(err);
        res.status(500).json({ message: 'Error uploading file' });
    }
};

// ... (ฟังก์ชันเดิมอื่นๆ คงเดิม) ...

exports.getTopics = async (req, res) => {
    try {
        const [topics] = await db.query('SELECT * FROM topics');
        const [indicators] = await db.query('SELECT * FROM indicators');
        const data = topics.map(t => ({
            ...t,
            indicators: indicators.filter(i => i.topic_id === t.id)
        }));
        res.json(data);
    } catch (err) { res.status(500).json({ message: 'Error' }); }
};
exports.createTopic = async (req, res) => {
    const { name } = req.body;
    try { await db.query('INSERT INTO topics (name) VALUES (?)', [name]); res.json({ status: 'success' }); } catch (err) { res.status(500).json({ message: 'Error' }); }
};
exports.createIndicator = async (req, res) => {
    const { topicId, name, description, weight } = req.body;
    try { await db.query('INSERT INTO indicators (topic_id, name, description, weight) VALUES (?, ?, ?, ?)', [topicId, name, description, weight]); res.json({ status: 'success' }); } catch (err) { res.status(500).json({ message: 'Error' }); }
};
exports.deleteTopic = async (req, res) => {
    const { id } = req.body;
    try { await db.query('DELETE FROM topics WHERE id = ?', [id]); res.json({ status: 'success' }); } catch (err) { res.status(500).json({ message: 'Error' }); }
};
exports.deleteIndicator = async (req, res) => {
    const { id } = req.body;
    try { await db.query('DELETE FROM indicators WHERE id = ?', [id]); res.json({ status: 'success' }); } catch (err) { res.status(500).json({ message: 'Error' }); }
};
exports.getStats = async (req, res) => {
    try {
        const [userStats] = await db.query(`SELECT COUNT(CASE WHEN role = 'user' THEN 1 END) as total, COUNT(CASE WHEN role = 'user' AND status = 'submitted' THEN 1 END) as pending, COUNT(CASE WHEN role = 'user' AND status = 'completed' THEN 1 END) as completed FROM users`);
        const [scoreStats] = await db.query(`SELECT AVG(evaluator_score) as avgScore FROM evaluations WHERE evaluator_score > 0`);
        res.json({ total: userStats[0].total || 0, pending: userStats[0].pending || 0, completed: userStats[0].completed || 0, avgScore: scoreStats[0].avgScore ? Number(scoreStats[0].avgScore).toFixed(2) : '0.00' });
    } catch (err) { res.status(500).json({ message: 'Error' }); }
};
exports.createUser = async (req, res) => {
    const { username, name, department, role } = req.body;
    try {
        await db.query("INSERT INTO users (username, password, name, role, department, status) VALUES (?, '1234', ?, ?, ?, 'pending')", [username, name, role, department]);
        res.json({ status: 'success' });
    } catch (err) { res.status(500).json({ message: 'Error' }); }
};
exports.getSettings = async (req, res) => {
    try {
        const [rows] = await db.query("SELECT * FROM system_settings");
        const settings = {}; rows.forEach(row => { settings[row.setting_key] = row.setting_value; });
        res.json(settings);
    } catch (err) { res.json({}); }
};
exports.updateSettings = async (req, res) => {
    const { start, end } = req.body;
    try {
        await db.query("INSERT INTO system_settings (setting_key, setting_value) VALUES ('evaluation_start', ?) ON DUPLICATE KEY UPDATE setting_value = ?", [start, start]);
        await db.query("INSERT INTO system_settings (setting_key, setting_value) VALUES ('evaluation_end', ?) ON DUPLICATE KEY UPDATE setting_value = ?", [end, end]);
        res.json({ status: 'success' });
    } catch (err) { res.status(500).json({ message: 'Error' }); }
};
exports.submitAssessment = async (req, res) => {
    const { userId, scores } = req.body;
    try {
        // --- 1. เริ่มส่วนตรวจสอบเวลา (เพิ่มใหม่) ---
        // ดึงค่าวันเริ่มและวันสิ้นสุดจาก Database
        const [settingsRows] = await db.query("SELECT * FROM system_settings WHERE setting_key IN ('evaluation_start', 'evaluation_end')");
        
        // แปลงข้อมูลให้อยู่ในรูปแบบ Object เพื่อเรียกใช้ง่ายๆ
        const settings = {};
        settingsRows.forEach(row => { settings[row.setting_key] = row.setting_value; });

        const now = new Date(); // เวลาปัจจุบันที่ Server
        const start = settings['evaluation_start'] ? new Date(settings['evaluation_start']) : null;
        const end = settings['evaluation_end'] ? new Date(settings['evaluation_end']) : null;

        // เช็คว่าถึงเวลาเริ่มหรือยัง
        if (start && now < start) {
            return res.status(403).json({ message: 'ระบบยังไม่เปิดให้ทำการประเมิน' });
        }

        // เช็คว่าหมดเวลาหรือยัง (จุดสำคัญ)
        if (end && now > end) {
            return res.status(403).json({ message: 'หมดเวลาการประเมินแล้ว ไม่สามารถส่งข้อมูลได้' });
        }
        // --- จบส่วนตรวจสอบเวลา ---


        // --- 2. ส่วนบันทึกข้อมูล (Logic เดิม) ---
        await db.query("UPDATE users SET status = 'submitted' WHERE id = ?", [userId]);
        
        if (scores) {
            for (const [indicatorId, score] of Object.entries(scores)) {
                await db.query("INSERT INTO evaluations (user_id, indicator_id, self_score) VALUES (?, ?, ?) ON DUPLICATE KEY UPDATE self_score = ?", [userId, indicatorId, score, score]);
            }
        }
        
        res.json({ status: 'success', message: 'ส่งงานสำเร็จ' });

    } catch (err) { 
        console.error(err);
        res.status(500).json({ message: 'Error checking time or saving data' }); 
    }
};
exports.submitEvaluation = async (req, res) => {
    const { userId, scores } = req.body; 
    try {
        await db.query("UPDATE users SET status = 'completed' WHERE id = ?", [userId]);
        for (const [indicatorId, score] of Object.entries(scores)) {
            await db.query("INSERT INTO evaluations (user_id, indicator_id, evaluator_score) VALUES (?, ?, ?) ON DUPLICATE KEY UPDATE evaluator_score = ?", [userId, indicatorId, score, score]);
        }
        res.json({ status: 'success' });
    } catch (err) { res.status(500).json({ message: 'Error' }); }
};
exports.updateProfile = async (req, res) => {
    const { userId, name, department } = req.body;
    try { await db.query("UPDATE users SET name = ?, department = ? WHERE id = ?", [name, department, userId]); res.json({ status: 'success' }); } catch (err) { res.status(500).json({ message: 'Error' }); }
};
exports.deleteUser = async (req, res) => {
    const { userId } = req.body;
    try { await db.query("DELETE FROM users WHERE id = ?", [userId]); res.json({ status: 'success' }); } catch (err) { res.status(500).json({ message: 'Error' }); }
};
exports.resetPassword = async (req, res) => {
    const { username, department, newPassword } = req.body;
    try {
        const [users] = await db.query('SELECT * FROM users WHERE username = ? AND department = ?', [username, department]);
        if (users.length === 0) return res.status(404).json({ message: 'ไม่พบข้อมูล' });
        await db.query("UPDATE users SET password = ? WHERE id = ?", [newPassword, users[0].id]);
        res.json({ status: 'success' });
    } catch (err) { res.status(500).json({ message: 'Error' }); }
};