room_check = int(input("Nhập số lượng phòng học cần kiểm tra: "))
if room_check <= 0:
    print("Số lượng phòng học không hợp lệ")
    exit()

for i in range(1,room_check+1):
    print(f" Phòng học thứ {i}")
    chair_row= int(input(f"Nhập số hàng ghế của phòng {i}: "))
    chair_1row= int(input(f"Nhập số ghế trên mỗi hàng của phòng {room_check}: "))
    if chair_row > 10 or chair_1row > 10:
        print("Phòng quá lớn. Dừng nhập dữ liệu")
        break
        
    if  chair_row<= 0 or  chair_1row<= 0:
        print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
        continue  

    print(f"\nSơ đồ chỗ ngồi phòng {room_check} ({chair_row}  * {chair_1row}):")
    for i in range(room_check):