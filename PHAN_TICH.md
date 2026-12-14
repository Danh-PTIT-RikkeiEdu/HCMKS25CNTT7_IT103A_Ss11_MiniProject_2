# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** (Sinh viên tự điền)
- **Lớp:** (Sinh viên tự điền)
- **Link repository:** (Sinh viên tự điền)
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Intel(R) Core(TM) i7-10750H CPU @ 2.60GHz, Windows 11, Python 3.15.2

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | `LinkedQueue` (danh sách liên kết đơn có `head`, `tail`, `_size`) | `enqueue`: O(1); `dequeue`: O(1); `size`: O(1); kiểm tra trùng khi `xe_den`: O(n) | Đảm bảo vào trước ra trước (FIFO) với thao tác thêm cuối và lấy đầu đều O(1), tuân thủ ràng buộc tự cài bằng `Node` (C-02). | Python `list` với `append` / `pop(0)` vì `pop(0)` phải dịch toàn bộ phần tử còn lại sang trái nên tốn O(n). |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` (`hang_uu_tien`, `hang_thuong`) kèm biến đếm `_lien_tiep` | `goi_xe`: O(1); `so_xe_cho`: O(1) | Tách riêng hai mức ưu tiên giúp giữ đúng thứ tự FIFO trong từng hàng và dễ chèn 1 xe thường sau tối đa 3 xe ưu tiên để tránh bỏ đói xe thường. | Một hàng đợi duy nhất rồi duyệt tìm xe pin < 20% (tốn O(n) mỗi lần gọi), hoặc heap ưu tiên theo % pin (dễ làm xe pin cao chờ vô hạn). |
| Xe rời hàng chờ (FR-07) | `LinkedQueue.roi_hang` duyệt bằng cặp con trỏ `prev`, `current` | `roi_hang`: O(n) | Cho phép gỡ node bất kỳ (đầu, giữa, cuối, duy nhất) chỉ bằng cập nhật liên kết con trỏ mà không phải cấp phát mảng mới hay dịch phần tử. | Mảng (`list.remove`) phải vừa tìm O(n) vừa dịch toàn bộ phần tử sau nó; hoặc dùng `dict`/`set` (bị cấm bởi C-03). |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | `list` (`ds_lich`) + hai `LinkedStack` (`_lich_su`, `_lam_lai`) | `push`/`pop`/`clear`: O(1); `dat_lich`/`huy_lich`: O(n); `hoan_tac`: O(1) với đặt, O(n) với huỷ | Cơ chế Hoàn tác/Làm lại mang bản chất vào sau ra trước (LIFO), khớp hoàn toàn với ngăn xếp; `ds_lich` dùng `list` giúp giữ thứ tự lượt sạc và chèn lại đúng `vi_tri` khi hoàn tác huỷ. | Lưu bản sao toàn bộ `ds_lich` sau mỗi thao tác (snapshot) vì tốn O(n) bộ nhớ và O(n) thời gian sao chép cho mỗi thao tác. |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` (`gan_day`) | `append`: O(1) | Tự động loại bỏ phần tử cũ nhất khi vượt quá 5 phần tử trong O(1), luôn giữ đúng thứ tự cũ trước – mới sau. | Python `list` kết hợp `pop(0)` khi vượt 5 phần tử vì phải quản lý kích thước thủ công và tốn thao tác dịch phần tử. |
| Tính tiền theo bậc (FR-08) | Đệ quy trên danh sách bậc giá `bang_gia` (mỗi bậc `(giới_hạn, đơn_giá)`) | `tien_sac`: O(k) với k là số bậc giá | Tổng quát cho mọi bảng giá có số bậc bất kỳ mà không dùng vòng lặp hay hàm gộp, tuân thủ đúng ràng buộc FR-08. | Viết `if/elif` cứng theo 3 bậc mặc định (không chạy được với bảng giá khác) hoặc dùng vòng lặp `for`/`while` (vi phạm FR-08). |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Chỉ tạo một `Node` mới, gắn trực tiếp vào `tail.next`, cập nhật `tail` và tăng `_size` mà không cần duyệt hàng. |
| LinkedQueue.dequeue | O(1) | Chỉ lấy giá trị tại `head`, dời `head` sang `head.next` (đặt `tail = None` nếu rỗng) và giảm `_size`. |
| LinkedQueue.roi_hang | O(n) | Trong trường hợp xấu nhất phải duyệt tuyến tính qua toàn bộ n node (phần tử ở cuối hàng hoặc không tồn tại). |
| LichSac.huy_lich | O(n) | Cần tìm vị trí biển số trong `ds_lich` bằng `index` (O(n)) rồi xoá tại vị trí đó bằng `pop(vi_tri)` khiến các phần tử sau dịch trái (O(n)). |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Khi hoàn tác thao tác huỷ ở đầu danh sách (`vi_tri = 0`), `ds_lich.insert(vi_tri, bien_so)` phải dịch toàn bộ n phần tử sang phải. |
| TramSac.xe_den | O(n) | Cần duyệt tuyến tính qua cả `hang_uu_tien` và `hang_thuong` để kiểm tra biển số trùng lặp trước khi `enqueue` O(1). |
| TramSac.goi_xe | O(1) | Chỉ kiểm tra trạng thái rỗng, gọi `dequeue()` O(1) trên một trong hai `LinkedQueue`, cập nhật `_lien_tiep` và `gan_day.append()` O(1). |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 22.5 | 2.5 | 0.5
40000 | 91.4 | 5.9 | 1.1
80000 | 624.4 | 10.8 | 2.5
```

Nhận xét: khi n gấp đôi, thời gian mỗi cột tăng khoảng mấy lần? Vì sao? Kết luận nên dùng cách nào cho VoltGo.

Khi `n` tăng gấp đôi (20.000 → 40.000 → 80.000), thời gian của `list.pop(0)` tăng khoảng 4,1 lần rồi 6,8 lần (từ 22,5 ms lên 91,4 ms và 624,4 ms) vì mỗi lần `pop(0)` tốn O(n) để dịch mảng nên lấy hết `n` phần tử có độ phức tạp O(n²) (và ở `n = 80.000` còn chịu thêm hiệu ứng tràn bộ nhớ đệm CPU). Ngược lại, thời gian của `LinkedQueue.dequeue()` tăng xấp xỉ 2 lần (2,5 → 5,9 → 10,8 ms) và `deque.popleft()` cũng tăng xấp xỉ 2 lần (0,5 → 1,1 → 2,5 ms) do cả hai đều có thao tác lấy đầu O(1), tổng thời gian lấy hết `n` phần tử là O(n). Trong hai cấu trúc O(n), `collections.deque` nhanh hơn `LinkedQueue` khoảng 4–5 lần vì được cài đặt bằng C với các khối bộ nhớ liên tiếp, tránh chi phí cấp phát từng đối tượng `Node` trong Python. Kết luận: với hệ thống thực tế VoltGo nên dùng `collections.deque` (hoặc `LinkedQueue` khi cần tự quản lý con trỏ node như yêu cầu học phần), tuyệt đối không dùng `list.pop(0)` để cài hàng đợi.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Duyệt qua từng phiên đúng một lần để cộng dồn `phien["kwh"]`, không làm thay đổi danh sách đầu vào và xử lý đúng cả trường hợp danh sách rỗng (trả 0). |
| ai_bo_phien_xong | Sai | O(n²) | Vừa duyệt `for phien in ds_phien` vừa gọi `ds_phien.remove(phien)` nên bỏ sót phiên `"xong"` đứng liền sau một phiên `"xong"` khác, làm biến đổi trực tiếp `ds_phien` đầu vào (vi phạm yêu cầu), và mỗi lần `remove` tốn O(n) dẫn đến tổng O(n²). |
| ai_dem_luot | Đúng kết quả nhưng kém hiệu năng | O(n²) | Trả đúng danh sách `(bien_so, so_luot)` theo thứ tự xuất hiện đầu tiên, nhưng ở mỗi vòng lặp lại tạo mới list `[cap[0] for cap in ket_qua]` để kiểm tra tồn tại (O(n)) và gọi `ds_bien_so.count(bs)` (O(n)), nên khi có n biển số khác nhau sẽ chậm theo bậc hai O(n²). |
