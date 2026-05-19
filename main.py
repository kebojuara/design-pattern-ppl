from abc import ABC, abstractmethod
from datetime import datetime

class Observer(ABC):
    @abstractmethod
    def update(self, pesan):
        pass

class Subject:
    def __init__(self):
        self._observers = []

    def tambah_observer(self, observer):
        if observer not in self._observers:
            self._observers.append(observer)

    def hapus_observer(self, observer):
        if observer in self._observers:
            self._observers.remove(observer)

    def beritahu(self, pesan):
        for observer in self._observers:
            observer.update(pesan)

class User(Observer):
    def __init__(self, user_id, nama, email):
        self.user_id = user_id
        self.nama = nama
        self.email = email
        self.notifikasi = []

    def update(self, pesan):
        self.notifikasi.append(pesan)
        print(f"Notifikasi untuk {self.nama}: {pesan}")

    def lihat_notifikasi(self):
        if len(self.notifikasi) == 0:
            print("Belum ada notifikasi")
        else:
            for index, pesan in enumerate(self.notifikasi, start=1):
                print(f"{index}. {pesan}")

class PenggunaJasa(User):
    def buat_pemesanan(self, pemesanan):
        pemesanan.ubah_status("Menunggu Konfirmasi Penyedia Jasa")

    def ajukan_tawaran(self, negosiasi, nilai):
        negosiasi.ajukan_tawaran(self, nilai)

class PenyediaJasa(User):
    def setujui_tawaran(self, negosiasi):
        negosiasi.setujui()

    def tolak_tawaran(self, negosiasi):
        negosiasi.tolak()

    def konfirmasi_pemesanan(self, pemesanan):
        pemesanan.ubah_status("Dikonfirmasi Penyedia Jasa")

class Admin(User):
    def pantau(self, objek):
        print(f"Admin memantau {objek}")

class Notifikasi:
    def __init__(self, tipe, konten):
        self.tipe = tipe
        self.konten = konten
        self.waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def format(self):
        return f"[{self.waktu}] {self.tipe}: {self.konten}"

class Jasa:
    def __init__(self, jasa_id, nama_jasa, harga_dasar):
        self.jasa_id = jasa_id
        self.nama_jasa = nama_jasa
        self.harga_dasar = harga_dasar
        self.status = "Aktif"

    def __str__(self):
        return f"{self.nama_jasa} - Rp{self.harga_dasar:,.0f}"

class Negosiasi(Subject):
    def __init__(self, negosiasi_id, jasa, pengguna_jasa, penyedia_jasa):
        super().__init__()
        self.negosiasi_id = negosiasi_id
        self.jasa = jasa
        self.pengguna_jasa = pengguna_jasa
        self.penyedia_jasa = penyedia_jasa
        self.status = "Berjalan"
        self.harga_awal = jasa.harga_dasar
        self.harga_disepakati = 0
        self.riwayat_tawaran = []
        self.tambah_observer(pengguna_jasa)
        self.tambah_observer(penyedia_jasa)

    def ajukan_tawaran(self, pengirim, nilai):
        if nilai <= 0:
            print("Nilai tawaran harus lebih dari 0")
            return
        self.riwayat_tawaran.append((pengirim.nama, nilai))
        pesan = Notifikasi("Bidding", f"{pengirim.nama} mengajukan tawaran Rp{nilai:,.0f} untuk {self.jasa.nama_jasa}").format()
        self.beritahu(pesan)

    def setujui(self):
        if len(self.riwayat_tawaran) == 0:
            print("Belum ada tawaran")
            return
        self.harga_disepakati = self.riwayat_tawaran[-1][1]
        self.status = "Sepakat"
        pesan = Notifikasi("Kesepakatan", f"Harga disepakati sebesar Rp{self.harga_disepakati:,.0f}").format()
        self.beritahu(pesan)

    def tolak(self):
        self.status = "Ditolak"
        pesan = Notifikasi("Bidding", "Negosiasi harga ditolak oleh penyedia jasa").format()
        self.beritahu(pesan)

class Pemesanan(Subject):
    def __init__(self, pemesanan_id, jasa, pengguna_jasa, penyedia_jasa, harga_disepakati):
        super().__init__()
        self.pemesanan_id = pemesanan_id
        self.jasa = jasa
        self.pengguna_jasa = pengguna_jasa
        self.penyedia_jasa = penyedia_jasa
        self.harga_disepakati = harga_disepakati
        self.status = "Draft"
        self.tambah_observer(pengguna_jasa)
        self.tambah_observer(penyedia_jasa)

    def ubah_status(self, status_baru):
        self.status = status_baru
        pesan = Notifikasi("Pemesanan", f"Status pemesanan {self.jasa.nama_jasa} berubah menjadi {self.status}").format()
        self.beritahu(pesan)

    def batalkan(self, alasan):
        self.status = "Dibatalkan"
        pesan = Notifikasi("Pembatalan", f"Pemesanan dibatalkan. Alasan: {alasan}").format()
        self.beritahu(pesan)

class AplikasiSKS:
    def __init__(self):
        self.pengguna = None
        self.penyedia = None
        self.admin = None
        self.jasa = None
        self.negosiasi = None
        self.pemesanan = None

    def setup_data(self):
        print("=== Input Data Pengguna Jasa ===")
        nama_pengguna = input("Nama pengguna jasa: ")
        email_pengguna = input("Email pengguna jasa: ")
        print("=== Input Data Penyedia Jasa ===")
        nama_penyedia = input("Nama penyedia jasa: ")
        email_penyedia = input("Email penyedia jasa: ")
        print("=== Input Data Jasa ===")
        nama_jasa = input("Nama jasa: ")
        harga = float(input("Harga dasar jasa: "))
        self.pengguna = PenggunaJasa("U001", nama_pengguna, email_pengguna)
        self.penyedia = PenyediaJasa("P001", nama_penyedia, email_penyedia)
        self.admin = Admin("A001", "Admin SKS", "admin@sks.id")
        self.jasa = Jasa("J001", nama_jasa, harga)
        self.negosiasi = Negosiasi("N001", self.jasa, self.pengguna, self.penyedia)
        print("Data awal berhasil dibuat")

    def menu(self):
        while True:
            print("\n=== Sistem Kerja Sidejob - Observer Pattern ===")
            print("1. Lihat data jasa")
            print("2. Ajukan tawaran harga")
            print("3. Setujui tawaran")
            print("4. Buat pemesanan")
            print("5. Konfirmasi pemesanan")
            print("6. Batalkan pemesanan")
            print("7. Lihat notifikasi pengguna jasa")
            print("8. Lihat notifikasi penyedia jasa")
            print("9. Keluar")
            pilihan = input("Pilih menu: ")
            if pilihan == "1":
                print(self.jasa)
            elif pilihan == "2":
                nilai = float(input("Masukkan nilai tawaran: "))
                self.pengguna.ajukan_tawaran(self.negosiasi, nilai)
            elif pilihan == "3":
                self.penyedia.setujui_tawaran(self.negosiasi)
            elif pilihan == "4":
                if self.negosiasi.status != "Sepakat":
                    print("Pemesanan hanya bisa dibuat setelah negosiasi sepakat")
                else:
                    self.pemesanan = Pemesanan("PM001", self.jasa, self.pengguna, self.penyedia, self.negosiasi.harga_disepakati)
                    self.pengguna.buat_pemesanan(self.pemesanan)
            elif pilihan == "5":
                if self.pemesanan is None:
                    print("Belum ada pemesanan")
                else:
                    self.penyedia.konfirmasi_pemesanan(self.pemesanan)
            elif pilihan == "6":
                if self.pemesanan is None:
                    print("Belum ada pemesanan")
                else:
                    alasan = input("Alasan pembatalan: ")
                    self.pemesanan.batalkan(alasan)
            elif pilihan == "7":
                self.pengguna.lihat_notifikasi()
            elif pilihan == "8":
                self.penyedia.lihat_notifikasi()
            elif pilihan == "9":
                print("Program selesai")
                break
            else:
                print("Pilihan tidak valid")

if __name__ == "__main__":
    aplikasi = AplikasiSKS()
    aplikasi.setup_data()
    aplikasi.menu()
