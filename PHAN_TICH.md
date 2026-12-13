# Phân tích và thiết kế RecentlyViewed

## 1. Input/Output

| Phương thức | Đầu vào | Đầu ra và trường hợp đặc biệt |
|---|---|---|
| RecentlyViewed(limit) | int dương, mặc định 20 | Đối tượng lịch sử rỗng; limit sai báo ValueError("Giới hạn phải là số nguyên dương"). |
| view(product) | str | None; chuẩn hóa strip().upper(); mã rỗng bỏ qua; mã trùng chuyển lên đầu; đầy thì bỏ mã cũ nhất; giới hạn 1 chỉ giữ mã mới nhất. |
| items() | Không | list[str] mới nhất trước; rỗng trả []; bản sao không làm thay đổi lịch sử. |
| set_limit(limit) | int dương | None; giảm giữ các mục mới nhất, tăng giữ nguyên; sai báo ValueError như trên và không đổi trạng thái. |
| clear() | Không | None; xóa hết nhưng giữ giới hạn hiện tại. |

Kiểm tra kiểu bằng type(limit) is int để loại cả bool. Mã sản phẩm được giả định là chuỗi theo đặc tả.

## 2. Thiết kế

Dùng collections.deque(maxlen=limit), bên trái mới nhất, bên phải cũ nhất. appendleft khi đầy tự loại bên phải, đúng nghiệp vụ. Nếu append nhầm bên phải thì mục mới nhất bên trái bị loại.

view: chuẩn hóa mã, bỏ qua nếu rỗng; kiểm tra mã đã tồn tại, nếu có thì remove vị trí cũ; appendleft mã. Xóa trước khi thêm để không loại nhầm sản phẩm khác khi đầy.

Chạy tay với N=3:

| Lượt xem | Deque từ trái sang phải |
|---|---|
| SP01 | [SP01] |
| sp02 | [SP02, SP01] |
| ' SP03 ' | [SP03, SP02, SP01] |
| SP04 | [SP04, SP03, SP02] |
| SP02 | [SP02, SP04, SP03] |
| '   ' | [SP02, SP04, SP03] |

maxlen không thể gán lại. set_limit kiểm tra trước khi thay đổi, tạo deque mới từ reversed(deque cũ) để duyệt từ cũ tới mới; maxlen giữ các mục cuối của luồng này (mới nhất), sau đó reverse để khôi phục thứ tự mới nhất trước. Ví dụ [D,C,B,A] giảm xuống 2: duyệt A,B,C,D, giữ [C,D], đảo thành [D,C]. Tăng giới hạn giữ toàn bộ mục hiện có.

## 3. Độ phức tạp

Gọi N là giới hạn cũ, n là số mục thực tế (n <= N), M là giới hạn mới. Giả sử mã có độ dài cố định.

| Thao tác | Thời gian | Bộ nhớ phụ |
|---|---|---|
| Khởi tạo | O(1) | O(1) |
| view | O(N) | O(1) |
| items | O(N) | O(N) |
| set_limit | O(N) | O(min(N,M)) |
| clear | O(N) | O(1) |

Kiểm tra tồn tại tối đa n phép so sánh; remove có thể duyệt thêm tối đa n mục. appendleft O(1). Với 200.000 lượt và N=20, bước kiểm tra tồn tại tối đa 4 triệu phép so sánh; bước remove tối đa thêm 4 triệu. N nhỏ nên chi phí chấp nhận được. List cũng tìm/xóa O(N), nhưng insert(0,...) còn phải dịch các phần tử O(N); deque thêm đầu O(1) và tự giới hạn dung lượng. Tổng bộ nhớ lịch sử O(N).

## 4. Kiểm thử

Các kết quả mong đợi dưới đây được xác định theo quy tắc FIFO loại mục cũ nhất và ưu tiên lần xem gần nhất trước khi chạy test. A, B, C, D, E là mã sản phẩm hợp lệ.

| Đầu vào | Mong đợi | Kết quả chạy thật (assertion) |
|---|---|---|
| N=3; SP01, sp02, ' SP03 ', SP04 | [SP04, SP03, SP02] | Đúng |
| N=3; A,B,C,A | [A,C,B] | Đúng |
| N=3; sp01, ' SP01 ', '', ' ' | [SP01] | Đúng |
| N=1; A,B,B | [B] | Đúng |
| N=4; A,B,C,D; giảm 2; tăng 3; xem E | [D,C] rồi [E,D,C] | Đúng |
| N=3; A; tạo/đổi với 0,-1,2.5,'3',True | ValueError đúng thông báo; lịch sử [A] và giới hạn 3 giữ nguyên | Đúng |
| N=2; A,B; clear; C,D,E | [] rồi [E,D] | Đúng |
| N=20; 200.000 lượt SP00..SP30 lặp vòng | Dưới 2 giây; đúng 20 mã cuối theo thứ tự mới nhất | Đúng; đo riêng 0,112 giây |

pytest -q: 8 passed in 0.13s. Kịch bản console khớp đề bài. Thời gian phụ thuộc máy chạy. Do chưa có tệp khởi đầu và test gốc, mã nguồn và 8 test được xây dựng từ đặc tả cung cấp, chưa xác minh với bộ test của giảng viên.
