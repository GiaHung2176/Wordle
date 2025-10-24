# 🎮 Wordle Unlimited - Python Edition

## 👨‍💻 Thông tin sinh viên:
- Họ và tên: Trương Gia Hưng  
- Mã số sinh viên:24127392
- Project: Homework 1 - Wordle Unlimited  
- Môn học: Computational Thinking

---

## 🧠 Giới thiệu
Đây là phiên bản **Wordle Unlimited** được lập trình bằng **Python** sử dụng thư viện **Tkinter** để tạo giao diện đồ họa (GUI).  
Người chơi sẽ đoán một từ bí mật gồm **5 chữ cái tiếng Anh** trong tối đa **6 lượt thử**.  
Sau khi kết thúc một vòng, bạn có thể **chơi lại ngay lập tức** với từ mới — đúng như phiên bản “Unlimited”.

---

## 🕹️ Hướng dẫn chơi
1. Nhập một từ tiếng Anh gồm **5 chữ cái** vào ô nhập.  
2. Nhấn **Enter** hoặc nút **Enter** để kiểm tra kết quả.  
3. Quan sát màu sắc của các ô:
   - 🟩 **Xanh lá**: Chữ cái đúng và đúng vị trí.  
   - 🟨 **Vàng**: Chữ cái có trong từ bí mật nhưng sai vị trí.  
   - ⬜ **Xám**: Chữ cái không có trong từ bí mật.  
4. Bạn có **6 lượt đoán** để tìm ra từ đúng.  
5. Nếu đoán đúng, trò chơi sẽ hiển thị thông báo **"Chúc mừng!"**.  
6. Nếu đoán sai sau 6 lượt, chương trình sẽ tiết lộ từ đúng.  
7. Nhấn nút **Play Again** để bắt đầu một vòng chơi mới (Unlimited mode).

---

## ⚙️ I. Hướng dẫn Chạy Mã Nguồn (Bắt buộc)

### 1️⃣ Yêu cầu hệ thống
- Python phiên bản **3.10 hoặc mới hơn**  
- Đã cài sẵn thư viện **Tkinter** (mặc định đi kèm với Python)

### 2️⃣ Cài đặt thư viện cần thiết
Nếu môi trường Python của bạn chưa có Tkinter, hãy cài đặt bằng lệnh:
```bash
pip install tk
