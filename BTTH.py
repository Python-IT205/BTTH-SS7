raw_input = "   nGuyen vaN aN  ;  2004   "

while True:
    print("\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("=====================================")
    
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    if choice == "1":
        print("\n--- [Chức năng 1: Dữ liệu gốc] ---")
        print(f"Chuỗi dữ liệu thô: '{raw_input}'")
        
    elif choice == "2":
        print("\n--- [Chức năng 2: Chuẩn hóa & Tính tuổi] ---")
        
        parts = raw_input.split(";")
        name_raw = parts[0].strip()
        year_raw = parts[1].strip()
        
        name_clean = name_raw.title()
        
        current_year = 2026
        age = current_year - int(year_raw)
        
        print(f"Họ và tên: {name_clean}")
        print(f"Tuổi:      {age} tuổi (Sinh năm {year_raw})")
        
    elif choice == "3":
        print("\n--- [Chức năng 3: Tạo ID & Email] ---")
        
        parts = raw_input.split(";")
        name_parts = parts[0].strip().split()  
        year_str = parts[1].strip()            
        
        ho = name_parts[0]                     
        ten_dem = name_parts[1]                
        ten_chinh = name_parts[2]              
        
        email = f"{ho[0]}{ten_dem[0]}{ten_chinh}".lower() + "@company.com"
        
        id_code = f"{ten_chinh.upper()}{year_str[-2:]}"
        
        full_name = " ".join(name_parts).title()
        
        print("+" + "-"*38 + "+")
        print(f"| {'THẺ THÀNH VIÊN':^36} |")
        print("+" + "-"*38 + "+")
        print(f"| Mã số ID:  {id_code:<25} |")
        print(f"| Họ tên:    {full_name:<25} |")
        print(f"| Email:     {email:<25} |")
        print("+" + "-"*38 + "+")
        
    elif choice == "4":
        print("\nCảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
        break  
        
    else:
        print("\n[!] Lựa chọn không hợp lệ, vui lòng nhập lại!")