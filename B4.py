# phân tích
# input 
# gồm số lượng chi nhánh dùng int 
# số học viên đi học dùng int 

# output 
# hiển thị trạng thái của từng lớp 
# Số học viên >= 20	Lớp học ổn định
# Số học viên < 20	Lớp cần được nhắc nhở theo dõi
# Số học viên = 0	Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.
# Số học viên < 0	Số học viên không hợp lệ. Vui lòng nhập lại.


# đề xuất giải pháp
# dùng vòng lặp for để duyệt qua từng chi nhanh và lớp học
# dùng while để nhập dữ liệu khi dữ liệu k hợp lệ

# Trường hợp 1 — Số học viên âm in ra Số học viên không hợp lệ. Vui lòng nhập lại. Nhập lại cho đến khi hợp lệ.
# Trường hợp 2 — Lớp vắng toàn bộ in ra Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.
# Trường hợp 3 — Lớp học ổn định in ra Lớp học ổn định
# Trường hợp 4 — Lớp cần theo dõi in ra Lớp cần được nhắc nhở theo dõi

# luồng hoạt động
# khi bắt đầu chương trình
# nhập số lwuongj chi nhánh
# dùng for để duyệt qua từng chi nhánh, lớp học
# nhập số học viên đi học
# kiểm tra dữ liệu nhập vào 


#sửa code 
total_branches = int(input("Nhập số lượng chi nhánh: "))
for branch in range(1, total_branches + 1):
    print(f"\nChi nhánh {branch}:")
    for classroom in range(1, 3):
        while True:
            student_count = int(
                input(
                    f"Nhập số học viên đi học của lớp {classroom}: "
                )
            )
            if student_count < 0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại.")
            else:
                break
        if student_count == 0:
            print("Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
            continue
        if student_count >= 20:
            print(
                f"Chi nhánh {branch} - Lớp {classroom}: "
                "Lớp học ổn định"
            )
        else:
            print(
                f"Chi nhánh {branch} - Lớp {classroom}: "
                "Lớp cần được nhắc nhở theo dõi"
            )