
# ================= ID COUNTERS =================
seyahat_id_counter = 1
konaklama_id_counter = 1
plan_id_counter = 1


# ================= SAFE INPUT =================
def safe_int(prompt):
    while True:
        value = input(prompt).strip()
        if value.isdigit():
            return int(value)
        print("Hatalı giriş! Sadece sayı gir.")


# ================= SEYAHAT =================
class Seyahat:
    def __init__(self, gidis_yeri, tarih):
        global seyahat_id_counter

        self.seyahat_id = seyahat_id_counter
        seyahat_id_counter += 1

        self.gidis_yeri = gidis_yeri
        self.tarih = tarih
        self.konaklama = None
        self.plan = None

    def __str__(self):
        return f"[{self.seyahat_id}] {self.gidis_yeri} | {self.tarih}"


# ================= KONAKLAMA =================
class Konaklama:
    def __init__(self, otel_adi, fiyat):
        global konaklama_id_counter

        self.konaklama_id = konaklama_id_counter
        konaklama_id_counter += 1

        self.otel_adi = otel_adi
        self.fiyat = fiyat

    def __str__(self):
        return f"{self.otel_adi} | {self.fiyat} TL"


# ================= PLAN =================
class Plan:
    def __init__(self, rota, aktiviteler):
        global plan_id_counter

        self.plan_id = plan_id_counter
        plan_id_counter += 1

        self.rota = rota
        self.aktiviteler = aktiviteler

    def __str__(self):
        akt = ", ".join(self.aktiviteler)
        return f"Rota: {self.rota} | Aktiviteler: {akt}"


# ================= SYSTEM =================
class Sistem:
    def __init__(self):
        self.seyahatler = []

    def seyahat_ekle(self, s):
        self.seyahatler.append(s)

    def seyahat_bul(self, sid):
        return next((s for s in self.seyahatler if s.seyahat_id == sid), None)

    # 🔴 SEYAHAT SİL
    def seyahat_sil(self, sid):
        for s in self.seyahatler:
            if s.seyahat_id == sid:
                self.seyahatler.remove(s)
                return True
        return False


# ================= MENU =================
def menu():
    s = Sistem()

    while True:
        print("\n===== SEYAHAT PLANLAMA =====")
        print("1- Seyahat Ekle")
        print("2- Seyahat Listele")
        print("3- Konaklama Ekle")
        print("4- Plan Ekle")
        print("5- Seyahat Detay Göster")
        print("6- Seyahat Sil")
        print("0- Çıkış")

        secim = input("Seçim: ")

        # 1 SEYAHAT EKLE
        if secim == "1":
            yer = input("Gidilecek yer: ")
            tarih = input("Tarih(yil-ay-gun) formatinda: ")
            s.seyahat_ekle(Seyahat(yer, tarih))

        # 2 LISTE
        elif secim == "2":
            if not s.seyahatler:
                print("Seyahat yok")
            else:
                for x in s.seyahatler:
                    print(x)

        # 3 KONAKLAMA
        elif secim == "3":
            for x in s.seyahatler:
                print(x)

            sid = safe_int("Seyahat ID: ")
            sey = s.seyahat_bul(sid)

            if not sey:
                print("Bulunamadı")
                continue

            otel = input("Otel adı: ")
            fiyat = safe_int("Fiyat: ")

            sey.konaklama = Konaklama(otel, fiyat)
            print("Konaklama eklendi")

        # 4 PLAN
        elif secim == "4":
            for x in s.seyahatler:
                print(x)

            sid = safe_int("Seyahat ID: ")
            sey = s.seyahat_bul(sid)

            if not sey:
                print("Bulunamadı")
                continue

            rota = input("Rota: ")
            aktiviteler = input("Aktiviteler (virgül): ").split(",")

            sey.plan = Plan(rota, [a.strip() for a in aktiviteler])
            print("Plan eklendi")

        # 5 DETAY
        elif secim == "5":
            for x in s.seyahatler:
                print(x)

            sid = safe_int("Seyahat ID: ")
            sey = s.seyahat_bul(sid)

            if not sey:
                print("Bulunamadı")
                continue

            print("\n--- DETAY ---")
            print(sey)

            if sey.konaklama:
                print("Konaklama:", sey.konaklama)

            if sey.plan:
                print("Plan:", sey.plan)

        # 🔴 6 SİL
        elif secim == "6":
            if not s.seyahatler:
                print("Seyahat yok")
                continue

            for x in s.seyahatler:
                print(x)

            sid = safe_int("Silinecek Seyahat ID: ")

            if s.seyahat_sil(sid):
                print("Seyahat silindi")
            else:
                print("Seyahat bulunamadı")

        elif secim == "0":
            break

        else:
            print("Hatalı seçim")


menu()