def ortala(b, sayac):
    kare = b * b
    b = str(b)
    dizi = []
    i = 0

    while i < sayac:
        usayi = str(kare)

        ys = usayi[len(b) // 2: len(b) // 2 + len(b)]

        dizi.append(ys)

        kare = int(ys) * int(ys)

        i += 1

    return dizi


uretilen_dizi = ortala(3458, 12)

print(uretilen_dizi)
