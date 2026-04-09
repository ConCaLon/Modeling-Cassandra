# Dự án: Data Modeling với Apache Cassandra và Python ETL

## Tổng quan dự án (Project Overview)
Trong dự án này, chúng ta sẽ áp dụng các kỹ thuật lập mô hình dữ liệu (Data Modeling) với cơ sở dữ liệu NoSQL **Apache Cassandra** và xây dựng một luồng dữ liệu ETL bằng **Python** [2, 3]. 

Mục tiêu của dự án là thiết kế một mô hình dữ liệu tối ưu hóa cho các truy vấn cụ thể, nhằm giúp đội ngũ phân tích tìm hiểu thói quen nghe nhạc và lịch sử hoạt động của người dùng trên một ứng dụng phát nhạc trực tuyến [2, 3].

## Yêu cầu nghiệp vụ và Truy vấn phân tích (Business Requirements)
Trong Apache Cassandra, việc lập mô hình dữ liệu bắt buộc phải xoay quanh các câu truy vấn (Query-first design). Mô hình của dự án này được thiết kế chuyên biệt để trả lời 3 câu hỏi kinh doanh cốt lõi sau [2, 3]:

1. Lấy thông tin chi tiết của một bài hát đã được nghe trong lịch sử ứng dụng âm nhạc trong một phiên (session) cụ thể [2, 3].
2. Lấy danh sách các bài hát được phát bởi một người dùng trong một phiên cụ thể trên ứng dụng [2, 3].
3. Lấy thông tin của tất cả những người dùng trong lịch sử ứng dụng đã nghe một bài hát cụ thể [2, 3].

## Quy trình ETL (ETL Pipeline)
Luồng dữ liệu ETL (Extract, Transform, Load) sẽ thực hiện các bước sau:
1. **Extract:** Xử lý và đọc toàn bộ các file dữ liệu thô (raw data) ghi lại nhật ký hoạt động của người dùng trên ứng dụng.
2. **Transform:** Làm sạch dữ liệu, chuẩn hóa định dạng và trích xuất các thông tin cần thiết (như `session_id`, `user_id`, `song_title`, v.v.) để chuẩn bị nạp vào các bảng.
3. **Load:** Nạp dữ liệu đã xử lý vào các bảng Apache Cassandra tương ứng với từng câu truy vấn đã được mô hình hóa ở trên.

## Yêu cầu hệ thống (Prerequisites)
- **Python 3.x**
- Cài đặt thư viện Python: `cassandra-driver`, `pandas`
- Hệ quản trị cơ sở dữ liệu **Apache Cassandra** (có thể chạy qua Docker hoặc cài đặt trực tiếp trên máy).

## Hướng dẫn chạy dự án (Runbook)

### Bước 1: Khởi động Apache Cassandra
Đảm bảo rằng máy chủ Apache Cassandra của bạn đang chạy ở môi trường Localhost. Nếu bạn sử dụng Docker, hãy khởi động container Cassandra:
```bash
docker run --name cassandra-local -p 9042:9042 -d cassandra:latest
Bước 2: Cài đặt các thư viện cần thiết
Chạy lệnh sau để cài đặt các gói thư viện Python:
pip install -r requirements.txt
Bước 3: Chạy luồng ETL
Chạy file script chính của dự án để tự động khởi tạo không gian làm việc (Keyspace), tạo các bảng (Tables) và thực thi luồng ETL để nạp dữ liệu:
python etl_pipeline.py
Bước 4: Kiểm tra dữ liệu
Sau khi luồng ETL chạy xong, bạn có thể kết nối vào Cassandra bằng công cụ CQLSH hoặc chạy file test để xác nhận dữ liệu đã được nạp thành công và các câu truy vấn trả về kết quả chính xác theo yêu cầu.