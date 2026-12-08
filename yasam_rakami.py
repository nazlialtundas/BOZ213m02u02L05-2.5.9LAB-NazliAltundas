#m02u02l05
# Yaşam Rakamı Hesaplama

date = input("Doğum tarihinizi girin (YYYYMMDD veya YYYYDDMM, 8 basamaklı): ")

while len(date) != 8 or not date.isdigit():
    print("Hatalı giriş! 8 basamaklı bir tarih girin.")
    date = input("Doğum tarihinizi girin: ")

while len(date) > 1:
    total = 0

    for digit in date:
        total += int(digit)

    date = str(total)

print("Yaşam Rakamınız:", date)
