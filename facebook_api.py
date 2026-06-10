import requests
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

BASE_URL = "https://graph.facebook.com/v18.0"

def get_fanpages(token):
    """Lấy danh sách Fanpage"""
    try:
        url = f"{BASE_URL}/me/accounts"
        params = {'access_token': token}
        response = requests.get(url, params=params)
        
        if response.status_code == 200:
            data = response.json()
            pages = []
            for page in data.get('data', []):
                pages.append({
                    'id': page.get('id'),
                    'name': page.get('name')
                })
            logger.info(f"✓ Lấy được {len(pages)} Fanpage")
            return pages
        else:
            logger.error(f"✗ Lỗi lấy Fanpage: {response.text}")
            return []
    except Exception as e:
        logger.error(f"✗ Lỗi: {e}")
        return []

def get_groups(token, page_id):
    """Lấy danh sách Group"""
    try:
        url = f"{BASE_URL}/{page_id}/groups"
        params = {'access_token': token}
        response = requests.get(url, params=params)
        
        if response.status_code == 200:
            data = response.json()
            groups = []
            for group in data.get('data', []):
                groups.append({
                    'id': group.get('id'),
                    'name': group.get('name')
                })
            logger.info(f"✓ Lấy được {len(groups)} Group")
            return groups
        else:
            logger.error(f"✗ Lỗi lấy Group: {response.text}")
            return []
    except Exception as e:
        logger.error(f"✗ Lỗi: {e}")
        return []

def post_to_group(token, page_id, group_id, message, image=None):
    """Đăng bài vào Group"""
    try:
        url = f"{BASE_URL}/{group_id}/feed"
        
        data = {
            'access_token': token,
            'message': message
        }
        
        if image:
            files = {'source': image}
            response = requests.post(url, data=data, files=files)
        else:
            response = requests.post(url, data=data)
        
        if response.status_code == 200:
            result = response.json()
            logger.info(f"✓ Đã đăng bài: {result.get('id')}")
            return True
        else:
            logger.error(f"✗ Lỗi đăng bài: {response.text}")
            return False
    except Exception as e:
        logger.error(f"✗ Lỗi: {e}")
        return False

def get_group_posts(token, group_id, limit=10):
    """Lấy danh sách bài viết trong Group"""
    try:
        url = f"{BASE_URL}/{group_id}/feed"
        params = {
            'access_token': token,
            'limit': limit
        }
        response = requests.get(url, params=params)
        
        if response.status_code == 200:
            data = response.json()
            posts = data.get('data', [])
            logger.info(f"✓ Lấy được {len(posts)} bài viết")
            return posts
        else:
            logger.error(f"✗ Lỗi lấy bài viết: {response.text}")
            return []
    except Exception as e:
        logger.error(f"✗ Lỗi: {e}")
        return []

def get_page_info(token, page_id):
    """Lấy thông tin Fanpage"""
    try:
        url = f"{BASE_URL}/{page_id}"
        params = {'access_token': token}
        response = requests.get(url, params=params)
        
        if response.status_code == 200:
            data = response.json()
            logger.info(f"✓ Lấy thông tin: {data.get('name')}")
            return data
        else:
            logger.error(f"✗ Lỗi lấy thông tin: {response.text}")
            return None
    except Exception as e:
        logger.error(f"✗ Lỗi: {e}")
        return None
