# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Antigravity (Gemini) | (Sinh viên bổ sung link chia sẻ nếu nộp trực tuyến) | Hỗ trợ kiểm tra trường hợp biên, hoàn thiện Phần 2 (`tram_sac.py`, `tien_sac.py`, `do_hieu_nang.py`, `main.py`, `bo_phien_xong`) và đối chiếu yêu cầu SRS |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | `ds = [{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 20, "trang_thai": "xong"}, {"bien_so": "51K-333.33", "kwh": 15, "trang_thai": "dang_sac"}]` → trả về `45`; với `[]` → trả về `0`. | Kết quả chính xác với mọi đầu vào (kể cả rỗng), không sửa dữ liệu gốc, mã ngắn gọn và chạy O(n). |
| ai_bo_phien_xong | Sửa | Với cùng `ds` gồm 2 phiên `"xong"` đứng liền nhau ở trên: `ai_bo_phien_xong(ds)` trả về `[51K-222.22 (xong), 51K-333.33 (dang_sac)]` (bỏ sót `51K-222.22`) và làm độ dài `ds` gốc bị giảm từ 3 xuống 2. Bản sửa `bo_phien_xong(ds)` trả đúng `[51K-333.33 (dang_sac)]` và giữ nguyên `len(ds) == 3`. | Xoá phần tử bằng `remove` ngay trong vòng lặp `for` gây lỗi bỏ sót phần tử liền kề, làm thay đổi đầu vào và có độ phức tạp O(n²); cần sửa bằng list comprehension tạo danh sách mới chạy O(n). |
| ai_dem_luot | Loại bỏ | Đo với danh sách gồm các biển số khác nhau: `n = 2000` mất `101.3 ms`, tăng gấp đôi lên `n = 4000` mất `566.9 ms` (tăng > 5 lần). | Dù cho kết quả đúng trên dữ liệu nhỏ, thuật toán có độ phức tạp O(n²) do lặp lại `[cap[0] for cap in ket_qua]` và `ds_bien_so.count(bs)` ở từng phần tử, không phù hợp khi lượng phiên sạc lớn; nên loại bỏ và thay bằng cách đếm O(n) (dùng bảng băm `dict` khi không bị ràng buộc C-03). |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

Trong quá trình kiểm chứng Phần 2 bằng các trường hợp biên, mình đã tự kiểm tra và xử lý triệt để ba tình huống biên dễ gây lỗi nếu viết theo cách thông thường:

1. **Đếm xe ưu tiên liên tiếp trong `TramSac.goi_xe` khi hàng thường trống rồi mới có xe:** Nếu kiểm tra điều kiện bằng `self._lien_tiep == TOI_DA_UU_TIEN_LIEN_TIEP`, giả sử trạm gọi liên tiếp 4 xe ưu tiên lúc hàng thường đang rỗng (`_lien_tiep` tăng lên 4), sau đó một xe thường và một xe ưu tiên cùng đến thì điều kiện `== 3` sẽ sai và tiếp tục bỏ quên xe thường. Thay bằng `self._lien_tiep >= TOI_DA_UU_TIEN_LIEN_TIEP` khắc phục hoàn toàn lỗi này.
2. **Kiểm tra dữ liệu `pin_text` và `kwh_text`:** Trong Python, `isinstance(True, int)` trả về `True` và `int("1_5")` hợp lệ thành `15`. Mình đã thử các giá trị biên `""`, `"-1"`, `"101"`, `"15.5"`, `"abc"`, `True`, `False`, `"0"`, `"19"`, `"20"`, `"100"` để đảm bảo `xe_den` và chức năng 9 chỉ chấp nhận số nguyên hợp lệ đúng miền quy định và luôn báo đúng thông báo `ValueError`.
3. **Hiển thị `Lịch sạc:` ở chức năng 5–8 trong `main.py`:** Theo mục 3.2 SRS, chức năng 5–8 phải in thêm `Lịch sạc: <ds>` ngoại trừ khi báo `"Lỗi: Biển số không hợp lệ"` hoặc `"Lỗi: Xe đã có lịch sạc"`. Với chức năng 6 khi biển số hợp lệ nhưng không có lịch (`"Lỗi: Không có lịch của xe này"`), chương trình vẫn phải in dòng `Lịch sạc: <ds>`; điều này đã được kiểm thử bằng kịch bản nhập liệu tổng hợp chạy qua `subprocess` trên `main.py`.
