import streamlit as st
import os
from auth import save_page_access_token, get_page_access_token
from facebook_api import get_fanpages, get_groups, post_to_group
from database import save_post, get_all_posts, get_post_stats
from content_rotator import create_rotation, get_all_rotations, get_random_content
from support import create_ticket, get_all_tickets, reply_ticket, get_support_stats
from scheduler import start_scheduler, stop_scheduler, add_post_job, get_jobs
import uuid

st.set_page_config(page_title="Facebook Group Auto Poster", layout="wide")

# CSS
st.markdown("""
<style>
    .main { padding: 2rem; }
    .stTabs [data-baseweb="tab-list"] button { font-size: 1.1rem; }
</style>
""", unsafe_allow_html=True)

st.title("📱 Facebook Group Auto Poster")
st.markdown("---")

# Tabs
tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
    "🔐 Token",
    "📤 Đăng bài",
    "🔄 Content Rotation",
    "📅 Lên lịch",
    "📊 Lịch sử",
    "💬 Support",
    "❓ Hướng dẫn"
])

# TAB 1: Token
with tab1:
    st.header("🔐 Quản lý Token Facebook")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Nhập Token")
        token = st.text_input("Page Access Token", type="password", key="token_input")
        
        if st.button("💾 Lưu Token"):
            if token:
                save_page_access_token(token)
                st.success("✓ Token đã lưu!")
            else:
                st.error("✗ Vui lòng nhập Token")
    
    with col2:
        st.subheader("Token hiện tại")
        current_token = get_page_access_token()
        if current_token:
            st.info(f"✓ Token đã lưu: {current_token[:20]}...")
        else:
            st.warning("⚠️ Chưa có Token")

# TAB 2: Đăng bài
with tab2:
    st.header("📤 Đăng bài ngay")
    
    token = get_page_access_token()
    
    if not token:
        st.error("❌ Vui lòng nhập Token ở tab '🔐 Token' trước")
    else:
        col1, col2 = st.columns(2)
        
        with col1:
            # Chọn Fanpage
            pages = get_fanpages(token)
            if pages:
                page_names = [p['name'] for p in pages]
                selected_page = st.selectbox("Chọn Fanpage", page_names)
                page_id = next(p['id'] for p in pages if p['name'] == selected_page)
                
                # Chọn Group
                groups = get_groups(token, page_id)
                if groups:
                    group_names = [g['name'] for g in groups]
                    selected_groups = st.multiselect("Chọn Group(s)", group_names)
                    group_ids = [g['id'] for g in groups if g['name'] in selected_groups]
                else:
                    st.warning("⚠️ Fanpage không có Group nào")
                    group_ids = []
            else:
                st.error("❌ Không tìm thấy Fanpage")
        
        with col2:
            st.write("")
        
        # Nội dung
        st.subheader("Nội dung bài viết")
        content = st.text_area("Viết nội dung bài viết", height=150)
        
        # Nút đăng
        if st.button("📤 Đăng bài ngay", use_container_width=True):
            if content and group_ids:
                for group_id in group_ids:
                    if post_to_group(token, page_id, group_id, content):
                        st.success(f"✓ Đã đăng vào group")
                    else:
                        st.error(f"✗ Lỗi đăng vào group")
                
                # Lưu vào database
                save_post({
                    'post_id': str(uuid.uuid4()),
                    'fanpage': selected_page,
                    'groups': ', '.join(selected_groups),
                    'content': content,
                    'status': 'completed'
                })
            else:
                st.error("✗ Vui lòng nhập nội dung và chọn Group")

# TAB 3: Content Rotation
with tab3:
    st.header("🔄 Content Rotation")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Tạo Rotation mới")
        rotation_name = st.text_input("Tên Rotation")
        
        st.write("Nhập các phiên bản nội dung (mỗi dòng một phiên bản):")
        versions_text = st.text_area("Nội dung", height=200, key="rotation_content")
        
        if st.button("➕ Tạo Rotation"):
            if rotation_name and versions_text:
                versions = [v.strip() for v in versions_text.split('\n') if v.strip()]
                if create_rotation(rotation_name, versions):
                    st.success(f"✓ Đã tạo Rotation: {rotation_name}")
                else:
                    st.error("✗ Lỗi tạo Rotation")
            else:
                st.error("✗ Vui lòng nhập tên và nội dung")
    
    with col2:
        st.subheader("Danh sách Rotation")
        rotations = get_all_rotations()
        if rotations:
            for name, count in rotations:
                st.info(f"📌 {name} ({count} phiên bản)")
        else:
            st.warning("⚠️ Chưa có Rotation nào")

# TAB 4: Lên lịch
with tab4:
    st.header("📅 Lên lịch đăng bài")
    
    token = get_page_access_token()
    
    if not token:
        st.error("❌ Vui lòng nhập Token ở tab '🔐 Token' trước")
    else:
        col1, col2 = st.columns(2)
        
        with col1:
            pages = get_fanpages(token)
            if pages:
                page_names = [p['name'] for p in pages]
                selected_page = st.selectbox("Chọn Fanpage", page_names, key="schedule_page")
                page_id = next(p['id'] for p in pages if p['name'] == selected_page)
                
                groups = get_groups(token, page_id)
                if groups:
                    group_names = [g['name'] for g in groups]
                    selected_groups = st.multiselect("Chọn Group(s)", group_names, key="schedule_groups")
                    group_ids = [g['id'] for g in groups if g['name'] in selected_groups]
        
        with col2:
            st.write("")
        
        st.subheader("Cấu hình lịch")
        
        col1, col2 = st.columns(2)
        with col1:
            schedule_time = st.time_input("Giờ đăng bài")
        with col2:
            use_rotation = st.checkbox("Dùng Content Rotation")
        
        if use_rotation:
            rotations = get_all_rotations()
            if rotations:
                rotation_names = [r[0] for r in rotations]
                selected_rotation = st.selectbox("Chọn Rotation", rotation_names)
            else:
                st.warning("⚠️ Chưa có Rotation nào")
                selected_rotation = None
        
        content = st.text_area("Nội dung bài viết", height=150, key="schedule_content")
        
        if st.button("⏰ Lên lịch đăng bài", use_container_width=True):
            if content and group_ids and schedule_time:
                job_id = str(uuid.uuid4())[:8]
                if add_post_job(job_id, token, page_id, group_ids, content, f"{schedule_time.hour}:{schedule_time.minute}"):
                    st.success(f"✓ Đã lên lịch: {schedule_time}")
                else:
                    st.error("✗ Lỗi lên lịch")
            else:
                st.error("✗ Vui lòng điền đầy đủ thông tin")
        
        st.subheader("Danh sách lịch")
        jobs = get_jobs()
        if jobs:
            for job in jobs:
                st.info(f"📌 {job['name']} - Lần tới: {job['next_run']}")
        else:
            st.warning("⚠️ Chưa có lịch nào")

# TAB 5: Lịch sử
with tab5:
    st.header("📊 Lịch sử bài viết")
    
    stats = get_post_stats()
    
    col1, col2, col3 = st.columns(3)
    col1.metric("✓ Thành công", stats['completed'])
    col2.metric("⏳ Chờ đăng", stats['pending'])
    col3.metric("✗ Thất bại", stats['failed'])
    
    st.subheader("Danh sách bài viết")
    posts = get_all_posts()
    if posts:
        for post in posts:
            status_emoji = "✓" if post[5] == "completed" else "⏳" if post[5] == "pending" else "✗"
            st.info(f"{status_emoji} {post[3][:50]}... ({post[5]})")
    else:
        st.warning("⚠️ Chưa có bài viết nào")

# TAB 6: Support
with tab6:
    st.header("💬 Hệ thống Support")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📧 Gửi tin")
        name = st.text_input("Tên của bạn")
        email = st.text_input("Email")
        subject = st.text_input("Chủ đề")
        message = st.text_area("Nội dung")
        priority = st.selectbox("Mức độ ưu tiên", ["Bình thường", "Cao"])
        
        if st.button("Gửi tin"):
            if name and email and subject and message:
                if create_ticket({
                    'name': name,
                    'email': email,
                    'subject': subject,
                    'message': message,
                    'priority': 'high' if priority == 'Cao' else 'normal'
                }):
                    st.success("✓ Tin đã gửi!")
                else:
                    st.error("✗ Lỗi gửi tin")
            else:
                st.error("✗ Vui lòng điền đầy đủ thông tin")
    
    with col2:
        st.subheader("📊 Thống kê")
        stats = get_support_stats()
        st.metric("Tổng ticket", stats['total'])
        st.metric("Mở", stats['open'])
        st.metric("Đóng", stats['closed'])

# TAB 7: Hướng dẫn
with tab7:
    st.header("❓ Hướng dẫn chi tiết")
    
    st.markdown("""
    ## 📱 Cách sử dụng

    ### 1️⃣ Lấy Token Facebook
    1. Vào https://developers.facebook.com/
    2. Tạo App mới (Business type)
    3. Thêm Facebook Login
    4. Vào Graph API Explorer
    5. Chọn Fanpage
    6. Lấy User Access Token với quyền `pages_manage_posts`
    7. Dán vào tab "🔐 Token"

    ### 2️⃣ Đăng bài ngay
    1. Vào tab "📤 Đăng bài"
    2. Chọn Fanpage
    3. Chọn Group(s)
    4. Viết nội dung
    5. Nhấp "📤 Đăng bài ngay"

    ### 3️⃣ Content Rotation
    1. Vào tab "🔄 Content Rotation"
    2. Nhập tên Rotation
    3. Nhập các phiên bản nội dung
    4. Nhấp "➕ Tạo Rotation"

    ### 4️⃣ Lên lịch đăng bài
    1. Vào tab "📅 Lên lịch"
    2. Chọn Fanpage, Group(s)
    3. Chọn giờ đăng
    4. Nhập nội dung
    5. Nhấp "⏰ Lên lịch đăng bài"

    ## ⚠️ Lưu ý quan trọng

    - Fanpage phải là **Admin hoặc thành viên** của Group
    - Token có **hiệu lực nhất định** (vài tháng)
    - Tuân thủ **chính sách của Facebook**
    - Không spam quá nhiều lần
    - Dùng Content Rotation để tránh bị phát hiện

    ## 🔐 Bảo mật

    - Token được lưu cục bộ trên máy
    - Không chia sẻ Token với ai
    - Xóa Token khi không dùng

    ## 📞 Hỗ trợ

    Nếu gặp vấn đề, vào tab "💬 Support" để gửi tin.
    """)

st.markdown("---")
st.markdown("Made with ❤️ for Facebook Group Auto Poster")
