ch_data = input("請輸入國文成績: ")
ma_data = input("請輸入數學成績: ")
en_data = input("請輸入英文成績: ")
print(f"國文成績: {ch_data}, 數學成績: {ma_data}, 英文成績: {en_data}")
sum = int(ch_data) + int(ma_data) + int(en_data)
avg = sum / 3
print(f"總分: {sum}, 平均: {avg:.2f}")