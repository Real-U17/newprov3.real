const db = require('./config/db');

const init = async () => {
    console.log("🔄 Connecting to Database...");
    try {
        const connection = await db.getConnection();
        console.log("✅ Connected! Checking Schema...");

        await connection.query('SET FOREIGN_KEY_CHECKS = 0');
        await connection.query('DROP TABLE IF EXISTS evaluation_summary');
        await connection.query('DROP TABLE IF EXISTS evaluations');
        await connection.query('DROP TABLE IF EXISTS indicators');
        await connection.query('DROP TABLE IF EXISTS topics');
        await connection.query('DROP TABLE IF EXISTS system_settings');
        await connection.query('DROP TABLE IF EXISTS users');
        await connection.query('SET FOREIGN_KEY_CHECKS = 1');

        // Create Tables
        await connection.query(`CREATE TABLE users (id INT AUTO_INCREMENT PRIMARY KEY, username VARCHAR(50) NOT NULL UNIQUE, password VARCHAR(255) NOT NULL, name VARCHAR(100) NOT NULL, role ENUM('admin', 'user', 'evaluator') NOT NULL, department VARCHAR(100), status ENUM('pending', 'submitted', 'completed') DEFAULT 'pending', created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)`);
        await connection.query(`CREATE TABLE system_settings (setting_key VARCHAR(50) PRIMARY KEY, setting_value TEXT)`);
        
        await connection.query(`CREATE TABLE topics (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255) NOT NULL)`);
        await connection.query(`CREATE TABLE indicators (id INT AUTO_INCREMENT PRIMARY KEY, topic_id INT NOT NULL, name VARCHAR(255) NOT NULL, description TEXT, weight INT DEFAULT 0, FOREIGN KEY (topic_id) REFERENCES topics(id) ON DELETE CASCADE)`);
        
        await connection.query(`CREATE TABLE evaluations (id INT AUTO_INCREMENT PRIMARY KEY, user_id INT NOT NULL, indicator_id INT NOT NULL, self_score INT, evaluator_score INT, evidence_path VARCHAR(255), FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE, FOREIGN KEY (indicator_id) REFERENCES indicators(id) ON DELETE CASCADE)`);

        // Seed Users
        console.log("🌱 Seeding Users...");
        await connection.query(`INSERT INTO users (username, password, name, role, department) VALUES ('admin', '1234', 'Admin HR', 'admin', 'ฝ่ายบุคคล'), ('teacher1', '1234', 'ครูสมชาย ใจดี', 'user', 'แผนกคอมพิวเตอร์'), ('eval1', '1234', 'ดร.วิชาญ', 'evaluator', 'กรรมการภายนอก')`);
        
        // Seed Topics & Indicators (Updated with 4 Topics)
        console.log("🌱 Seeding Criteria...");
        await connection.query(`INSERT INTO topics (id, name) VALUES (1, 'ด้านการจัดการเรียนการสอน'), (2, 'ด้านการบริหารจัดการชั้นเรียน'), (3, 'ด้านการพัฒนาตนเองและวิชาชีพ'), (4, 'ด้านงานอื่นๆ ที่ได้รับมอบหมาย')`);
        
        await connection.query(`INSERT INTO indicators (topic_id, name, description, weight) VALUES 
            (1, 'การสร้างและพัฒนาหลักสูตร', 'วิเคราะห์หลักสูตรและจัดทำแผนการจัดการเรียนรู้', 15),
            (1, 'การจัดการเรียนรู้', 'เน้นผู้เรียนเป็นสำคัญ และจัดกิจกรรมการเรียนรู้ที่หลากหลาย', 15),
            (2, 'การบริหารจัดการชั้นเรียน', 'ผู้เรียนมีความสุขและปลอดภัย จัดบรรยากาศที่ส่งเสริมการเรียนรู้', 10),
            (2, 'การจัดระบบดูแลช่วยเหลือผู้เรียน', 'มีการคัดกรองนักเรียนและให้ความช่วยเหลือตามความเหมาะสม', 10),
            (3, 'การพัฒนาตนเอง', 'มีการพัฒนาตนเองเพื่อให้มีความรู้ความสามารถในวิชาชีพ', 15),
            (3, 'การพัฒนาวิชาชีพ', 'เข้าร่วมชุมชนการเรียนรู้ทางวิชาชีพ', 15),
            (4, 'งานบริหารทั่วไป', 'ปฏิบัติงานอื่นๆ ตามที่ได้รับมอบหมายอย่างเต็มความสามารถ', 10),
            (4, 'การมีส่วนร่วมในชุมชนการเรียนรู้', 'เข้าร่วมกิจกรรมแลกเปลี่ยนเรียนรู้เพื่อพัฒนาการศึกษา', 10)
        `);
        
        await connection.query(`INSERT INTO system_settings (setting_key, setting_value) VALUES ('evaluation_start', NULL), ('evaluation_end', NULL)`);

        console.log("🎉 Database initialized successfully!");
        connection.release();
        process.exit(0);
    } catch (err) {
        console.error("❌ Error initializing database:", err);
        process.exit(1);
    }
};
init();