import sqlite3
import json
from datetime import datetime
from pathlib import Path

DB_PATH = Path("data/posts.db")
DB_PATH.parent.mkdir(exist_ok=True)

def init_database():
    """Khởi tạo database"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            post_id TEXT UNIQUE,
            fanpage TEXT,
            groups TEXT,
            content TEXT,
            status TEXT,
            created_at TIMESTAMP,
            updated_at TIMESTAMP,
            notes TEXT
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scheduled_posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            job_id TEXT UNIQUE,
            fanpage TEXT,
            groups TEXT,
            content TEXT,
            schedule_time TEXT,
            rotation_name TEXT,
            status TEXT,
            created_at TIMESTAMP,
            next_run TIMESTAMP
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS support_tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ticket_id TEXT UNIQUE,
            name TEXT,
            email TEXT,
            subject TEXT,
            message TEXT,
            priority TEXT,
            status TEXT,
            response TEXT,
            created_at TIMESTAMP,
            updated_at TIMESTAMP
        )
    """)
    
    conn.commit()
    conn.close()

def save_post(post_data):
    """Lưu bài viết"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    try:
        cursor.execute("""
            INSERT INTO posts 
            (post_id, fanpage, groups, content, status, created_at, updated_at, notes)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            post_data.get('post_id', ''),
            post_data.get('fanpage', ''),
            post_data.get('groups', ''),
            post_data.get('content', ''),
            post_data.get('status', 'pending'),
            datetime.now(),
            datetime.now(),
            post_data.get('notes', '')
        ))
        conn.commit()
        return True
    except Exception as e:
        print(f"Lỗi lưu bài viết: {e}")
        return False
    finally:
        conn.close()

def get_all_posts():
    """Lấy tất cả bài viết"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM posts ORDER BY created_at DESC")
    posts = cursor.fetchall()
    conn.close()
    
    return posts

def get_pending_posts():
    """Lấy bài viết chờ đăng"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM posts WHERE status = 'pending' ORDER BY created_at ASC")
    posts = cursor.fetchall()
    conn.close()
    
    return posts

def update_post_status(post_id, status):
    """Cập nhật trạng thái bài viết"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    try:
        cursor.execute("""
            UPDATE posts 
            SET status = ?, updated_at = ?
            WHERE post_id = ?
        """, (status, datetime.now(), post_id))
        conn.commit()
        return True
    except Exception as e:
        print(f"Lỗi cập nhật bài viết: {e}")
        return False
    finally:
        conn.close()

def get_post_stats():
    """Lấy thống kê bài viết"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) FROM posts WHERE status = 'completed'")
    completed = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM posts WHERE status = 'pending'")
    pending = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM posts WHERE status = 'failed'")
    failed = cursor.fetchone()[0]
    
    conn.close()
    
    return {
        'completed': completed,
        'pending': pending,
        'failed': failed
    }

def create_ticket(ticket_data):
    """Tạo ticket support"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    try:
        import uuid
        ticket_id = str(uuid.uuid4())[:8]
        
        cursor.execute("""
            INSERT INTO support_tickets 
            (ticket_id, name, email, subject, message, priority, status, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            ticket_id,
            ticket_data.get('name', ''),
            ticket_data.get('email', ''),
            ticket_data.get('subject', ''),
            ticket_data.get('message', ''),
            ticket_data.get('priority', 'normal'),
            'open',
            datetime.now(),
            datetime.now()
        ))
        conn.commit()
        return True
    except Exception as e:
        print(f"Lỗi tạo ticket: {e}")
        return False
    finally:
        conn.close()

def get_all_tickets():
    """Lấy tất cả ticket"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM support_tickets ORDER BY created_at DESC")
    tickets = cursor.fetchall()
    conn.close()
    
    return tickets

def reply_ticket(ticket_id, response):
    """Trả lời ticket"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    try:
        cursor.execute("""
            UPDATE support_tickets 
            SET response = ?, status = ?, updated_at = ?
            WHERE ticket_id = ?
        """, (response, 'closed', datetime.now(), ticket_id))
        conn.commit()
        return True
    except Exception as e:
        print(f"Lỗi trả lời ticket: {e}")
        return False
    finally:
        conn.close()

def get_support_stats():
    """Lấy thống kê support"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) FROM support_tickets")
    total = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM support_tickets WHERE status = 'open'")
    open_tickets = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM support_tickets WHERE status = 'closed'")
    closed = cursor.fetchone()[0]
    
    conn.close()
    
    return {
        'total': total,
        'open': open_tickets,
        'closed': closed
    }

# Khởi tạo database khi import
init_database()
