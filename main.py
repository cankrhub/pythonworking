import time
def sayac(zaman):
    while zaman >= 0:
        dk,sn = divmod(zaman,60)
        print (f"{dk} dakika : {sn} saniye kalmıştır.")
        time.sleep(1)
        zaman = zaman - 1

zamanGir = int(input("Zaman gir: "))
sayac(zamanGir)