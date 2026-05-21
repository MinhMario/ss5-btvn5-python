while choice!=3:
        print('MENU')
        print("1. Nhập dữ liệu và xem báo cáo thông kê")
        print('2. Xem hướng dân sử dụng')
        print('3. Thoat chương trình')
        choice=int(input('Nhap lua chon cua ban'))
        match choice:
            case 1:
                max=-9999  
                max_cn=0
                n=int(input('Nhập số lượng chi nhánh'))
                for i in range(1,n+1):
                    total=0
                    classes=int(input(f'Số lớp học của  chi nhánh {i}'))
                    for j in range(1,classes+1):
                        students=int(input(f'Nhập số học viên của lớp {j}'))
                        total+=students
                        if(students<10):
                            print(f'Lớp {j} có ít hơn 10 học viên')
                        else:
                            print('Không có lớp nào có dưới 10 học viên')
                    if(total>max):
                        max=total
                        max_cn=i      
                print(f'Chi nhánh có nhiều sinh viên nhất là {max_cn}')          
            case 2:
                print('''
     HƯỚNG DẪN SỬ DỤNG 

     CÁCH NHẬP DỮ LIỆU:
      1. Nhập số lượng chi nhánh
      2. Với mỗi chi nhánh, nhập số lớp học
      3. Với mỗi lớp, nhập số học viên đi học

     QUY TẮC THỐNG KÊ:
      • Số học viên không được âm
      • Lớp có dưới 10 học viên sẽ được cảnh báo
      • Hệ thống tự động tìm chi nhánh có nhiều học viên nhất
            ''')
            case 3:
                print("Dừng chương trình")
            case _:
                print('Lựa chọn không hợp lệ')

