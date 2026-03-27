import cv2
import glob 
import numpy as np

opcja = input("Wybierz baze obrazow do odszumienia: 'a'- obrazy ze sztucznie wygenerowanym szumem (srednio rownym 0) lub 'b' - zdjecia wykonane w nocy \n")

if opcja == 'a':
    sciezka = "obrazySzumSztuczny/*.png"

if opcja == 'b':
    sciezka = "obrazySzumZdjecia/obrazyKwiat/*.jpg"
    # przy zdjeciach wykonanych w nocy duza trudnoscia było zapobieganie przesuwania sie obrazu, ale widac ze metoda dziala na przykład na fragmencie nieba

# zapisuje nazwy kazdego obrazu do listaObrazyNazwy oraz okreslam ilosc obrazow N
listaObrazyNazwy = glob.glob(sciezka)
N = len(listaObrazyNazwy)

# tworze pusta liste w ktorej umieszcze kazdy obraz
obrazy = []

# petla, ktora powoduje zapisanie kazdego obrazu do listy obrazow obrazy
for obrazNazwa in listaObrazyNazwy:
    obraz = cv2.imread(obrazNazwa)
    if obraz is not None:
        obraz = cv2.resize(obraz, (512, 512)) 
        obrazy.append(obraz)

# okreslam wymiary kazdego obrazu = zakladam ze kazdy obraz ma ten sam wymiar co pierwszy 
wysokosc, szerokosc, kolor = obrazy[0].shape

# tworze obraz (wypelniony zerami), ktory bedzie obrazem odszumionym
# wartosci w pikselach beda typu float32 aby zapisac sume pikseli(ktora bedzie bardzo duza), format uint8 nie wystarczy i generuje caly bialy obraz z powodu przepelnienia
obrazOdszumiony = np.zeros((wysokosc, szerokosc, kolor), dtype = np.float32)

# aby usrednic szum dodaje wartosc z kazdego piksela z zaszumionych obrazkow i dziele przez liczbe obrazow N
# ponizej zakomentowany kod dokladnie opisujacy zasade oraz skrocony zapis dodajacy cale obrazki na raz
'''for h in range(wysokosc):
    for w in range(szerokosc):
        for c in range(kolor):

            pixelSum = 0.0

            for i in range(N):
                pixelSum += obrazy[i][h][w][c]

            obrazOdszumiony[h][w][c] = pixelSum/N
'''
for i in range(N):
    obrazOdszumiony += obrazy[i]

obrazOdszumiony /= N

# laczenie i wyswietlanie zaszumionego obrazu i odszumionego
porownanie = np.hstack((obrazy[0], np.uint8(obrazOdszumiony)))

cv2.imshow('Po lewej obraz zaszumiony, po prawej obraz odszumiony', porownanie)

cv2.waitKey(0)
cv2.destroyAllWindows()

