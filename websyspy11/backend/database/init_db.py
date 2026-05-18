import sqlite3
import os
from datetime import datetime, timedelta
import hashlib

def get_password_hash(password):
    return hashlib.sha256(password.encode()).hexdigest()

def init_database():
    db_path = os.path.join(os.path.dirname(__file__), 'attendance.db')
    
    if os.path.exists(db_path):
        os.remove(db_path)
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute('''
    CREATE TABLE users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        name TEXT NOT NULL,
        student_id TEXT UNIQUE,
        user_type TEXT NOT NULL CHECK(user_type IN ('研究生', '博士后', '进修生', '规培生', '管理员')),
        department TEXT,
        grade TEXT,
        phone TEXT,
        email TEXT,
        hospital_status TEXT DEFAULT '在院' CHECK(hospital_status IN ('在院', '不在院', '轮转中', '请假')),
        campus TEXT,
        avatar TEXT,
        is_active INTEGER DEFAULT 1,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE meetings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        description TEXT,
        location TEXT,
        latitude REAL,
        longitude REAL,
        radius INTEGER DEFAULT 100,
        start_time TIMESTAMP NOT NULL,
        end_time TIMESTAMP NOT NULL,
        checkin_start TIMESTAMP NOT NULL,
        checkin_end TIMESTAMP NOT NULL,
        late_minutes INTEGER DEFAULT 15,
        absence_minutes INTEGER DEFAULT 30,
        qr_code TEXT,
        qr_expire_time TIMESTAMP,
        created_by INTEGER,
        is_active INTEGER DEFAULT 1,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (created_by) REFERENCES users(id)
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE attendance_records (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        meeting_id INTEGER NOT NULL,
        checkin_time TIMESTAMP,
        checkout_time TIMESTAMP,
        status TEXT DEFAULT '未打卡' CHECK(status IN ('正常', '迟到', '早退', '缺勤', '未打卡', '请假')),
        location TEXT,
        latitude REAL,
        longitude REAL,
        checkin_method TEXT CHECK(checkin_method IN ('定位', '扫码', '手动')),
        qr_verified INTEGER DEFAULT 0,
        notes TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id),
        FOREIGN KEY (meeting_id) REFERENCES meetings(id),
        UNIQUE(user_id, meeting_id)
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE leave_types (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        description TEXT,
        require_attachment INTEGER DEFAULT 0,
        max_days INTEGER,
        color TEXT,
        sort_order INTEGER DEFAULT 0,
        is_active INTEGER DEFAULT 1,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE approval_flows (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        leave_type_id INTEGER NOT NULL,
        name TEXT NOT NULL,
        description TEXT,
        levels INTEGER DEFAULT 1,
        is_active INTEGER DEFAULT 1,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (leave_type_id) REFERENCES leave_types(id)
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE approval_levels (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        flow_id INTEGER NOT NULL,
        level_number INTEGER NOT NULL,
        approver_role TEXT,
        approver_id INTEGER,
        FOREIGN KEY (flow_id) REFERENCES approval_flows(id),
        FOREIGN KEY (approver_id) REFERENCES users(id)
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE leave_requests (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        leave_type_id INTEGER NOT NULL,
        start_date DATE NOT NULL,
        end_date DATE NOT NULL,
        days_count REAL NOT NULL,
        reason TEXT NOT NULL,
        attachment_url TEXT,
        status TEXT DEFAULT '待审批' CHECK(status IN ('待审批', '已同意', '已拒绝', '已销假')),
        current_level INTEGER DEFAULT 1,
        flow_id INTEGER,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id),
        FOREIGN KEY (leave_type_id) REFERENCES leave_types(id),
        FOREIGN KEY (flow_id) REFERENCES approval_flows(id)
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE approval_records (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        leave_id INTEGER NOT NULL,
        approver_id INTEGER NOT NULL,
        level INTEGER NOT NULL,
        action TEXT NOT NULL CHECK(action IN ('同意', '拒绝', '转审')),
        comments TEXT,
        approved_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (leave_id) REFERENCES leave_requests(id),
        FOREIGN KEY (approver_id) REFERENCES users(id)
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE duty_schedules (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        duty_date DATE NOT NULL,
        duty_type TEXT NOT NULL,
        department TEXT,
        notes TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE rotation_schedules (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        department TEXT NOT NULL,
        start_date DATE NOT NULL,
        end_date DATE NOT NULL,
        supervisor TEXT,
        status TEXT DEFAULT '进行中',
        notes TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE violation_records (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        violation_type TEXT NOT NULL,
        violation_date DATE NOT NULL,
        description TEXT,
        penalty TEXT,
        handled_by INTEGER,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id),
        FOREIGN KEY (handled_by) REFERENCES users(id)
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE departments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        parent_id INTEGER,
        campus TEXT,
        sort_order INTEGER DEFAULT 0,
        is_active INTEGER DEFAULT 1,
        FOREIGN KEY (parent_id) REFERENCES departments(id)
    )
    ''')
    
    cursor.execute('CREATE INDEX idx_user_type ON users(user_type)')
    cursor.execute('CREATE INDEX idx_meeting_time ON meetings(start_time)')
    cursor.execute('CREATE INDEX idx_attendance_user ON attendance_records(user_id)')
    cursor.execute('CREATE INDEX idx_attendance_meeting ON attendance_records(meeting_id)')
    cursor.execute('CREATE INDEX idx_leave_user ON leave_requests(user_id)')
    cursor.execute('CREATE INDEX idx_leave_status ON leave_requests(status)')
    cursor.execute('CREATE INDEX idx_leave_date ON leave_requests(start_date)')
    
    cursor.execute('''
    INSERT INTO users (username, password, name, student_id, user_type, department, grade, phone, hospital_status, campus)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', ('admin', get_password_hash('admin123'), '系统管理员', 'ADMIN001', '管理员', '医务处', '2024', '13800138000', '在院', '总院'))
    
    for i in range(1, 11):
        user_type = ['研究生', '博士后', '进修生', '规培生'][(i-1) % 4]
        cursor.execute('''
        INSERT INTO users (username, password, name, student_id, user_type, department, grade, phone, hospital_status, campus)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            f'student{i:03d}',
            get_password_hash('123456'),
            f'学生{i:03d}',
            f'STU{2024}{i:04d}',
            user_type,
            ['内科', '外科', '儿科', '妇产科', '神经内科'][i % 5],
            '2024',
            f'138{i:08d}',
            '在院',
            ['总院', '分院'][i % 2]
        ))
    
    leave_types = [
        ('事假', '因私人事宜请假', 1, 7, '#FF9800'),
        ('病假', '因疾病请假', 1, 30, '#F44336'),
        ('年假', '带薪年假', 0, 15, '#4CAF50'),
        ('婚假', '结婚请假', 0, 10, '#E91E63'),
        ('产假', '生育请假', 0, 158, '#9C27B0'),
        ('丧假', '亲属离世请假', 0, 3, '#607D8B'),
        ('公假', '因公外出', 0, None, '#2196F3'),
    ]
    
    for lt in leave_types:
        cursor.execute('''
        INSERT INTO leave_types (name, description, require_attachment, max_days, color, sort_order)
        VALUES (?, ?, ?, ?, ?, ?)
        ''', (*lt, leave_types.index(lt)))
    
    departments = [
        ('内科', None, '总院', 1),
        ('外科', None, '总院', 2),
        ('儿科', None, '总院', 3),
        ('妇产科', None, '分院', 4),
        ('神经内科', None, '总院', 5),
        ('心内科', 1, '总院', 1),
        ('呼吸内科', 1, '总院', 2),
        ('普外科', 2, '总院', 1),
        ('骨科', 2, '总院', 2),
    ]
    
    for dept in departments:
        cursor.execute('''
        INSERT INTO departments (name, parent_id, campus, sort_order)
        VALUES (?, ?, ?, ?)
        ''', dept)
    
    base_date = datetime.now()
    for i in range(1, 11):
        meeting_date = base_date + timedelta(days=i)
        cursor.execute('''
        INSERT INTO meetings (name, description, location, latitude, longitude, radius, 
                            start_time, end_time, checkin_start, checkin_end, late_minutes, 
                            absence_minutes, created_by)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            f'学术会议{i:02d}',
            f'第{i:02d}期学术研讨会',
            f'会议室{i:02d}',
            39.9042 + i * 0.01,
            116.4074 + i * 0.01,
            100,
            meeting_date.replace(hour=9, minute=0, second=0, microsecond=0).isoformat(),
            meeting_date.replace(hour=11, minute=0, second=0, microsecond=0).isoformat(),
            meeting_date.replace(hour=8, minute=30, second=0, microsecond=0).isoformat(),
            meeting_date.replace(hour=9, minute=15, second=0, microsecond=0).isoformat(),
            15,
            30,
            1
        ))
    
    for meeting_id in range(1, 11):
        for user_id in range(2, 7):
            status = ['正常', '迟到', '早退', '未打卡', '请假'][(user_id + meeting_id) % 5]
            cursor.execute('''
            INSERT INTO attendance_records (user_id, meeting_id, checkin_time, status, location, checkin_method)
            VALUES (?, ?, ?, ?, ?, ?)
            ''', (
                user_id,
                meeting_id,
                (base_date + timedelta(days=meeting_id)).replace(hour=8, minute=45 + user_id * 2).isoformat() if status != '未打卡' else None,
                status,
                f'会议室{meeting_id:02d}',
                '定位' if status != '未打卡' else None
            ))
    
    conn.commit()
    conn.close()
    print('数据库初始化完成！')

if __name__ == '__main__':
    init_database()
