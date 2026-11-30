# Mô Hình Điều Khiển Đèn Tín Hiệu Giao Thông Tại Ngã Tư Bằng Vi Điều Khiển Trong Định Hướng Hệ Thống Giao Thông Thông Minh (ITS)

Dự án xây dựng hệ thống điều khiển đèn tín hiệu giao thông ngã tư 2 trục (**Bắc – Nam `NS`** và **Đông – Tây `EW`**) trên vi điều khiển **Arduino Uno (ATmega328P)**, kết hợp 4 màn hình đếm ngược LED 7 đoạn **TM1637** và hệ thống **12 nút bấm chức năng** (người đi bộ xin đường, điều chỉnh thời gian đèn xanh thích ứng, cảnh báo khẩn cấp, và cưỡng bức ưu tiên giao lộ theo định hướng ITS).

---

## Mục Lục

1. [Cấu Trúc Thư Mục Dự Án](#1-cấu-trúc-thư-mục-dự-án)
2. [Hướng Dẫn Cài Đặt & Chạy Mô Phỏng Trên VS Code (Khuyên Dùng)](#2-hướng-dẫn-cài-đặt--chạy-mô-phỏng-trên-vs-code-khuyên-dùng)
3. [Cách Chạy Nhanh Trực Tiếp Trên Trình Duyệt Web (Không Cần Cài Đặt)](#3-cách-chạy-nhanh-trực-tiếp-trên-trình-duyệt-web-không-cần-cài-đặt)
4. [Hướng Dẫn Thao Tác & Kiểm Tra Các Nút Chức Năng](#4-hướng-dẫn-thao-tác--kiểm-tra-các-nút-chức-năng)
5. [Sơ Đồ Phân Bổ Chân Vi Điều Khiển (Arduino Uno)](#5-sơ-đồ-phân-bổ-chân-vi-điều-khiển-arduino-uno)

---

## 1. Cấu Trúc Thư Mục Dự Án

```text
CDHTGT/
├── src/
│   └── main.cpp           # Mã nguồn chính (FSM chuyển pha, chống dội phím millis(), hiển thị TM1637)
├── diagram.json           # Sơ đồ nguyên lý & bố trí linh kiện mô phỏng Wokwi
├── platformio.ini         # Cấu hình biên dịch PlatformIO cho Arduino Uno & thư viện TM1637
├── wokwi.toml             # Cấu hình đường dẫn nạp firmware (.pio/firmware.hex) cho Wokwi
├── copy_firmware.py       # Script tự động đồng bộ file firmware sau khi biên dịch
└── CDHTGT.code-workspace  # File cấu hình không gian làm việc VS Code
```

---

## 2. Hướng Dẫn Cài Đặt & Chạy Mô Phỏng Trên VS Code (Khuyên Dùng)

### Bước 1: Chuẩn bị công cụ
1. Cài đặt **[Visual Studio Code](https://code.visualstudio.com/)** và **[Git](https://git-scm.com/)**.
2. Mở VS Code, nhấn `Ctrl + Shift + X` để mở tab **Extensions**, tìm và cài đặt **2 tiện ích mở rộng**:
   - **PlatformIO IDE** (`platformio.platformio-ide`) — dùng để biên dịch mã nguồn C++/Arduino.
   - **Wokwi Simulator** (`wokwi.wokwi-vscode`) — dùng để mở sơ đồ mạch `diagram.json` và mô phỏng trực quan.

### Bước 2: Tải dự án về máy
Mở Terminal (hoặc Command Prompt / PowerShell) và chạy lệnh:

```bash
git clone https://github.com/RyO-HTP/CDHTGT.git
cd CDHTGT
code .
```

*(Hoặc tải file **Download ZIP** trên trang GitHub này, giải nén ra thư mục bất kỳ như `D:\CDHTGT` rồi vào VS Code chọn **File → Open Folder...** trỏ tới thư mục vừa giải nén).*

### Bước 3: Kích hoạt License miễn phí cho Wokwi Simulator *(chỉ cần làm 1 lần đầu)*
1. Trong VS Code, nhấn phím **`F1`** (hoặc tổ hợp **`Ctrl + Shift + P`**).
2. Gõ và chọn lệnh: **`Wokwi: Request a New License`**.
3. Trình duyệt web sẽ mở trang cấp quyền miễn phí của Wokwi → nhấn nút xác nhận để kích hoạt tự động.
   > **Lưu ý:** Nếu trình duyệt không tự mở lại VS Code, hãy copy đoạn mã *License Key* hiển thị trên trang web, quay lại VS Code nhấn `Ctrl + Shift + P` → chọn **`Wokwi: Manually Enter License Key`** → dán mã key vào và nhấn `Enter`.

### Bước 4: Biên dịch Firmware (`firmware.hex`)
1. Chờ khoảng 10–20 giây ở lần mở đầu tiên để **PlatformIO** tự động tải gói toolchain AVR và thư viện `TM1637`.
2. Nhấn vào biểu tượng dấu tích **`✓` (PlatformIO: Build)** trên thanh trạng thái màu xanh ở cạnh dưới cùng cửa sổ VS Code *(hoặc nhấn phím tắt `Ctrl + Alt + B`)*.
3. Khi cửa sổ Terminal báo **`[SUCCESS]`**, file thực thi `.pio/firmware.hex` và `.pio/firmware.elf` đã được tạo tự động.

   > **Xử lý tự động lỗi đường dẫn dài trên Windows:** File `platformio.ini` và `copy_firmware.py` đã được cấu hình sẵn để tránh giới hạn 260 ký tự (`MAX_PATH`) của Windows dù đặt dự án trong thư mục có tên tiếng Việt dài.

### Bước 5: Mở sơ đồ mạch và chạy thử thực tế
1. Trong thanh quản lý file bên trái (**Explorer**), nhấp chuột vào file **`diagram.json`**.
2. Giao diện sơ đồ mạch ngã tư (Arduino Uno, 12 đèn LED giao thông, 4 màn hình 7 đoạn và 12 nút nhấn) sẽ hiện ra.
3. Nhấn nút tròn màu xanh lá **`▶` (Start Simulation)** ở góc trên bên trái màn hình sơ đồ:
   - **2 giây đầu tiên:** Cả 4 màn hình hiển thị **`8888`** để kiểm tra toàn bộ thanh LED hoạt động tốt.
   - **Từ giây thứ 3:** Hệ thống bắt đầu chu kỳ tự động (**NS Xanh 30s – EW Đỏ 33s**).
   - Dùng chuột **nhấp trực tiếp vào các nút bấm trên sơ đồ** để kiểm tra từng kịch bản điều khiển bên dưới.

---

## 3. Cách Chạy Nhanh Trực Tiếp Trên Trình Duyệt Web (Không Cần Cài Đặt)

Trong trường hợp chấm bài nhanh mà không muốn cài đặt PlatformIO/VS Code trên máy:

1. Truy cập trình mô phỏng trực tuyến: **[https://wokwi.com/projects/new/arduino-uno](https://wokwi.com/projects/new/arduino-uno)**
2. Ở tab **`sketch.ino`**: Xóa nội dung mặc định, copy toàn bộ nội dung file [`src/main.cpp`](./src/main.cpp) trên kho lưu trữ này dán vào.
3. Ở tab **`diagram.json`**: Xóa nội dung mặc định, copy toàn bộ nội dung file [`diagram.json`](./diagram.json) dán vào.
4. Chuyển sang tab **`Library Manager`** → nhấn nút dấu cộng **`+`** → gõ tìm **`TM1637`** và chọn thư viện **TM1637** *(tác giả Avishay Orpaz)*.
5. Nhấn nút **`▶` (Start the simulation)** màu xanh lá để chạy ngay trên trình duyệt.

---

## 4. Hướng Dẫn Thao Tác & Kiểm Tra Các Nút Chức Năng

Khi mô phỏng đang chạy, có thể nhấn thử bất kỳ nút nào ở bất kỳ thời điểm nào (hệ thống xử lý chống dội phím `50ms` không chặn bằng `millis()` nên phản hồi ngay lập tức):

| Nhãn nút trên sơ đồ | Vị trí trên mạch | Kịch bản kiểm tra & Kết quả mong đợi |
| :--- | :--- | :--- |
| **`DI BO N / S / W / E`** *(Xanh dương)* | 4 góc ngã tư | **Xin qua đường cho người đi bộ:**<br>• Nếu bấm lúc đang **Đèn Xanh**: chuyển sang **5 giây Đèn Vàng** cảnh báo giảm tốc, sau đó bật **Đèn Đỏ cả 4 hướng trong 10 giây**.<br>• Nếu bấm lúc đang **Đèn Vàng**: vào thẳng **10 giây Toàn Đỏ**.<br>• Hết 10 giây: tự động chuyển quyền Đèn Xanh sang trục kế tiếp (`resumePhase`). |
| **`NS +5s`** / **`NS -5s`** *(Xanh / Vàng)* | Cụm nút bên phải Uno | **Tăng / giảm thời gian Xanh trục Bắc – Nam** thêm hoặc bớt `5 giây` (giới hạn an toàn từ `10s` đến `60s`). Áp dụng mượt vào đầu chu kỳ Xanh tiếp theo để không làm nhảy số đột ngột khi xe đang chạy. |
| **`EW +5s`** / **`EW -5s`** *(Xanh / Vàng)* | Cụm nút bên phải Uno | **Tăng / giảm thời gian Xanh trục Đông – Tây** thêm hoặc bớt `5 giây` (giới hạn từ `10s` đến `60s`), tự động cộng/trừ tương ứng vào thời gian Đèn Đỏ chờ của trục Bắc – Nam ở chu kỳ kế tiếp. |
| **`KHAN CAP`** *(Đỏ)* | Cụm nút bên phải Uno | **Chế độ cảnh báo khẩn cấp / ban đêm:** Cả 4 hướng nhấp nháy **Đèn Vàng** cùng ký hiệu `----` trên 4 màn hình theo chu kỳ `0.5 giây`. Bấm lại một lần nữa để thoát. |
| **`DO LUON`** *(Đỏ)* | Cụm nút bên phải Uno | **Cưỡng bức khóa Đỏ toàn ngã tư:** Bấm 1 lần, cả 4 hướng lập tức sáng **Đèn Đỏ** liên tục, dừng đếm ngược, 4 màn hình hiển thị `----` đứng yên. |
| **`XANH LUON`** *(Xanh lá)* | Cụm nút bên phải Uno | **Cưỡng bức ưu tiên luồng ("Làn sóng xanh"):**<br>• **Bấm lần 1:** Ưu tiên trục **NS Xanh – EW Đỏ** liên tục, màn hình hiện `----`.<br>• **Bấm thêm lần nữa:** Đảo quyền ưu tiên sang trục **EW Xanh – NS Đỏ** (đảm bảo an toàn chống xung đột giao cắt vuông góc). |
| **`BINH THUONG`** *(Xanh dương)* | Cụm nút bên phải Uno | **Khôi phục tự động:** Bấm 1 lần để thoát khỏi chế độ `DO LUON`, `XANH LUON`, `KHAN CAP` hoặc `DI BO`, đưa ngã tư quay lại chu kỳ đếm ngược bình thường ngay lập tức. |

---

## 5. Sơ Đồ Phân Bổ Chân Vi Điều Khiển (Arduino Uno)

Để kết nối đủ 12 đèn LED, 4 màn hình LED 7 đoạn TM1637 và 12 nút nhấn trên đúng 20 chân I/O của Arduino Uno mà không cần IC mở rộng:
- Các đèn cùng trục (`N` & `S`, `E` & `W`) đấu song song.
- 4 nút người đi bộ đấu song song về chân `A2` (mạch `INPUT_PULLUP` tích cực mức thấp `LOW`).
- 4 module TM1637 dùng chung đường xung nhịp **`CLK` tại chân `3`** và tách riêng 4 đường dữ liệu **`DIO`**.

| Linh kiện | Chân Arduino Uno | Ghi chú |
| :--- | :---: | :--- |
| Cụm đèn Trục Bắc – Nam (`Red1`, `Yellow1`, `Green1`) | `13`, `12`, `11` | Điều khiển đồng thời hướng Bắc & Nam |
| Cụm đèn Trục Đông – Tây (`Red2`, `Yellow2`, `Green2`) | `10`, `9`, `8` | Điều khiển đồng thời hướng Đông & Tây |
| Xung nhịp chung 4 màn hình TM1637 (`CLK`) | `3` | Dùng chung cho cả `tm_n`, `tm_s`, `tm_w`, `tm_e` |
| Dữ liệu 4 màn hình TM1637 (`DIO` của N, S, W, E) | `2`, `4`, `6`, `A0` | Truyền dữ liệu riêng từng màn hình |
| 4 Nút Người đi bộ (`DI BO N/S/W/E`) | `A2` | `INPUT_PULLUP` (nhấn = `LOW`) |
| Nút Khẩn cấp (`KHAN CAP`) | `A3` | `INPUT_PULLUP` (nhấn = `LOW`) |
| Nút Tăng / Giảm Xanh NS (`NS +5s`, `NS -5s`) | `A4`, `A5` | `INPUT_PULLUP` (nhấn = `LOW`) |
| Nút Tăng / Giảm Xanh EW (`EW +5s`, `EW -5s`) | `0`, `1` | `INPUT_PULLUP` (nhấn = `LOW`) |
| Nút Đèn Đỏ luôn (`DO LUON`) | `5` | `INPUT_PULLUP` (nhấn = `LOW`) |
| Nút Đèn Xanh luôn (`XANH LUON`) | `7` | `INPUT_PULLUP` (nhấn = `LOW`) |
| Nút Trở lại bình thường (`BINH THUONG`) | `A1` | `INPUT_PULLUP` (nhấn = `LOW`) |
