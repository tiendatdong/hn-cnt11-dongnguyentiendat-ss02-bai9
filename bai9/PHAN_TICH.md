# Phân tích và thiết kế: khung giờ cao điểm

# 1. Input / Output

Hàm

Đầu vào (kiểu dữ liệu)

Trả về khi hợp lệ

Trả về trong các bẫy

parse_hour(text)

Chuỗi str có dạng HH:MM

Trả về giờ dạng số nguyên int, từ 0 đến 23

Trả về None nếu sai định dạng, giờ ngoài 00–23, phút ngoài 00–59 hoặc chuỗi rỗng

count_by_hour(times)

Danh sách list chứa các chuỗi thời gian

Trả về bộ (counts, invalid_count), trong đó counts là list 24 số nguyên và invalid_count là số dòng lỗi

Dòng lỗi bị bỏ qua, tăng biến đếm lỗi; danh sách rỗng trả về 24 số 0 và số lỗi bằng 0

peak_hour_message(times)

Danh sách list chứa các chuỗi thời gian

Trả về chuỗi thông báo gồm giờ cao điểm, số đơn và số dòng lỗi

Nếu hai giờ bằng nhau thì chọn giờ sớm hơn. Nếu không có đơn hợp lệ thì trả về thông báo chưa có đơn hàng hợp lệ

# 2. Vì sao 24 ô đếm là đủ; các ô khác 0 sau kịch bản chạy thử

Một ngày chỉ có 24 khung giờ, từ 0 đến 23. Vì vậy, chỉ cần sử dụng một list gồm 24 phần tử để lưu số đơn của từng giờ.

Mỗi khi đọc được một thời điểm hợp lệ, chương trình xác định giờ và tăng giá trị tại vị trí tương ứng trong list đếm.

Ví dụ: Đơn đặt lúc 20:15 thì tăng counts[20] lên 1.

Không cần lưu lại từng đơn hàng vì mục tiêu chỉ là thống kê số lượng đơn theo giờ, không cần biết từng thời điểm cụ thể.

Các ô có giá trị khác 0 trong kịch bản chạy thử:

Giờ

Số đơn

09

1

13

1

20

3

21

1

Có 3 dòng lỗi gồm: 24:10, 07:60, 9:05.

Do đó, giờ cao điểm là 20 với 3 đơn hàng.

Bộ nhớ phụ chỉ sử dụng list 24 phần tử và một số biến đơn, không tăng theo số lượng đơn hàng, nên là O(1).

# 3. Các bước kiểm tra trong parse_hour

Các bước kiểm tra một chuỗi thời gian theo thứ tự:

Sử dụng strip() để loại bỏ khoảng trắng ở hai đầu chuỗi.

Kiểm tra độ dài chuỗi phải đúng 5 ký tự.

Kiểm tra ký tự ở vị trí thứ 3 phải là dấu :.

Kiểm tra hai ký tự giờ và hai ký tự phút đều là chữ số.

Chuyển phần giờ và phút sang kiểu số nguyên bằng int().

Kiểm tra giờ nằm trong khoảng từ 0 đến 23.

Kiểm tra phút nằm trong khoảng từ 0 đến 59.

Nếu tất cả điều kiện đều đúng thì trả về giờ; nếu không thì trả về None.

Phải kiểm tra độ dài và dấu : trước khi gọi int() vì dữ liệu có thể sai định dạng, thiếu ký tự hoặc chứa chữ cái. Nếu chuyển đổi trực tiếp, chương trình có thể phát sinh lỗi ValueError và dừng thực hiện.

Việc kiểm tra trước giúp chương trình xử lý dữ liệu lỗi an toàn.

# 4. Mã giả của peak_hour_message

BẮT ĐẦU

Nhận danh sách times

Gọi count_by_hour(times)
Nhận counts và invalid_count

Nếu tổng số đơn trong counts bằng 0:
Trả về thông báo chưa có đơn hàng hợp lệ
Kèm số dòng lỗi

Gán peak_hour = 0

Duyệt hour từ 1 đến 23:
Nếu counts[hour] > counts[peak_hour]:
peak_hour = hour

Tạo thông báo:
Giờ bắt đầu = peak_hour:00
Giờ kết thúc = peak_hour:59
Số đơn = counts[peak_hour]
Số dòng lỗi = invalid_count

Trả về thông báo

KẾT THÚC

Điểm bảo đảm chọn khung giờ sớm hơn khi hai giờ có số đơn bằng nhau là điều kiện:

if counts[hour] > counts[peak_hour]:
peak_hour = hour

Sử dụng dấu > thay vì >= để khi số đơn bằng nhau, chương trình không thay đổi giờ đã chọn trước đó. Vì vòng lặp duyệt từ giờ 0 đến giờ 23 nên giờ được giữ lại luôn là giờ sớm hơn.

# 5. Độ phức tạp

Gọi n là số dòng thời gian đầu vào.

Hàm

Thời gian

Bộ nhớ phụ

parse_hour

O(1)

O(1)

count_by_hour

O(n)

O(1)

peak_hour_message

O(n)

O(1)

Giải thích:

parse_hour: Chuỗi thời gian có độ dài cố định 5 ký tự sau khi loại bỏ khoảng trắng nên thời gian và bộ nhớ đều là O(1).

count_by_hour: Duyệt danh sách n lần, mỗi lần xử lý một dòng và cập nhật một trong 24 ô đếm. Thời gian O(n), bộ nhớ O(1).

peak_hour_message: Gọi hàm đếm có độ phức tạp O(n), sau đó duyệt tối đa 24 ô để tìm giờ cao điểm. Tổng thời gian O(n), bộ nhớ O(1).

So với cách lưu tất cả các giờ rồi sắp xếp

Cách lưu tất cả giờ rồi sắp xếp:

Phải tạo thêm danh sách lưu giờ của từng đơn hợp lệ.

Bộ nhớ phụ O(n).

Thời gian sắp xếp O(n log n).

Tốn thêm bộ nhớ khi số lượng đơn hàng lớn.

Cách sử dụng 24 ô đếm:

Chỉ cần một list gồm 24 phần tử.

Bộ nhớ phụ O(1).

Thời gian đếm O(n).

Không cần sắp xếp và không lưu lại từng đơn hàng.

Vì vậy, phương pháp 24 ô đếm phù hợp hơn với hệ thống có hàng trăm nghìn đơn hàng mỗi ngày và cần tiết kiệm bộ nhớ.

# 6. Thêm khung giờ vắng nhất

Nếu người bán muốn xem thêm khung giờ vắng nhất, cần bổ sung một bước tìm giá trị nhỏ nhất trong 24 ô đếm.

Chỉ xét những giờ có ít nhất một đơn hàng, tức là counts[hour] > 0, để tránh chọn những giờ không có đơn.

Cách thực hiện:

Khởi tạo least_hour = None.

Duyệt từ giờ 0 đến giờ 23.

Bỏ qua những giờ có số đơn bằng 0.

Nếu least_hour chưa có giá trị hoặc số đơn tại giờ hiện tại nhỏ hơn số đơn tại least_hour, cập nhật least_hour.

Trả về khung giờ có số đơn ít nhất.

Ví dụ:

least_hour = None

for hour in range(24):
if counts[hour] > 0:
if least_hour is None or counts[hour] < counts[least_hour]:
least_hour = hour

Sử dụng dấu < để nếu nhiều giờ có số đơn ít nhất bằng nhau thì chọn giờ sớm hơn.

Độ phức tạp không thay đổi:

Thời gian vẫn là O(n), vì chỉ duyệt thêm tối đa 24 ô đếm.

Bộ nhớ phụ vẫn là O(1), vì chỉ sử dụng thêm một biến đơn.
