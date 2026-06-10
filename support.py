from database import (
    create_ticket as db_create_ticket,
    get_all_tickets as db_get_all_tickets,
    reply_ticket as db_reply_ticket,
    get_support_stats as db_get_support_stats
)

def create_ticket(ticket_data):
    """Tạo ticket support"""
    return db_create_ticket(ticket_data)

def get_all_tickets():
    """Lấy tất cả ticket"""
    return db_get_all_tickets()

def reply_ticket(ticket_id, response):
    """Trả lời ticket"""
    return db_reply_ticket(ticket_id, response)

def update_ticket_status(ticket_id, status):
    """Cập nhật trạng thái ticket"""
    # Có thể mở rộng sau
    pass

def get_support_stats():
    """Lấy thống kê support"""
    return db_get_support_stats()
