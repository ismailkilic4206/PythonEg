harf = ['a', 'b', 't', 'r', 'o', 'A', 'Z']
sayi = ['7', '0', '93', '37', '53', '11', '1', '107', '1']
sayi01 = [7, 0, 93, 37, 53, 11, 1, 107, 1]

son =max(harf)
son = min(harf)
son = max(sayi)
print(son)

sayi01.remove(1) # soldan saga dogru giderken karssilastigi ilk ilgili degeri siler [7, 0, 93, 37, 53, 11, 107, 1]
sayi01.sort() #ASCII'ye gore siralama yapar [0, 1, 7, 11, 37, 53, 93, 107]
sayi01.append(8) #ilgili degeri sona ekler [0, 1, 7, 11, 37, 53, 93, 107, 8]
sayi01.pop(0) #ilgili indexi siler [1, 7, 11, 37, 53, 93, 107, 8]
sayi01.reverse() # tersten siralama yapar [8, 107, 93, 53, 37, 11, 7, 1]
sayi01.clear() #tamamini siler []

print(sayi01)
