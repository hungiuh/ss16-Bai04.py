""" 
    HÀM find_patient_id_patient_list()
    INPUT: DANH SÁCH, ID MUỐN TÌM
    OUTPUT: GIÁ TRỊ CHỈ SỐ TRONG MẢNG HOẶC -1
    HÀM check_is_empty()
    INPUT:DANH SÁCH BỆNH NHÂN
    OUTPUT: TRUE OR FALSE 

   BẪY 1: NĂM SINH KHÔNG HỢP LỆ TA SẼ DÙNG ISDIGIT ĐỂ KHOOGN CHỨA CHỮ CÁI
   => THÔNG BÁO NĂM SINH KHÔNG HỢP LỆ VÀ NHẬP LẠI
   BẪY 2: NHẬP TRÙNG MÃ BỆNH NHÂN => NẾU TRÙNG THÌ THÔNG BÁO ĐÃ TỒN TÀI BỆNH NHÂN ĐÓ
   BẪY 3: MÃ BỆNH NHÂN KHÔNG TỒN TẠI => KHÔNG TÌM THẤY BỆNH NHÂN MÃ BN999 !
"""
LINE = "-"*83
patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]
def find_patient_id_patient_list(patients_list, id_wanna_find):
    return next((i for i, value in enumerate(patients_list) if value.split("-")[0].strip() == id_wanna_find), -1)
def check_is_empty(patients_list):
    if not patients_list:
        return True
    return False
def check_is_a_number(numer):
    """
    HÀM ĐỂ CHECK NHẬN CÓ THỂ LÀ SOOS HAY KHÔNG !
    INPUT: BIẾN CẦN CHECK 
    OUTPUT: TRẢ VỀ BIẾN ĐÓ ĐƯỢC ÉP THÀNH INT HOẶC CÓ THỂ LÀ FALSE
    """
    try:
        if(check_is_empty_word(numer)):
            return False
        numer = int(numer)
        return numer
    except:
        return False
def check_is_empty_word(words):
    """ 
    HÀM ĐỂ CHECK XEM CÓ THẺ CHỮ CÓ ĐỂ TRỐNG KHÔNG !
    INPUT: CHỮ CẦN MUỐN CHECK
    OUTPUT: TRUE HOẶC LÀ FALSE NẾU SAI
    """
    if(words.isspace() or not words):
        return True
    return False 

def split_word_to_list(words):
    return words.strip().split("-")
def display_patient(patient_list):
    """ 
        HÀM ĐỂ HIỆN DANH SÁCH BỆNH NHÂN ĐIỀU TRỊ
        INPUT: DANH SÁCH BỆNH NHÂN
        OUTPUT: CÓ THỂ IN RA THEO BẢNG HOẶC IN LÀ KHOOGN CÓ BỆNH NHÂN NÀO
    """
    if(check_is_empty(patient_list)):
        print("Hệ thống hiện chưa có hồ sơ nào !")
    else:
        print(" DANH SÁCH BỆNH NHÂN ".center(83, "-"))
        print(f"{"MÃ":<10} | {"TÊN":30} | {"NĂM SINH":<20} | {"CHUẨN ĐOÁN":<20}")
        print(LINE)
        for i, value in enumerate(patient_list):
            some = split_word_to_list(value)
            print(f"{some[0]:<10} | {some[1]:<30} | {some[2]:<20} | {some[3]:<20} ")
        print(LINE)
def insert_patient(patient_list):
    """ 
        HÀM THÊM BỆNH NHÂN MỚI VÀO DANH SÁCH
        INPUT: NHẬP DANH SÁCH VÀO BỆNH NHÂN
        OUTPUT: THÔNG BÁO THÊM THÀNH CÔNG
    """
    print(" TIẾP NHẬN BỆNH NHÂN MỚI ".center(83, "-"))
    while True: 
        patient_code = input("Vui lòng nhập mã bệnh nhân: ").upper()
        if(check_is_empty_word(patient_code)):
            print("Mã bệnh nhân không được trống !")
            continue
        if(find_patient_id_patient_list(patient_list, patient_code) != -1):
            print("Mã bệnh nhân đã tồn tại tỏng hệ thống ! vui lòng kiểm tra lại !")
            continue 
        break 
    while True:
        patient_name = input("Vui lòng nhập tên bệnh nhân: ").title().replace("-", " ")
        if(check_is_empty_word(patient_name)):
            print("Tên bệnh nhân không được để trống !")
            continue 
        break 
    while True:
        patient_year = input("Vui lòng nhập năm sinh: ")
        if(not check_is_a_number(patient_year)):
            print("Dữ liệu không phù hợp với năm")
            continue
        patient_year = check_is_a_number(patient_year) 
        if(patient_year < 0 or  patient_year > 2026):
            print("Số năm không được âm và lớn hơn năm hiện tại !")
            continue 
        break 
    while True:
        phobia = input("Nhập chuẩn đoán bệnh: ").title().replace("-", " ")
        if(check_is_empty_word(phobia)):
            print("Bệnh không thể nhập trống !")
            continue 
        break 
    patient_list.append(f"{patient_code.strip()}-{patient_name.strip()}-{patient_year}-{phobia.strip()}")
    print(
        "Thêm hồ sơ bệnh nhân thành công ! \n"
        "Sau khi chuẩn hóa, dữ liệu được lưu là: \n"
        f"{patient_code.strip()}-{patient_name.strip()}-{patient_year}-{phobia.strip()}"
        )
    print("Tiếp nhận bệnh nhân thành công !")

def update_patient(patients_list):
    """ 
    HÀM ĐỂ CẬP NHẬT LẠI BỆNH CỦA BỆNH NHÂN VÀ CÓ FORMAT LẠI 
    INPUT: DANH SÁCH BỆNH NHÂN
    OUTPUT: THAY ĐỔI ĐƯỢC TÊN BỆNH MỚI
    """
    print(" CẬP NHẬT BỆNH NHÂN ".center(83, "-"))
    while True: 
        patient_code = input("Vui lòng nhập mã bệnh nhân: ").upper()
        if(check_is_empty_word(patient_code)):
            print("Mã bệnh nhân không được trống !")
            continue
        if(find_patient_id_patient_list(patients_list, patient_code) == -1):
            print("Mã bệnh nhân không tồn tại !")
            continue 
        break
    find_index = find_patient_id_patient_list(patients_list, patient_code)
    print(
        f"Tìm thấy bệnh nhân: {patients_list[find_index].split("-")[1]} \n"
        f"Chuẩn đoán bệnh hiện tại: {patients_list[find_index].split("-")[3]} \n"
    )
    while True:
        new_phobia = input("Nhập chuẩn đoán bệnh MỚI: ").replace("-", " ")
        if(check_is_empty_word(new_phobia)):
            print("Bệnh không thể nhập trống !")
            continue 
        break 
    result = f"{patients_list[find_index].split("-")[0]}-{patients_list[find_index].split("-")[1]}-{patients_list[find_index].split("-")[2]}-{new_phobia.strip()}"
    patients_list[find_index] = result
    print("Đã cập nhật bệnh thành công !") 
    print(f"Dữ liệu mới được lưu: \n{result}")

def check_childern_aldut_elder(patinets_list):
    """ 
    HÀM ĐỂ TÍNH RA TỔNG SÓ TRẺ EM, NGƯỜI LỚN VÀ NGƯỜI GIÀ
    INPUT: MẢNG
    OUTPUT: TUPLE
    """
    count_1 = 0
    count_2 = 0
    count_3 = 0
    for item in patinets_list:
        if(2026 - int(split_word_to_list(item)[2]) < 16):
            count_1+=1
        elif(2026 - int(split_word_to_list(item)[2]) <= 60):
            count_2+=1
        else:
            count_3+=1
    return (count_1, count_2, count_3)
def generate_age_report(records):
    """ 
    HÀM ĐỂ IN RA BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI CỦA MÌNH
    """
    print("--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    child, aldut, elder = check_childern_aldut_elder(records)
    print(
        f"Trẻ em: {child} bệnh nhân\n"
        f"Trưởng thành: {aldut} bệnh nhân\n"
        f"Người cao tuổi: {elder} bệnh nhân"
    )
    print(LINE)
        
def show_menu():
    """ 
    HÀM HIỆN MENU CHO NGƯỜI DÙNG
    INPUT: KHÔNG CÓ
    OUTPUT: HIỆN MENU CHO NGƯỜI DÙNG ĐỂ NHẬP
    """
    return (input(
        f"==== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI ====\n"
        f"[1]. Xem danh sách hồ sơ bệnh án \n"
        f"[2]. Thêm gồ sơ bệnh nhân mới \n"
        f"[3]. Cập nhật chuẩn đôán theo mã BN \n"
        f"[4]. Báo cáo phân loại theo độ tuổi \n"
        f"[5]. Thoát chương trình \n"
        f"===========================================\n"
        f">>> Nhập lựa chọn của bạn: "
        ))
def main():
    """ 
    HÀM THỰC HIỆN CHÍNH THỨC
    INPUT: KHÔNG
    OUTPUT: KHÔNG 
    """
    while True:
        choose = check_is_a_number(show_menu())
        if(not choose):
            print()
            print("Lựa chọn không phù hợp")
            print()
            continue 
        match choose:
            case 1:
                print()
                display_patient(patient_list=patient_records)
                print()
            case 2:
                print()
                insert_patient(patient_list=patient_records)
                print()
            case 3:
                print()
                update_patient(patients_list=patient_records)
                print()
            case 4:
                print()
                generate_age_report(records=patient_records)
                print()
            case 5:
                print()
                print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
                print()
                break 
            case _:
                print("Lựa chọn không phù hợp !")    
            
if __name__ == "__main__":
    main()