#1- 4 tane markanin elemanlarina sahip bir liste olusturunuz
marka = ["Nike", "Adidas", "Puma", "Skechers"]

#2- listenin eleman sayisini bulunuz'
yazdir = len(marka)

#3- listenin ilk ve son elemanini bulunuz
yazdir = marka[0]
yazdir = marka[-1]
yazdir = marka[len(marka) - 1]

#4- Nike degerini Hummel degeri ile degistirin
marka[marka.index('Nike')] = "Hummel"
yazdir = marka

#5- Adidas, listenin kacinci elemanidir
yazdir = marka.index('Adidas') + 1

#6- listenin -2. indexindeki degeri
yazdir = marka[-2]

#7- listenin ilk uc elemani nedir
yazdir = marka[:3]

#8- listedeki son iki eleman yerine New Balance ve Lumberjack ekleyin
marka[-2:] = ["New Balance", "Lumberjack"]
yazdir = marka

#9- listeye 'Prada' ve 'Under Armour' ekleyiniz
marka = marka + ['Prada', 'Under Armour']
yazdir = marka

#10- listenin sondan ikinci elemanini silin
del marka[-2]

#11- liste elemanlarini sondan yazdirin
yazdir = marka[::-1]

print(yazdir)