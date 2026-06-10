import json
import os
from pathlib import Path

CONFIG_PATH = Path("data/config.json")
CONFIG_PATH.parent.mkdir(exist_ok=True)

def save_page_access_token(token):
    """Lưu Page Access Token"""
    try:
        config = {}
        if CONFIG_PATH.exists():
            with open(CONFIG_PATH, 'r') as f:
                config = json.load(f)
        
        config['page_access_token'] = token
        
        with open(CONFIG_PATH, 'w') as f:
            json.dump(config, f, indent=2)
        
        return True
    except Exception as e:
        print(f"Lỗi lưu token: {e}")
        return False

def get_page_access_token():
    """Lấy Page Access Token"""
    try:
        if CONFIG_PATH.exists():
            with open(CONFIG_PATH, 'r') as f:
                config = json.load(f)
                return config.get('page_access_token', '')
    except Exception as e:
        print(f"Lỗi lấy token: {e}")
    
    return None

def save_user_credentials(username, password):
    """Lưu thông tin người dùng"""
    try:
        config = {}
        if CONFIG_PATH.exists():
            with open(CONFIG_PATH, 'r') as f:
                config = json.load(f)
        
        config['username'] = username
        config['password'] = password
        
        with open(CONFIG_PATH, 'w') as f:
            json.dump(config, f, indent=2)
        
        return True
    except Exception as e:
        print(f"Lỗi lưu credentials: {e}")
        return False

def get_user_credentials():
    """Lấy thông tin người dùng"""
    try:
        if CONFIG_PATH.exists():
            with open(CONFIG_PATH, 'r') as f:
                config = json.load(f)
                return {
                    'username': config.get('username', ''),
                    'password': config.get('password', '')
                }
    except Exception as e:
        print(f"Lỗi lấy credentials: {e}")
    
    return {'username': '', 'password': ''}
