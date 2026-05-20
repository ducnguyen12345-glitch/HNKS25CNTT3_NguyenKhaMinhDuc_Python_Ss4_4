lucky_number = 67

for i in range(1, 6):
    your_number = int(input(f'Lượt đoán {i} - Nhập số của bạn: '))
    
    if your_number == lucky_number:
        print('Chúc mừng! Bạn đã đoán chính xác mã số may mắn!')
        break
    elif your_number < lucky_number:
        print('Gợi ý: Số của bạn nhỏ hơn mã số may mắn!')
    else:
        print('Gợi ý: Số của bạn lớn hơn mã số may mắn!')

    if (i == 5):
        print('Bạn đã dùng hết 5 lượt!')
        break

print('--- Trò chơi kết thúc ---')