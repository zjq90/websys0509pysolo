import sqlite3
import os
from datetime import datetime

def get_db(db_path):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn

def init_db(db_path):
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    conn = get_db(db_path)
    
    conn.execute('''
        CREATE TABLE IF NOT EXISTS history_draws (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            issue_number TEXT UNIQUE NOT NULL,
            draw_date TEXT NOT NULL,
            red1 INTEGER NOT NULL,
            red2 INTEGER NOT NULL,
            red3 INTEGER NOT NULL,
            red4 INTEGER NOT NULL,
            red5 INTEGER NOT NULL,
            red6 INTEGER NOT NULL,
            blue INTEGER NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.execute('''
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            prediction_time TEXT NOT NULL,
            red_balls TEXT NOT NULL,
            blue_ball INTEGER NOT NULL,
            compression_level TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.execute('''
        CREATE TABLE IF NOT EXISTS prediction_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            prediction_id INTEGER NOT NULL,
            hit_red_count INTEGER DEFAULT 0,
            hit_blue INTEGER DEFAULT 0,
            hit_red TEXT,
            checked INTEGER DEFAULT 0,
            FOREIGN KEY (prediction_id) REFERENCES predictions(id)
        )
    ''')
    
    conn.commit()
    conn.close()
    
    init_sample_data(db_path)

def init_sample_data(db_path):
    conn = get_db(db_path)
    cursor = conn.cursor()
    
    cursor.execute('SELECT COUNT(*) as count FROM history_draws')
    count = cursor.fetchone()['count']
    
    if count == 0:
        sample_data = [
            ('2024001', '2024-01-02', 3, 8, 15, 22, 25, 31, 7),
            ('2024002', '2024-01-04', 5, 12, 18, 23, 28, 33, 12),
            ('2024003', '2024-01-07', 2, 9, 14, 19, 27, 32, 5),
            ('2024004', '2024-01-09', 7, 11, 16, 21, 26, 30, 9),
            ('2024005', '2024-01-11', 4, 10, 17, 24, 29, 31, 3),
            ('2024006', '2024-01-14', 1, 6, 13, 20, 25, 33, 14),
            ('2024007', '2024-01-16', 8, 14, 19, 22, 28, 30, 1),
            ('2024008', '2024-01-18', 3, 10, 15, 21, 27, 32, 10),
            ('2024009', '2024-01-21', 6, 12, 17, 23, 26, 31, 6),
            ('2024010', '2024-01-23', 2, 7, 13, 19, 25, 33, 8),
        ]
        
        cursor.executemany('''
            INSERT INTO history_draws 
            (issue_number, draw_date, red1, red2, red3, red4, red5, red6, blue)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', sample_data)
        
        conn.commit()
    
    conn.close()
