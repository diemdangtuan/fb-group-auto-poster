from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
import logging
from datetime import datetime
from facebook_api import post_to_group, get_fanpages
from database import update_post_status
import uuid

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

scheduler = BackgroundScheduler()

def post_task(token, page_id, group_ids, content):
    """Task đăng bài"""
    try:
        logger.info(f"🤖 Bắt đầu đăng bài")
        
        for group_id in group_ids:
            if post_to_group(token, page_id, group_id, content):
                logger.info(f"✓ Đã đăng vào group {group_id}")
            else:
                logger.error(f"✗ Lỗi đăng vào group {group_id}")
        
        return True
    except Exception as e:
        logger.error(f"❌ Lỗi: {e}")
        return False

def start_scheduler():
    """Khởi động scheduler"""
    if not scheduler.running:
        scheduler.start()
        logger.info("✓ Scheduler đã khởi động")

def stop_scheduler():
    """Dừng scheduler"""
    if scheduler.running:
        scheduler.shutdown()
        logger.info("✓ Scheduler đã dừng")

def add_post_job(job_id, token, page_id, group_names, content, schedule_time):
    """Thêm job đăng bài"""
    try:
        hour, minute = map(int, schedule_time.split(':'))
        
        # Lấy group IDs từ tên
        pages = get_fanpages(token)
        page_obj = next((p for p in pages if p['id'] == page_id), None)
        
        group_ids = []
        for group_name in group_names:
            group_ids.append(group_name)  # Đơn giản hóa
        
        scheduler.add_job(
            post_task,
            CronTrigger(hour=hour, minute=minute),
            args=(token, page_id, group_ids, content),
            id=job_id,
            name=f"Post {content[:20]}...",
            replace_existing=True
        )
        
        logger.info(f"✓ Đã thêm job: {job_id}")
        return True
    except Exception as e:
        logger.error(f"✗ Lỗi thêm job: {e}")
        return False

def remove_job(job_id):
    """Xóa job"""
    try:
        scheduler.remove_job(job_id)
        logger.info(f"✓ Đã xóa job: {job_id}")
        return True
    except Exception as e:
        logger.error(f"✗ Lỗi xóa job: {e}")
        return False

def get_jobs():
    """Lấy danh sách jobs"""
    jobs = []
    for job in scheduler.get_jobs():
        jobs.append({
            'id': job.id,
            'name': job.name,
            'next_run': str(job.next_run_time) if job.next_run_time else 'N/A'
        })
    return jobs

def pause_job(job_id):
    """Tạm dừng job"""
    try:
        job = scheduler.get_job(job_id)
        if job:
            job.pause()
            logger.info(f"✓ Đã tạm dừng job: {job_id}")
            return True
    except Exception as e:
        logger.error(f"✗ Lỗi tạm dừng job: {e}")
    return False

def resume_job(job_id):
    """Tiếp tục job"""
    try:
        job = scheduler.get_job(job_id)
        if job:
            job.resume()
            logger.info(f"✓ Đã tiếp tục job: {job_id}")
            return True
    except Exception as e:
        logger.error(f"✗ Lỗi tiếp tục job: {e}")
    return False
