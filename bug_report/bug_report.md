# BÁO CÁO LỖI API HỆ THỐNG SUT (HW06 BUG REPORT)

**Sinh viên:** Trần Gia Cường — **MSSV:** `23120225`  
**Công cụ kiểm thử:** Postman Collection v2.1 + Newman `6.2.3` (`newman-reporter-htmlextra`)  
**Tổng hợp kết quả chạy:** `44` requests, `47` assertions (`33` passed, `14` failed — **toàn bộ 14 failed assertions đều phản ánh 8 lỗi thật trên SUT**).

---

## DANH SÁCH 8 LỖI THẬT PHÁT HIỆN ĐƯỢC

| Bug ID | API | Mức độ | Tóm tắt lỗi | TC phát hiện | Trạng thái GitHub Issue |
| :--- | :--- | :---: | :--- | :--- | :---: |
| **BUG-API1-01** | `PUT /api/users/me` | **Critical** | Cho phép leo thang đặc quyền `role: "admin"` từ client (`SEC-06`) | `TC-API1-26`, `TC-API1-36` | [#141](https://github.com/SoftwareTesting-Group13/eshop-sut-homework/issues/141) |
| **BUG-API1-02** | `PUT /api/users/me` | **Medium** | Thiếu validate server-side cho SĐT (`0...`, 10–11 số) và `name` rỗng (`FR-04`) | `TC-API1-03, 05, 06, 08` | [#147](https://github.com/SoftwareTesting-Group13/eshop-sut-homework/issues/147) |
| **BUG-API1-03** | `GET /api/users/me` | **High** | Trả về trường `password` plaintext trong JSON response (`SEC-01`) | `TC-API1-39` | [#142](https://github.com/SoftwareTesting-Group13/eshop-sut-homework/issues/142) |
| **BUG-API2-01** | `POST /api/apply-coupon` | **Critical** | Sai công thức phần trăm `total_amount * (1 - discount_value)` khiến `SAVE10` tăng giá lên 10 lần (`5,000,000 ₫`) | `TC-API2-01` | [#143](https://github.com/SoftwareTesting-Group13/eshop-sut-homework/issues/143) |
| **BUG-API2-02** | `POST /api/apply-coupon` | **Medium** | So sánh `total_amount > min_order_amount` thay vì `>=` theo C3 (`300,000` bị từ chối) | `TC-API2-03` | [#148](https://github.com/SoftwareTesting-Group13/eshop-sut-homework/issues/148) |
| **BUG-API2-03** | `POST /api/apply-coupon` | **High** | Thiếu middleware JWT (`C4` / `SEC-02`) và tin tưởng `user_id` từ body (`IDOR`, lách giới hạn `C5`) | `TC-API2-23`, `TC-API2-37` | [#144](https://github.com/SoftwareTesting-Group13/eshop-sut-homework/issues/144) |
| **BUG-API3-01** | `PUT /api/admin/orders/:id/status` | **Critical** | Thiếu kiểm tra `role === 'admin'` (`SEC-03`), user thường đổi được trạng thái đơn | `TC-API3-36` | [#145](https://github.com/SoftwareTesting-Group13/eshop-sut-homework/issues/145) |
| **BUG-API3-02** | `PUT /api/admin/orders/:id/status` | **High** | Cho phép chuyển trạng thái bất hợp lệ từ trạng thái kết thúc `canceled -> delivered` (`FR-10`) | `TC-API3-37` | [#146](https://github.com/SoftwareTesting-Group13/eshop-sut-homework/issues/146) |

---

## CHI TIẾT KỸ THUẬT TỪNG LỖI (`server.js`)

1. **BUG-API1-01 (`server.js:124-127`):** `if (role) { query += ", role = ?"; params.push(role); }` cho phép user thường tự nâng quyền thành `admin`.
2. **BUG-API1-02 (`server.js:118-135`):** Không kiểm tra regex SĐT `^0[0-9]{9,10}$` hay `name.trim().length > 0`.
3. **BUG-API1-03 (`server.js:113`):** `SELECT * FROM users WHERE id = ?` trả thẳng cả cột `password` cho client.
4. **BUG-API2-01 (`server.js:399-401`):** `discount_amount = Math.floor(total_amount * (1 - coupon.discount_value))` khi `discount_value = 10` ra `-4,500,000`.
5. **BUG-API2-02 (`server.js:379`):** `if (total_amount > coupon.min_order_amount)` sai điều kiện biên `>=` của C3.
6. **BUG-API2-03 (`server.js:363, 386`):** Không dùng `authenticateToken` và lấy `user_id` từ `req.body`.
7. **BUG-API3-01 (`server.js:525`):** Chỉ gắn `authenticateToken` mà không kiểm tra `req.user.role === 'admin'`.
8. **BUG-API3-02 (`server.js:550-551`):** `if (currentStatus === "canceled" && status === "delivered") isValidTransition = true;` vi phạm State Machine FR-10.

