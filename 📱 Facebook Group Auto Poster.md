# 📱 Facebook Group Auto Poster

Tool tự động đăng bài lên Facebook Group dưới danh nghĩa Fanpage.

## ✨ Tính năng

✅ Quản lý Token Facebook  
✅ Đăng bài ngay lập tức  
✅ Content Rotation (tránh spam)  
✅ Lên lịch đăng bài tự động  
✅ Lưu lịch sử bài viết  
✅ Hệ thống Support 24/7  
✅ Giao diện Streamlit dễ sử dụng  

## 🚀 Cách chạy (Localhost)

```bash
# 1. Cài đặt thư viện
pip install -r requirements.txt

# 2. Chạy ứng dụng
streamlit run app.py

# 3. Mở trình duyệt
http://localhost:8501
```

## 📤 Deploy lên Render

### Bước 1: GitHub
1. Tạo repository: `fb-group-auto-poster`
2. Upload tất cả file
3. Commit changes

### Bước 2: Render
1. Vào https://render.com
2. Sign up with GitHub
3. Tạo Web Service
4. Chọn repository
5. Điền:
   - Name: `fb-auto-poster`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `streamlit run app.py --server.port=$PORT --server.address=0.0.0.0`
6. Deploy

### Bước 3: Truy cập
- URL: `https://fb-auto-poster-xxx.onrender.com`

## 📋 Các tab

| Tab | Mô tả |
|-----|-------|
| 🔐 Token | Quản lý Facebook Token |
| 📤 Đăng bài | Đăng bài ngay lập tức |
| 🔄 Content Rotation | Tạo nội dung đa dạng |
| 📅 Lên lịch | Lên lịch đăng bài |
| 📊 Lịch sử | Xem lịch sử bài viết |
| 💬 Support | Hệ thống support |
| ❓ Hướng dẫn | Hướng dẫn chi tiết |

## 🔐 Lấy Token Facebook

1. Vào https://developers.facebook.com/
2. Tạo App mới (Business type)
3. Thêm Facebook Login
4. Vào Graph API Explorer
5. Chọn Fanpage
6. Lấy User Access Token với quyền `pages_manage_posts`
7. Dán vào tab "🔐 Token"

## ⚠️ Lưu ý

- Fanpage phải là **Admin hoặc thành viên** của Group
- Token có **hiệu lực nhất định** (vài tháng)
- Tuân thủ **chính sách của Facebook**
- Không spam quá nhiều lần

## 📁 Cấu trúc file

```
facebook-group-poster-final/
├── app.py                    (Giao diện chính)
├── auth.py                   (Quản lý Token)
├── facebook_api.py           (Facebook API)
├── database.py               (Database)
├── scheduler.py              (Lên lịch)
├── content_rotator.py        (Content Rotation)
├── support.py                (Support)
├── requirements.txt          (Thư viện)
├── Procfile                  (Render config)
├── runtime.txt               (Python version)
├── .streamlit/config.toml    (Streamlit config)
├── .gitignore                (Git ignore)
└── README.md                 (Hướng dẫn này)
```

## 💡 Mẹo

- Dùng Content Rotation để tránh spam
- Lên lịch vào giờ cao điểm
- Thêm ảnh để tăng engagement
- Kiểm tra lịch sử để xem kết quả

## 📞 Hỗ trợ

Nếu gặp vấn đề, kiểm tra:
1. Token Facebook có đúng không
2. Fanpage có phải Admin/thành viên của Group không
3. Internet connection
4. Log trong console

---

**Chúc bạn sử dụng vui vẻ!** 🎉
