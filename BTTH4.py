lucky_number = 25
for i in range(1,6):
    Guessing =  int(input(f'Lượt đoán {i} - Nhập số của bạn: '))
    if Guessing < lucky_number:
        print('=> Gợi ý: Số may mắn của bạn lớn hơn số vừa rồi')
    if Guessing > lucky_number:
        print('=> Gợi ý: Số may mắn của bạn nhỏ hơn số vừa rồi')
    if i == 5:
        print('Bạn đã Hết lượt chơi')
    if Guessing == lucky_number:
        print('Chúc Mừng bạn đã đoán đúng số may mắn')
        print('---Trò chơi kết thúc---')
        break
    