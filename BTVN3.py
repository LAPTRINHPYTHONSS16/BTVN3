def display_patients(patient_list):
    if not patient_list:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return
    print("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
    for i, p in enumerate(patient_list, 1):
        print(f"{i}. Mã: {p[0]} | Tên: {p[1]:<12} | Giới tính: {p[2]:<3} | Bệnh: {p[3]}")

def validate_gender(gender):
    return gender.strip().lower() in ["nam", "nu"]

def find_patient_index(patient_list, patient_id):
    target_id = patient_id.strip().upper()
    for i, p in enumerate(patient_list):
        if p[0] == target_id:
            return i
    return -1

def add_patient(patient_list):
    print("----- TIẾP NHẬN BỆNH NHÂN MỚI -----")
    m_bn = input("Nhập mã bệnh nhân: ")
    if not m_bn.strip():
        print("Mã bệnh nhân không được để trống!")
        return
    if find_patient_index(patient_list, m_bn) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return
        
    ten = input("Nhập tên bệnh nhân: ")
    if not ten.strip():
        print("Tên bệnh nhân không được để trống!")
        return
        
    gt = input("Nhập giới tính Nam/Nu: ")
    while not validate_gender(gt):
        print("Giới tính không hợp lệ, vui lòng nhập lại!")
        gt = input("Nhập giới tính Nam/Nu: ")
    
    benh = input("Nhập chẩn đoán bệnh: ")
    
    # Chuẩn hóa dữ liệu
    new_p = [m_bn.strip().upper(), ten.strip().title(), gt.strip().capitalize(), benh.strip().capitalize()]
    patient_list.append(new_p)
    print("Tiếp nhận bệnh nhân thành công!")

def update_diagnosis(patient_list):
    print("----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")
    m_bn = input("Nhập mã bệnh nhân cần cập nhật: ")
    idx = find_patient_index(patient_list, m_bn)
    
    if idx == -1:
        print(f"Không tìm thấy hồ sơ mang mã {m_bn.strip()}!")
        return
        
    print(f"Tìm thấy bệnh nhân: {patient_list[idx][1]}")
    print(f"Chẩn đoán hiện tại: {patient_list[idx][3]}")
    new_benh = input("Nhập chẩn đoán mới: ")
    if not new_benh.strip():
        print("Chẩn đoán bệnh không được để trống!")
        return
    patient_list[idx][3] = new_benh.strip().capitalize()
    print("Cập nhật chẩn đoán bệnh thành công!")

def search_by_disease(patient_list):
    print("----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")
    keyword = input("Nhập từ khóa tên bệnh: ")
    if not keyword.strip():
        print("Từ khóa tìm kiếm không được để trống!")
        return
    
    found = [p for p in patient_list if keyword.lower() in p[3].lower()]
    
    if not found:
        print("Không tìm thấy bệnh nhân nào phù hợp.")
    else:
        print("Kết quả tìm kiếm:")
        for i, p in enumerate(found, 1):
            print(f"{i}. Mã: {p[0]} | Tên: {p[1]} | Giới tính: {p[2]} | Bệnh: {p[3]}")
            
    print(f"\nCó tổng cộng {len(found)} bệnh nhân mắc bệnh liên quan đến '{keyword}'.")

# --- CHƯƠNG TRÌNH CHÍNH ---
patients = [["BN001", "Nguyen Van A", "Nam", "Viem Phoi"], ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====")
    print("1. Hiển thị danh sách\n2. Tiếp nhận bệnh nhân\n3. Cập nhật chẩn đoán\n4. Tìm kiếm theo bệnh\n5. Thoát")
    choice = input("Nhập lựa chọn của bạn: ")
    
    if choice == '1': display_patients(patients)
    elif choice == '2': add_patient(patients)
    elif choice == '3': update_diagnosis(patients)
    elif choice == '4': search_by_disease(patients)
    elif choice == '5':
        print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")