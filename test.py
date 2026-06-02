list_car = [
    {
        'id' : 1,
        'type' : "oto",
        'owner' : "Tran Thanh Dat"
    }
]


while True:
    next_id = 2
    print("""
QUẢN LÝ BÃI XE - SMART PARKING

1. Thêm xe mới vào bãi
2. Hiển thị danh sách xe trong bãi
3. Tìm kiem xe theo mã (id)
4. Xóa xe khỏi bãi (khi xe ra)
5. Thoat chưong trinh
""")
    choice = input('Nhap lua chon cua ban: ')

    match choice:
        case '1':
            type = input("Nhap loai xe: ").strip()
            owner = input("Nhap ten chu xe: ").strip()

            if type == '' or owner == '':
                print("Moi nhap lai")
                continue

            new_car = {
                'id' : next_id,
                'type' : type,
                'owner' : owner
            }
            next_id+=1
            list_car.append(new_car)
            print("Them xe moi thanh cong")
        
        case '2':
            print("ID     | Loai xe     | Chu xe    ")
            for car in list_car:
                print(f"{car["id"]}   | {car["type"]}  | {car["owner"]}")
        
        case '3':
            find_id = int(input("Nhap id xe ban muon tim: "))
            found = False
            for car in list_car:
                if car["id"] == find_id:
                    found = True
                    print('Da tim thay id xe')
                    print(car)
            
            if not found:
                print(f"Khong tim thay id {find_id}")

        case '4':
            del_id = input('Nhap id ban muon xoa: ')
            found = False
            for car in list_car:
                if car["id"] == find_id:
                    found = True
                    del_car = car
            print(del_car)
            if not found:
                print("Khong tim thay id")
            elif found:
                list_car.remove(del_car)
                print('Da xoa xe')
        case '5':
            print('Da thoat chuong trinh')
            break
        case _:
            print('Moi nhap lai')
