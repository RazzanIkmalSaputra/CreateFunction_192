#1
def konversi_suhu(value, suhu):
    if suhu == 'c':
        # Mengonversi Celsius ke fahrenheit
        return (value * 9/5) + 32
    elif suhu == 'F':
        # Mengonversi fahrenheit ke Celsius
        return (value - 32) * 5/9
    else:
        raise ValueError("suhu tidak valid. Gunakan" \
        " 'C' untuk celsius atau 'F' untuk fahrenheit.")
print(konversi_suhu(200, 'C'))
print(konversi_suhu(38, 'F'))

#2
luas_lingkaran = lambda jari_jari: 3.14 * (jari_jari ** 2)

n = float(input("masukan nilai jari-jari lingkaran: "))

print("luas lingkaran dengan jari-jari", n, "adalah:",
      luas_lingkaran(n))

