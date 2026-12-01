#Soru 1- kullanıcadan bir sayi isteyin, sayiyi kontrol edip 5 ile bolunebiliyorsa
#sayi %'in kati yazırın

#kullanıcadan bir sayi isteyin,
sayi = int(input("Lutfen birr sayi giriniz: "))

#sayiyi kontrol edip 5 ile bolunebiliyorsa
if sayi % 5 == 0:
    #sayi %'in kati yazırın
    print(f"{sayi}, 5'in katidir..")
    