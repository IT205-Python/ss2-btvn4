patient_age = int(input('Nhập vào tuổi: '))
systolic_blood_pressure = int(input('Nhập vào huyết áp tâm thu: '))
blood_sugar = int(input('Nhập vào chỉ số đường huyết: '))

if patient_age < 0 or  systolic_blood_pressure < 0 or blood_sugar < 0:
    print('Dữ liệu nhập vào không hợp lệ')
else:
    if patient_age < 75 and systolic_blood_pressure >= 90 and systolic_blood_pressure <= 140 and blood_sugar < 150:
        print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
    else:
        print("KHÔNG ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
# (1) Phân tích & Đề xuất giải pháp
# Phân tích Input/Output: Liệt kê các biến đầu vào, kiểu dữ liệu và đầu ra mong đợi.
# Input: Tuổi, đường huyết, huyết áp 
# Output: Tuổi: Int, đường huyết: Int, huyết áp: Int 

# Đề xuất 2 giải pháp:
# Giải pháp 1: Gộp điều kiện (Flat Logic)
# Là giải pháp sẽ gom cả 3 điều kiện là tuổi < 75 and (huyết áp < 140 and huyết áp > 90) and Đường huyết < 150 vào 1 câu lệnh if để xử lý 
#và in ra đủ điều kiện. Còn 1 trong 3 if trên sai thì in không đủ điều kiện.
# Giải pháp 2: Điều kiện lồng nhau (Nested If)
# Là giải pháp lồng 3 điều kiện if tuổi < 75 thì kiểm tra if (huyết áp < 140 and huyết áp > 90) thì kiểm tra if đường huyết < 150 thì xử lý
# và in ra đủ điều kiện. Còn 1 trong 3 if trên sai thì in không đủ điều kiện.

# Lập bảng so sánh hai giải pháp theo các tiêu chí:
# Độ ngắn gọn của code
# Độ phức tạp khi đọc code (thụt lề)
# Trải nghiệm người dùng & Giá trị y khoa (thông báo lỗi chi tiết hay chung chung)
# - Về độ ngắn của code: Thì giải pháp 1 đang ngắn hơn và dễ nhìn hơn
# - Về độ phức tạp của code: Thì giải pháp 1 ít phức tạp hơn
# - Về trải nghiệm người dùng và giá trị y khoa: Giải pháp 1 sẽ thông báo chung chung, còn giải pháp 2 thì thông báo chi tiết từng lỗi

# Chốt lựa chọn: Bạn chọn giải pháp nào? Giải thích lý do và trade-off.
# Em chọn giải pháp 2 vì nó viết chi tiết từng lỗi để tạo ra trải nghiệm tốt đồng thời có giá trị y khoa cao khi biết nguyên nhân cụ thể
# (2) Triển khai code
# Viết source code Python hoàn chỉnh theo giải pháp đã chọn.
# Xử lý Edge cases: Dữ liệu âm hoặc không hợp lệ → Báo lỗi “Dữ liệu nhập vào không hợp lệ”.
# Code phải chạy tốt và đưa ra thông báo rõ ràng, chi tiết cho từng trường hợp.