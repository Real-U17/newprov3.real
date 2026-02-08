const mysql = require('mysql2');
const dotenv = require('dotenv');

dotenv.config();

// สร้าง Connection Pool
const pool = mysql.createPool({
    // ถ้าใน Docker จะใช้ค่าจาก Env (คือ 'db') ถ้า Local ใช้ 'localhost'
    host: process.env.DB_HOST || 'localhost', 
    user: process.env.DB_USER || 'root',
    password: process.env.DB_PASSWORD || 'rootpassword',
    database: process.env.DB_NAME || 'evaluation_db',
    waitForConnections: true,
    connectionLimit: 10,
    queueLimit: 0
});

// ตรวจสอบการเชื่อมต่อ
pool.getConnection((err, connection) => {
    if (err) {
        console.error('❌ Database connection failed:', err.code);
        if (err.code === 'PROTOCOL_CONNECTION_LOST') {
            console.error('Database connection was closed.');
        }
        if (err.code === 'ER_CON_COUNT_ERROR') {
            console.error('Database has too many connections.');
        }
        if (err.code === 'ECONNREFUSED') {
            console.error('Database connection was refused. Check if MySQL is running.');
        }
    } else {
        console.log('✅ Successfully connected to MySQL Database');
        connection.release();
    }
});

module.exports = pool.promise();