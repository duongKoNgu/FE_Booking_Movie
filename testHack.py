import requests
import concurrent.futures
import time

# Cấu hình API Login của bạn
URL = "http://localhost:8080/api/auth/login"
PAYLOAD = {
    "email": "admin@gmail.com",
    "password": "123"
}
HEADERS = {
    "Content-Type": "application/json"
}

# Hàm thực hiện 1 request
def send_request(req_id):
    try:
        response = requests.post(URL, json=PAYLOAD, headers=HEADERS, timeout=5)
        
        # Phân tích mã trạng thái (Status Code) trả về
        if response.status_code == 200:
            print(f"[{req_id:02d}] 🟢 Thành công (200 OK)")
        elif response.status_code == 401:
            print(f"[{req_id:02d}] 🔵 Sai tài khoản/mật khẩu (401 Unauthorized)")
        elif response.status_code == 429:
            print(f"[{req_id:02d}] 🔴 BỊ GATEWAY CHẶN! (429 Too Many Requests)")
        else:
            print(f"[{req_id:02d}] ⚪ Mã lỗi khác: {response.status_code}")
    except Exception as e:
        print(f"[{req_id:02d}] ❌ Lỗi kết nối: {e}")

def main():
    # Số lượng request muốn bắn cùng lúc (Gọi 20 lần để vượt ngưỡng burstCapacity = 10)
    total_requests = 20 
    
    print(f"🚀 Bắt đầu bắn {total_requests} request CÙNG LÚC vào {URL}...\n")
    start_time = time.time()
    
    # Sử dụng ThreadPoolExecutor để chạy đa luồng (Multi-threading)
    # max_workers=20 nghĩa là mở 20 luồng gửi request song song với nhau
    with concurrent.futures.ThreadPoolExecutor(max_workers=total_requests) as executor:
        # Kích hoạt tất cả luồng chạy cùng lúc
        futures = [executor.submit(send_request, i) for i in range(1, total_requests + 1)]
        # Đợi tất cả chạy xong
        concurrent.futures.wait(futures)
        
    end_time = time.time()
    print(f"\n⏱️ Hoàn thành test trong: {end_time - start_time:.3f} giây.")

if __name__ == "__main__":
    main()