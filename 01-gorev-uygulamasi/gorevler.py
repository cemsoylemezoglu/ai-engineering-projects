import json 
import os  



DOSYA = os.path.join(os.path.dirname(__file__), "gorevler.json")

def yukle():
    if not os.path.exists(DOSYA):
        return []
    with open(DOSYA, "r", encoding="utf-8") as f:
            return json.load(f)


def kaydet(gorevler):
    with open(DOSYA,"w",encoding="utf-8") as f:
        json.dump(gorevler, f, ensure_ascii=False, indent=2)    


def yeni_id_bul(gorevler):
    en_buyuk = 0
    for g in gorevler:
         if g["id"]  > en_buyuk:
              en_buyuk = g["id"]
    return en_buyuk+1

def ekle(gorevler,baslik):
    gorev = {"id" : yeni_id_bul(gorevler), "baslik":baslik,"tamamlandi":False} 
    gorevler.append(gorev)
    kaydet(gorevler) 
    print("Eklendi:",baslik)

      
def listele(gorevler):
    if not gorevler:
        print("Hiç görev bulunamadı")
        return
    for g in gorevler:
        if g["tamamlandi"]:
            isaret="✔"  
        else:
            isaret="x"
        print(isaret,g["id"],g["baslik"])


def bul(gorevler,gorev_id):
    for g in gorevler:
        if g["id"] == gorev_id:
            return g
    return None

def tamamla(gorevler,gorev_id):
    gorev = bul(gorevler,gorev_id)
    if gorev is None:
        print("Bu numarada bi görev bulunmamaktadır.")
        return
    gorev["tamamlandi"] = True
    kaydet(gorevler)
    print("Tamamlandı:",gorev["baslik"])



def sil(gorevler,gorev_id):
    gorev = bul(gorevler,gorev_id)
    if gorev is None:
        print("Bu numarada bi görev bulunamadı.")
        return
    gorevler.remove(gorev)
    kaydet(gorevler)
    print("Silindi:",gorev["baslik"])


def sayi_al(mesaj):
    try:
        return int(input(mesaj))
    except ValueError:
        print("Lütfen bir sayı gir.")
        return None    




def main():
    gorevler = yukle()
    while True:
        print("\n1) Listele  2) Ekle  3) Tamamla  4) Sil  5) Çıkış")
        secimin = input("Seçimin: ")
        if secimin == "1":
            listele(gorevler)
        elif secimin == "2":
            baslik = input("Eklenecek ürünün başlığını giriniz: ")
            ekle(gorevler,baslik)
        elif secimin == "3":
            tamamlanacak_urun = sayi_al("Tamamlanacak ürün id giriniz: ")
            if tamamlanacak_urun is not None:
                tamamla(gorevler, tamamlanacak_urun)
        elif secimin == "4":
            silinecek_urun = sayi_al("Silinecek urun id giriniz: ")
            if silinecek_urun is not None:
                sil(gorevler, silinecek_urun)
        elif secimin == "5":
            print("program kapanıyor...")
            break
        else:
            print("Lütfen numaralardan birini seçiniz")  




if __name__ == "__main__":
    main()                 


            




                    


    

             
               