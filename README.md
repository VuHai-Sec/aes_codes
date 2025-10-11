# Hướng dẫn sử dụng Mã hóa và Giải mã AES
## 1. Mã hóa và Giải mã AES-ECB dùng thư viện có sẵn của Python
**Yêu cầu: Cài python-cryptodome**

### Hướng dẫn sử dụng

Khi chạy chương trình, bạn sẽ được nhắc nhập các tham số sau:

1.  **Enter key size (128/192/256):**
    * Nhập kích thước khóa mong muốn, ví dụ: **128**.
2.  **Enter key, less or equal to 128 bits:**
    * Nhập khóa bí mật với kích cỡ nhỏ hơn hoặc bằng 128-bit (*16 bytes*).
    * *Ví dụ:* `thisis16keybytes` (16 ký tự).
3.  **Enter plaintext, exactly 128 bits:**
    * Nhập văn bản gốc cần mã hóa. Văn bản này phải **chính xác 128 bit (16 ký tự)**.
    * *Ví dụ:* `PTITISBESTUNI` (16 ký tự).

### Kết quả đầu ra

Chương trình sẽ hiển thị:

* **Ciphertext in raw bytes:** Văn bản mã hóa (ciphertext) dưới dạng byte thô (raw bytes), thường được hiển thị dưới dạng chuỗi byte (ví dụ: `b'\xa1\x16...'`).
* **Decrypted:** Kết quả sau khi giải mã (plaintext), xác nhận quá trình giải mã đã thành công.

---

## 2. Phiên bản 2: Mã hóa và giải mã AES_ECB không dùng thư viện có sẵn (Ảnh 2)

Chương trình cho phép tạo ra các đầu ra mã hóa ở định dạng **Hexadecimal (Hex)** và **Base64** và cho phép bạn chọn giữa Mã hóa hoặc Giải mã.


### Hướng dẫn sử dụng

Khi chạy chương trình, bạn sẽ được nhắc nhập các tham số sau:

1.  **Enter your choice: [1] Encrypt [2] Decrypt:**
    * Nhập **1** để Mã hóa (Encrypt) hoặc **2** để Giải mã (Decrypt).
2.  **Enter key, must be 128 bit (16 characters):**
    * Nhập khóa bí mật **chính xác 16 ký tự** (128 bit).
    * *Ví dụ: * `PTIT_CTF2025_KEY` (16 ký tự).
3.  **Enter plaintext/ciphertext, must be 128 bit:**
    * Nhập văn bản độ dài 128 bit (**16 ký tự**) hoặc ciphertext dạng base64.
    * *Ví dụ: * `PTITISBESTUNI` (cần phải là 16 ký tự).

### Kết quả đầu ra

Với chế độ **Mã hoá**, chương trình sẽ hiển thị văn bản mã hóa (ciphertext) ở hai định dạng phổ biến:

* **Hex value:** Văn bản mã hóa dưới dạng chuỗi Hexadecimal (ví dụ: `0x52d5c16618e3e76da0cbab8fffa3f709`).
* **Base64 value:** Văn bản mã hóa được mã hóa Base64 (ví dụ: `b'utXBzhjj522gy6uP/6P3CQ=='`)

Với chế độ giải mã, chương trình hiển thị bản rõ (plaintext) 
---
