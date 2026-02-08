CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    name VARCHAR(100) NOT NULL,
    role ENUM('admin', 'user', 'evaluator') NOT NULL,
    department VARCHAR(100),
    status ENUM('pending', 'submitted', 'completed') DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO users (username, password, name, role, department) VALUES 
('admin', '1234', 'Admin HR', 'admin', 'ฝ่ายบุคคล'),
('teacher1', '1234', 'ครูสมชาย ใจดี', 'user', 'แผนกคอมพิวเตอร์'),
('eval1', '1234', 'ดร.วิชาญ', 'evaluator', 'กรรมการภายนอก');