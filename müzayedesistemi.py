import datetime as datetime
from abc import ABC, abstractmethod
import json
import random

class Kulanici:

    def __init__(self,kulanıcıad,kulanıcımail,kulanıcısifre) -> None:
        #protect
        self._kulanıcıad=kulanıcıad
        self._kulanıcımail=kulanıcımail
        self._kulanıcısifre=kulanıcısifre
    #abstract medod kulandım yer
    @abstractmethod #abstract
    def soz(self):
        pass

class listelerim:
    def __init__(self) -> None:

        self.kayıtlistem=[]

        self.urunlistem=[]

        self.yöneticilistem=[]

        self.varsayilanyöneticim()

        self.teklif_listesi = {}

        self.dosya_yukle() 

    def kayıt_ekle(self, ekle):
        self.kayıtlistem.append(ekle)
        self.kayıt_dosyaya_yaz()

    def yöneticiekle(self,yoneticiekle):
        self.yöneticilistem.append(yoneticiekle)

    def varsayilanyöneticim(self ):
      
      yönetici={ "ad":"zeliha",
      "soyad":"ARLI",
      "tc":10920927432,
      "telefonnum":5312468712,
      "kulanıcıad":"zelar",
      "kulanıcısifre":"0409",
      "Ykulanıcımail":"zeliha@mail.com"}

      self.yöneticilistem.append(yönetici)
    
    def giris_yap(self,kulanıcıadi,kulanıcımail,sifre):
        
        
        for kayit in self.kayıtlistem:
            
            if (kayit["kulanıcıad"] == kulanıcıadi and 
                kayit["kulanıcımail"] == kulanıcımail and 
                kayit["kulanıcısifre"] == sifre):

                return True
            
        return False
    
    
    def yöneticigirisyap(self, Ykulanıcıadı, Ykulanıcımail, Ykulanıcısifre):

        for kayıt in self.yöneticilistem:
        
           if kayıt["kulanıcıad"] == Ykulanıcıadı and kayıt["Ykulanıcımail"] == Ykulanıcımail and kayıt["kulanıcısifre"] == Ykulanıcısifre:
            return True
        return False
    

    def Yöneticibilgileri(self, yonetici_kullanici_adi):
      
      for yonetici in self.yöneticilistem:

        if yonetici["kulanıcıad"] == yonetici_kullanici_adi:
            print("Yönetici Bilgileri:")
            print(f"Ad: {yonetici['ad']}")
            print(f"Soyad: {yonetici['soyad']}")
            print(f"TC Kimlik Numarası: {yonetici['tc']}")
            print(f"Telefon Numarası: {yonetici['telefonnum']}")
            print(f"Kullanıcı Adı: {yonetici['kulanıcıad']}")
            print(f"Mail: {yonetici['Ykulanıcımail']}")

            return
        
        print("Yönetici bulunamadı.")


    def kulanicibilgileri(self,kulanıcıadi):
        kayitlimi_=False
        for kayitli in self.kayıtlistem:

            if kayitli["kulanıcıad"] == kulanıcıadi:
              kayitlimi_=True

              print("Kulanıcı Bilgileri:")
              print(f"Ad: {kayitli['ad']}")
              print(f"Soyad: {kayitli['soyad']}")
              print(f"TC Kimlik Numarası: {kayitli['tc']}")
              print(f"Telefon Numarası: {kayitli['telefonnumarası']}")
              print(f"Kullanıcı Adı: {kayitli['kulanıcıad']}")
              print(f"Mail: {kayitli['kulanıcımail']}")
              
        if  not kayitlimi_:
            print("kulanıcı bulunamadı")
            return
        

    def tarih_dogrula(self,tarih_str):
     try:
        # Tarihi 'YYYY-MM-DD' formatında kontrol et
        datetime.datetime.strptime(tarih_str, "%Y-%m-%d")
        return True
     
     except ValueError:
        # Eğer ValueError verirse, tarih formatı yanlış demektir
        return False
            

    def urun_ekle(self,urun):
        self.urunlistem.append(urun)
        self.urun_dosyaya_yaz()
        
    def urun_sil(self,urunno):
        for urunn in self.urunlistem:
           
           if  urunn["ürünno"]==urunno:
               self.urunlistem.remove(urunn)
               self.urun_dosyaya_yaz()

    def urun_goster(self):

        if not self.urunlistem:
            print("Mevcut ürün yok.")
            
            return False
            
        else:
            print("Mevcut Ürünler:")

            for urun in self.urunlistem:
                print(f"Ürün No: {urun['ürünno']}, İsim: {urun['isim']}, Fiyat: {urun['fiyat']}")

    def kayıt_dosyaya_yaz(self):
        with open('kayıtlistem.txt', 'w') as f:
            json.dump(self.kayıtlistem, f)

    
    def urun_dosyaya_yaz(self):
        with open('urunlistem.txt', 'w') as f:
            json.dump(self.urunlistem, f)

    def teklif_dosyaya_yaz(self):
        with open('teklif_listesi.txt', 'w') as f:
            json.dump(self.teklif_listesi, f)

    ### Dosya yükleme fonksiyonu
    def dosya_yukle(self):
        try:
            with open('kayıtlistem.txt', 'r') as f:
                self.kayıtlistem = json.load(f)
        except FileNotFoundError:
            self.kayıtlistem = []

       
        try:
            with open('urunlistem.txt', 'r') as f:
                self.urunlistem = json.load(f)
        except FileNotFoundError:
            self.urunlistem = []

        try:
            with open('teklif_listesi.txt', 'r') as f:
                self.teklif_listesi = json.load(f)
        except FileNotFoundError:
            self.teklif_listesi = {}


    def teklif_ver(self, kullanici_ad, ürünno, teklif_miktari):
     urun = next((u for u in self.urunlistem if u["ürünno"] == ürünno), None)
     if not urun:
        print("Ürün bulunamadı.")
        return False

     if not self.urun_tarih_kontrol(urun):
        print("Bu ürün için teklif verme süresi dolmuş.")
        self.teklif_kazanan(ürünno)
        return False
     

    # Eğer ürün için teklif varsa, en yüksek teklifi kontrol et
     if teklif_miktari < urun["fiyat"]:
        print(f"Teklif, mevcut fiyat olan {urun['fiyat']} TL'den düşük olamaz.")
        return False
     
     mevcut_teklifler = self.teklif_listesi.get(ürünno, [])

     if mevcut_teklifler:
        en_yuksek_teklif = max(mevcut_teklifler, key=lambda x: x["teklif"])
        if teklif_miktari <= en_yuksek_teklif["teklif"]:
            print("Teklifiniz, mevcut en yüksek tekliften daha yüksek olmalıdır.")
            return False
        # En yüksek teklifi geçiyorsa eski teklifi kaldırıyoruz
        mevcut_teklifler.remove(en_yuksek_teklif)
    
    # Yeni teklifi ekliyoruz
     mevcut_teklifler.append({"kullanici_ad": kullanici_ad, "teklif": teklif_miktari})
     self.teklif_listesi[ürünno] = mevcut_teklifler  # Güncel teklifi kaydet
     urun["fiyat"] = teklif_miktari
     self.urun_dosyaya_yaz()  # Ürün listesini kaydet

     self.teklif_dosyaya_yaz()  # Dosyaya kaydet

     print(f"{kullanici_ad} tarafından {ürünno} numaralı ürüne {teklif_miktari} TL teklif verildi.")
     return True

    def urun_tarih_kontrol(self, urun):
      
      simdiki_tarih = datetime.datetime.now()  # Şu anki tarih ve saat
      baslangic = datetime.datetime.strptime(urun["başlangictarihi"], "%Y-%m-%d")  # Başlangıç tarihi
      bitis = datetime.datetime.strptime(urun["bitistarihi"], "%Y-%m-%d")  # Bitiş tarihi
    

    # Tarihlerin karşılaştırılması: Başlangıç tarihi <= Şu anki tarih <= Bitiş tarihi
      if baslangic <= simdiki_tarih <= bitis:
        return True  # Ürün belirtilen tarihler arasında
      
      else:
        return False  # Ürün tarihler dışında


    
    def teklif_kazanan(self, ürünno):
     urun = next((u for u in self.urunlistem if u["ürünno"] == ürünno), None)
     if not urun:
        print("Ürün bulunamadı.")
        return None
     
     
    # Teklif listesinden en yüksek teklifi al
     mevcut_teklifler = self.teklif_listesi.get(ürünno, [])
     if not mevcut_teklifler:
        print("Hiç teklif verilmemiş.")
        return None

     en_yuksek_teklif = max(mevcut_teklifler, key=lambda x: x["teklif"])

    # Kazananı bildir
     print(f"{ürünno} numaralı ürünün kazananı: {en_yuksek_teklif['kullanici_ad']} ({en_yuksek_teklif['teklif']} TL)")

     return en_yuksek_teklif["kullanici_ad"]



class Kayıt(Kulanici):
    def  __init__(self,ad,soyad,telefonnumarası,tc,kulanıcıad,kulanıcımail,kulanıcısifre):

        super().__init__(kulanıcıad,kulanıcımail,kulanıcısifre)
        self.ad=ad
        self.soyad=soyad
        self.telefonnumarası=telefonnumarası
        self.tc=tc
        self.kulanıcıad = kulanıcıad  # Bu satır eklendi
        self.kulanıcımail = kulanıcımail
        self.kulanıcısifre = kulanıcısifre

    #3
    @classmethod
    def soz(self):#abstract metot ve polymorphism
        print("En yüksek teklif kazananı belirler.")
        
    
    
    #public
    def yenikayıt(self):
        return {
            "ad":self.ad,

            "soyad":self.soyad,

            "tc":self.tc,

            "kulanıcıad": self.kulanıcıad,

            "telefonnumarası": self.telefonnumarası,

            "kulanıcımail": self.kulanıcımail,

            "kulanıcısifre":self.kulanıcısifre



        }
    
    
class Yonetici(Kulanici):#kalıtım
    
    def __init__(self,Yad,Ysoyad,Ytelefonnumarası,Ytc, kulanıcıad, kulanıcımail, kulanıcısifre) -> None:
         
         super().__init__(kulanıcıad, kulanıcımail, kulanıcısifre)

         self.ad=Yad
         self.soyad=Ysoyad
         self.telefonnumarası=Ytelefonnumarası
         self.tc=Ytc
    @classmethod
    def soz(self):#abstract metot aynı zamanda birden fazla yerde kulandım için polymorphism
        print("Bir müzayede , her yöneticisi teklifin ardındaki hikayeyi görebilen, her anlaşmanın değerini bilen bir stratejisttir.")
    

    def yeni_yöneticiler(self):
        return {
            "ad":self.ad,

            "soyad":self.soyad,

            "tc":self.tc,

            "telefonnumarası": self.telefonnumarası,

            "Ykulanıcı adı": self.kulanıcıad,

            "Ykulanıcısifre":self.kulanıcısifre,

            "Ykulanıcımail": self.kulanıcımail
        }
    
    

    def urunekle( ürünisim,ürünno, fiyat,başlangictarihi,bitistarihi):
          urun = {"isim": ürünisim, "ürünno":ürünno, 
            "fiyat": fiyat,"başlangictarihi":başlangictarihi, 
           "bitistarihi" :bitistarihi
           }
          
          return urun
        

    def urunsil( urunno):
       return urunno

    
    def urun_tarih_kontrol(self, urun):
    
       simdiki_tarih = datetime.datetime.now()  # Şu anki tarihi alır
       baslangic = urun["başlangictarihi"]
       bitis = urun["bitistarihi"]

       if baslangic <= simdiki_tarih <= bitis:
        return True  # Ürün belirtilen tarihler arasında
       else:
        return False  # Ürün tarihler dışında


#___________________________________________________________________________________________________



class Muzayede:
  def __init__(self) -> None:
        self.liste=listelerim()
  
  def  menu(self):
  
         while True:
            print("_______________________________________________________________________________________")
            print()
            print("                                ONLİNE MÜZAYEDE SİSTEMİ")
            print()
            print("_________________________________________________________________________________________")
            print()

            print("Giriş yapmak için  1'e tıklayınız   ")
            print()
            print("Kayıt olmak için 2'ye tıklayınız  ")
            print()
            print("Çıkış yapmak için  Q/q 'ya tıklayınız  ")
            print()
         
            secim=input("Seçiminizi giriniz  :")
            if secim=="1":

                while True:
                    print(".....................................................................")
                    print("Kullanıcı girişi için 1'e tıklayınız")
                    print()
                    print("Yönetici  girişi için 2'ye tıklayınız")
                    print()
                    print("Çıkış yapmak için  q'ya tıklayınız  ")
                    print()
                    print(".....................................................................")


                    secim1=input("Seçiminizi giriniz :")



                    if secim1=="1":
                      
                        kulanıcıadi=input("Kullanıcı  adınızı giriniz  :")

                        kulanıcımail=input("Mail adresinizi giriniz  :")

                        sifre=input("Şifrenizi giriniz  :")
                        if self.liste.giris_yap(kulanıcıadi,kulanıcımail,sifre)==True:
                        
                        
                             print("Sisteme Hoş Geldiniz "+ kulanıcıadi)
                             while True:
                                print("......................................................................")

                                Kayıt.soz()
                                print(" ")
                                print("Ürün için teklifte bulunmak için 1'e basınız   ")
                                print("Müzayede arşivine gitmek için  2'ye basınız  ")
                                print("Bilgilerime gitmek için  3'e tıklayınız   ")
                                print("Çıkış için q'ya basınız")
                                print("........................................................................")
                               

                                secim2=input("seçiminizi giriniz")
                                if secim2 == "1":
                                    if self.liste.urun_goster()==False:
                                        continue
                                    else: 


                                     try:
                                         urun_no = int(input("Teklif vermek istediğiniz ürün numarasını girin: "))
                                     except ValueError:
                                           print("Lütfen geçerli bir ürün numarası girin.")
                                           continue

                                     teklif = int(input("Teklifinizi giriniz  : "))
                                     while True :
                                      if teklif<=0:
                                         print("teklif 0 TL veya - TL olamaz tekrar giriniz")
                                      else :
                                         self.liste.teklif_ver(kulanıcıadi, urun_no, teklif)
                                         break

                                elif secim2 == "2":
                                     self.liste.urun_goster()

                                elif secim2=="3":
                                    self.liste.kulanicibilgileri(kulanıcıadi)

                                    
                                elif secim2 == 'Q' or secim2 == 'q':
                                    break

                                else:
                                    print("Hatalı giriş yapıldı.")
                            


     
                        else:
                            print("kulanıcı adı,mail veya şifre hatalı girildi")
                    elif secim1=="2":
                       
                        yoneticikulanıcıadi=input("Yönetici kullanıcı adınızı giriniz  :")
                        print(" ")
                        yoneticikulanıcımail=input(" Yönetici mailinizi giriniz  :")
                        print("")
                        yoneticisifre=input("şifrenizi giriniz  :")
                        print("")
                        
                        

                        if  self.liste.yöneticigirisyap(yoneticikulanıcıadi,yoneticikulanıcımail,yoneticisifre):
                             print("Sisteme Hoş Geldin "+ yoneticikulanıcıadi)

                             while True:
                                print(".........................................................................")
                                Yonetici.soz()
                                print("")
                                print("ürün eklemek için 1'e basınız")
                                print("ürün silmek için 2'ye basınız ")
                                print("yönetici eklemek için 3'e basınız ")
                                print("bilgilerime gitmek için  4'e basınız")
                                print("çıkış için q'ya basınız")
                                print(".........................................................................")
                               

                                secim3=input("seciminizi giriniz")

                                if secim3=="1":

                                    urun=input("Ürün adı giriniz  :")
                                    print(" ")

                                    urunler = set()
                                    while True:
                                         urunnosu = random.randint(1000, 9999)  # 1000 ile 9999 arasında bir sayı
                                         if urunnosu not in urunler:  # Eğer ürün numarası daha önce oluşturulmadıysa
                                           urunler.add(urunnosu)  # Ürün numarasını küme ekle
                                           break 
                                    
                                    print(" ")

                                    while True:
                                            başlangıctarihi = input("Başlangıç tarihini girin (YYYY-AA-GG): ")
                                            if self.liste.tarih_dogrula(başlangıctarihi):
                                                    break
                                            else:
                                                 print("Hatalı tarih formatı! Lütfen 'YYYY-AA-GG' formatında tarih girin.")

                                    while True:
                                        bitistarihi= input("Bitiş tarihini girin (YYYY-AA-GG): ")
                                        if self.liste.tarih_dogrula(bitistarihi):
                                           break
                                        else:
                                           print("Hatalı tarih formatı! Lütfen 'YYYY-AA-GG' formatında tarih girin.")
                                    while True:
                                      başlangıcfiyatı=int(input("Başlangıç  fiyatı giriniz  :"))
                                      if başlangıcfiyatı<=0:
                                        print(" başlangıç fiyatı 0 TL veya - TL olamaz ")
                                      else :
                                         break
                                   
                                    
                                    
                                    urunum= Yonetici.urunekle(urun,urunnosu,başlangıcfiyatı,başlangıctarihi,bitistarihi)
                                    self.liste.urun_ekle(urunum)
                                    print("ürün eklendi...")


                                elif secim3=="2":

                                    urunnosu=int(input("ürün numarasınız giriniz"))
                                    urunum=Yonetici.urunsil(urunnosu)
                                    self.liste.urun_sil(urunum)
                                    print("ürün silindi")


                                elif  secim3=="3":

                                    Yad=input(" Yönetici  adı giriniz  :")
                                    
                                    Ysoyad=input("Yönetici  soyadı giriniz  :")

                                    Ytelefonnumarası=int(input("Yönetici  telefon numarası giriniz  :"))

                                    Ytc=int(input("TC  kimlik numarasını giriniz  :"))

                                    kulanıcıad=input("Kulanıcı  adı giriniz  :")

                                    kulanıcımail= input(" Mail adresini giriniz") 

                                    kulanıcısifre=input("Yöneticiye özel şifre  belirleyiniz")


                                    yeni_yönetmenler= Yonetici(Yad,Ysoyad,Ytelefonnumarası,Ytc, kulanıcıad, kulanıcımail, kulanıcısifre)

                                    self.liste.yöneticiekle(yeni_yönetmenler.yeni_yöneticiler())

                                    print("Yeni bir yönetici eklendi...")

                                    #########################


                                elif secim3=="4":

                                    self.liste.Yöneticibilgileri( yoneticikulanıcıadi)

                                elif  secim3=="q" or secim3=="Q":
                                    break
                                else:
                                    print("hatalı giriş yaptınız")


                                

                                 ######################
                        else: 
                            print("hatalı giriş yaptınız")
                        
                    elif  secim1=="q" or secim1=="Q":
            
                        break
                    
                    else:
                        print("hatalı giriş yaptınız")

                    




          


        
            elif secim=="2":
              
              while True:
                ad = input("Adınızı giriniz : ")
                if len(ad) >= 3 and ad.isalpha():
                  break
                else:
                    print("Ad en az 3 karakter uzunluğunda olmalı ve yalnızca harflerden oluşmalıdır.")

    # Soyadın yalnızca harflerden oluşmasını ve en az 3 karakter olmasını kontrol etme
              while True:
                soyad = input("Soyadınızı giriniz : ")
                if len(soyad) >= 3 and soyad.isalpha():
                  break
                else:
                   print("Soyad en az 3 karakter uzunluğunda olmalı ve yalnızca harflerden oluşmalıdır.")

    # TC Kimlik numarasının 11 haneli olması gerektiğini kontrol etme
              while True:
                  tc = input("11 haneli TC Kimlik numaranızı giriniz: ")
                  if len(tc) == 11 and tc.isdigit():
                     break
                  else:
                     print("Hatalı TC Kimlik numarası. Lütfen 11 haneli bir sayı giriniz.")


              kulanıcıadı=input("bir kulanıcı adı  belirleyiniz")

             
              while True:
                telefonnumarası = input("Telefon numaranızı giriniz: ")
                if telefonnumarası.isdigit() and len(telefonnumarası) == 10:
                  break
                else:
                   print("Geçersiz telefon numarası. Lütfen yalnızca 10 haneli rakamlar giriniz.")


              while True:
                kulanıcımail = input("Mail adresinizi giriniz : ")
                if kulanıcımail.endswith('@mail.com'):
                   break
                else:
                   print("Geçersiz mail adresi. Mail adresiniz '@mail.com' ile bitmeli.")
    

              while True:
                kulanıcısifre = input("Şifre belirleyiniz : ")
                if len(kulanıcısifre) >= 6 and \
                  any(c.islower() for c in kulanıcısifre) and \
                  any(c.isupper() for c in kulanıcısifre) and \
                  any(c.isdigit() for c in kulanıcısifre):
                   break
                else:
                    print("Şifre geçersiz. Şifre en az 6 karakter uzunluğunda olmalı, en az 1 büyük harf, 1 küçük harf ve 1 rakam içermelidir.")
    
              yeniekleme=Kayıt(ad,soyad,telefonnumarası,tc,kulanıcıadı,kulanıcımail,kulanıcısifre)

            
              self.liste.kayıt_ekle(yeniekleme.yenikayıt())
              print("kayıt yapma işleminiz tamamlanmıştır")
            elif  secim=="q" or secim=="Q":
            
                break
            else:
                print("hatalı giriş yaptınız")
            

x=Muzayede ()
x.menu()
        
        
