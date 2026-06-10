import json
import random
from pathlib import Path

ROTATIONS_PATH = Path("data/rotations.json")
ROTATIONS_PATH.parent.mkdir(exist_ok=True)

def create_rotation(name, versions):
    """Tạo rotation"""
    try:
        rotations = {}
        if ROTATIONS_PATH.exists():
            with open(ROTATIONS_PATH, 'r') as f:
                rotations = json.load(f)
        
        rotations[name] = versions
        
        with open(ROTATIONS_PATH, 'w') as f:
            json.dump(rotations, f, indent=2)
        
        return True
    except Exception as e:
        print(f"Lỗi tạo rotation: {e}")
        return False

def get_all_rotations():
    """Lấy tất cả rotation"""
    try:
        if ROTATIONS_PATH.exists():
            with open(ROTATIONS_PATH, 'r') as f:
                rotations = json.load(f)
                return [(name, len(versions)) for name, versions in rotations.items()]
    except Exception as e:
        print(f"Lỗi lấy rotation: {e}")
    
    return []

def get_random_content(rotation_name):
    """Lấy nội dung ngẫu nhiên từ rotation"""
    try:
        if ROTATIONS_PATH.exists():
            with open(ROTATIONS_PATH, 'r') as f:
                rotations = json.load(f)
                if rotation_name in rotations:
                    versions = rotations[rotation_name]
                    return random.choice(versions)
    except Exception as e:
        print(f"Lỗi lấy nội dung: {e}")
    
    return None

def delete_rotation(rotation_name):
    """Xóa rotation"""
    try:
        if ROTATIONS_PATH.exists():
            with open(ROTATIONS_PATH, 'r') as f:
                rotations = json.load(f)
            
            if rotation_name in rotations:
                del rotations[rotation_name]
                
                with open(ROTATIONS_PATH, 'w') as f:
                    json.dump(rotations, f, indent=2)
                
                return True
    except Exception as e:
        print(f"Lỗi xóa rotation: {e}")
    
    return False
