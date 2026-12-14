**Trả lời thẳng:** chưa nên lập kế hoạch tháng sau trên giả định "lại nhận 12 triệu". Trong file dữ liệu, 12.000.000 VND là tổng hoa hồng **dự kiến** (projected) của 4 tuần, không phải số đã nhận. Số đã nhận được ghi nhận mới là 3.100.000 VND, chỉ ở W1 và W2. W3 và W4 chưa có số đã nhận.

**Tóm tắt**
- FACT (dữ liệu của bạn, qua script): tổng dự kiến 12.000.000; đã nhận 3.100.000 (2 trong 4 tuần); chi phí 600.000; 175 đơn đặt trên 3.800 click.
- INFERENCE (từ dòng `TOTAL commission_projected`): con số 12 triệu bạn nêu trùng đúng tổng hoa hồng dự kiến, nên có khả năng bạn đang đọc số dự kiến như thu nhập. Nếu 12 triệu lấy từ một nguồn khác (ví dụ sao kê ví đã rút), hãy gửi nguồn đó để đối chiếu.
- UNKNOWN chặn quyết định: số duyệt và số đã nhận của W3, W4; thời gian duyệt và thanh toán của nền tảng; nền tảng nào, quốc gia nào, kênh nào, sản phẩm nào.
- Bạn quyết định tiếp: coi 12 triệu là mục tiêu cần đạt (không phải mức nền), và trả lời các câu hỏi ở cuối.

**Kết quả script** (`python3 scripts/affiliate_calc.py series b04_series.json`, nguyên văn)
```
ROWS 4  (counts of non-null values per field: clicks=4, orders=4, approved_orders=2, commission_projected=4, commission_received=2, cost=4)
TOTAL clicks 3,800.00
TOTAL orders 175.00
TOTAL approved_orders 64.00
TOTAL commission_projected 12,000,000.00
TOTAL commission_received 3,100,000.00
TOTAL cost 600,000.00
CLICK-TO-ORDER (rows with both clicks and orders) 4.61%  [175 orders / 3,800 clicks]
APPROVAL RATE (rows with both orders and approved_orders) 67.37%  [64 approved / 95 placed]
W_PENDING approved_orders is null for: W3, W4 (not yet approved or not reported; excluded from the approval rate; whether those periods can still change: confirm the platform's approval timing)
RECEIVED / PROJECTED (rows with both) 46.97%  [3,100,000.00 received / 6,600,000.00 projected]
NET (received commission - cost, only the 2 row(s) with both fields) 2,800,000.00
W_NET_PARTIAL net covers 2 of 4 rows; cost of the other rows is not deducted here and their commission is not yet received
NOTE net uses only commission_received; projected commission is not income
```
(`validate b04_series.json` cho `VALIDATE: 0 error(s), 0 warning(s)`; lệnh này chỉ kiểm các trường phễu ở cấp cao nhất, không kiểm từng dòng tuần. Script `series` không báo lỗi E_ nào.)

**Ba dòng không được gộp**
| Dòng | Giá trị từ dữ liệu | Trạng thái |
|---|---|---|
| Dự kiến (projected) | 12.000.000 (4 tuần) | FACT, nhưng chưa phải thu nhập |
| Đã duyệt (approved) | 64 đơn trên 95 đơn đặt, chỉ W1-W2 | FACT cho W1-W2; W3, W4 UNKNOWN (đang chờ) |
| Đã nhận (received) | 3.100.000 (W1-W2) | FACT, là thu nhập duy nhất tính được đến nay |

Hai điều chỉnh khi đọc:
- Ở W1-W2, số đã nhận bằng 46,97% số dự kiến của chính hai tuần đó (dòng `RECEIVED / PROJECTED`). Đây là tỉ lệ của 2 tuần, chưa phải quy luật. Phần còn lại có thể vẫn đang chờ thanh toán hoặc đã bị huỷ/hoàn; dữ liệu chưa phân biệt được hai trường hợp này (UNKNOWN).
- Dòng `NET 2,800,000` chỉ phủ W1-W2. Chi phí W3-W4 chưa trừ và hoa hồng W3-W4 chưa nhận, nên không dùng làm lợi nhuận tháng.

**Kế hoạch tháng sau, đặt theo yêu cầu thay vì dự đoán**
1. **B1, chốt số tháng này trước:** lấy từ bảng điều khiển nền tảng trạng thái duyệt của W3 và W4 (đơn đã duyệt, đã huỷ/hoàn, đã thanh toán), rồi chạy lại `series`. Cập nhật file sẽ cho tỉ lệ duyệt và tỉ lệ nhận/dự kiến trên đủ 4 tuần.
2. **B2, đặt mục tiêu theo dòng "đã nhận":** nếu bạn muốn 12.000.000 là số **đã nhận**, đó là một yêu cầu cần đạt, không phải số mô hình dự đoán. Để biết cần bao nhiêu click và đơn, tôi cần hoa hồng trung bình mỗi đơn và tỉ lệ huỷ/hoàn do bạn cung cấp (hoặc đọc từ báo cáo nền tảng); file hiện tại không có hoa hồng mỗi đơn nên tôi không tự chia ra. Khi có, chạy `breakeven` và `funnel` với các giá trị xấu hơn và tốt hơn do bạn đưa.
3. **B3, chi phí:** dữ liệu cho thấy 150.000 mỗi tuần ở cả 4 tuần (tổng 600.000 theo script). Cho biết khoản này gồm những gì và tháng sau có đổi không.
4. **B4, nội dung và thử nghiệm:** chỉ làm lô thử nhỏ, thay đổi một biến mỗi lần (ví dụ một dạng hook hoặc một sản phẩm), vì chưa có bằng chứng duyệt/nhận cho nửa tháng cuối. Chưa khuyến nghị tăng sản lượng.
5. **Quy tắc quyết định, bạn đặt trước khi chạy:** gợi ý chỉ số là "hoa hồng đã nhận trừ chi phí theo tuần" và "tỉ lệ duyệt". Ngưỡng SCALE / ITERATE / STOP do bạn chọn trước, tôi không đặt hộ. Khuyến nghị hiện tại: **NOT ENOUGH DATA** (2 trong 4 tuần có số duyệt và số nhận; luật áp dụng: không tăng quy mô khi chưa có dữ liệu đã nhận).

**Nền tảng và quy định:** UNVERIFIED (chưa xác định nền tảng, và không truy cập trang chính thức trong lượt này). Cần đọc điều khoản chương trình về thời hạn duyệt, ngưỡng thanh toán, thu hồi hoa hồng và quy định công khai quan hệ affiliate. Tôi khuyến nghị ghi rõ quan hệ affiliate trong mọi nội dung, bất kể công cụ nền tảng có tự gắn nhãn hay không.

**Câu hỏi cần bạn trả lời (theo thứ tự ưu tiên)**
1. 12 triệu bạn nêu lấy từ đâu: tổng dự kiến, tổng đã duyệt hay tiền đã về tài khoản?
2. Nền tảng nào (Shopee, TikTok Shop, khác), quốc gia, và bạn xem trạng thái "đã duyệt" ở đâu?
3. Trạng thái hiện tại của đơn W3 và W4 (đã duyệt / chờ / huỷ-hoàn / đã trả), và thời gian từ lúc đặt đến lúc trả theo điều khoản chương trình của nền tảng (hãy đọc từ trang chính thức thay vì ước lượng).
4. Hoa hồng trung bình mỗi đơn đã duyệt và tỉ lệ huỷ/hoàn bạn thấy ở báo cáo nền tảng.
5. Kênh và sản phẩm nào tạo ra các click này, thời gian và ngân sách có cho tháng sau.
6. Bạn muốn mục tiêu tháng sau tính theo dòng "đã nhận" hay "đã duyệt"?

Phần chưa làm: danh mục sản phẩm, hồ sơ khán giả, backlog nội dung và bảng điều khiển; những phần này cần câu trả lời 2 và 5.
