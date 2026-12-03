import requests

HAVA_KODLARI = {
    0: "Açık",
    1: "Az bulutlu",
    2: "Parçalı bulutlu",
    3: "Kapalı",
    45: "Sisli",
    61: "Hafif yağmur",
    63: "Yağmurlu",
    65: "Şiddetli yağmur",
    71: "Hafif kar",
    73: "Karlı",
    75: "Yoğun kar",
    95: "Gök gürültülü fırtına",
}

sehir_isim = input("Hava durumunu öğrenmek istediğiniz şehri giriniz : ")
sehir_api = f"https://geocoding-api.open-meteo.com/v1/search?name={sehir_isim}&count=1&language=tr"
sehir = requests.get(sehir_api).json()
if "results" not in sehir:
    print("Şehir bulunamadı.")
    exit()

enlem = sehir["results"][0]["latitude"]
boylam = sehir["results"][0]["longitude"]
bulunan = sehir["results"][0]["name"]           
ulke = sehir["results"][0].get("country","")

adres = f"https://api.open-meteo.com/v1/forecast?latitude={enlem}&longitude={boylam}&current=temperature_2m,weather_code,wind_speed_10m"

cevap = requests.get(adres)
veri = cevap.json()

sicaklik = veri["current"]["temperature_2m"]
ruzgar = veri["current"]["wind_speed_10m"]
kod = veri["current"]["weather_code"]
durum = HAVA_KODLARI.get(kod,"Bilinmiyor")

print(f"{bulunan}, {ulke}") 
print("Sıcaklık:", sicaklik)
print("Rüzgar:", ruzgar)
print("Durum:",durum)


