# This Python file uses the following encoding: utf-8
import mysql.connector

class crud:
    def __init__(self):
        self.koneksiDB = mysql.connector.connect(
            host='localhost',
            user='root',
            password='',
            database='db_perikanan'
        )

    def simpanProduk(self, id_produk, id_ukm, nama_produk):
        kursor = self.koneksiDB.cursor()
        kursor.execute("INSERT INTO daftar_produk (id_produk, id_ukm, nama_produk) VALUES (%s, %s, %s)",
                       (id_produk, id_ukm, nama_produk))
        self.koneksiDB.commit()
        kursor.close()

    def ubahProduk(self, id_produk, id_ukm, nama_produk):
        kursor = self.koneksiDB.cursor()
        kursor.execute("UPDATE daftar_produk SET id_ukm=%s, nama_produk=%s WHERE id_produk=%s",
                       (id_ukm, nama_produk, id_produk))
        self.koneksiDB.commit()
        kursor.close()

    def hapusProduk(self, id_produk):
        kursor = self.koneksiDB.cursor()
        kursor.execute("DELETE FROM daftar_produk WHERE id_produk=%s", (id_produk,))
        self.koneksiDB.commit()
        kursor.close()

    def dataProduk(self):
        kursor = self.koneksiDB.cursor(dictionary=True)
        kursor.execute("SELECT * FROM daftar_produk ORDER BY id_produk ASC")
        return kursor.fetchall()

    def simpanUKM(self, id_ukm, nama_ukm, alamat, jenis_usaha, tahun, kec, nomor, info, lokasi):
        kursor = self.koneksiDB.cursor()
        sql = "INSERT INTO daftar_ukm (id_ukm, nama_ukm, alamat, jenis_usaha, tahun_berdiri, kecamatan, nomor, info, lokasi) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)"
        val = (id_ukm, nama_ukm, alamat, jenis_usaha, tahun, kec, nomor, info, lokasi)
        kursor.execute(sql, val)
        self.koneksiDB.commit()
        kursor.close()

    def ubahUKM(self, id_ukm, nama_ukm, alamat, jenis_usaha, tahun, kec, nomor, info, lokasi):
        kursor = self.koneksiDB.cursor()
        sql = "UPDATE daftar_ukm SET nama_ukm=%s, alamat=%s, jenis_usaha=%s, tahun_berdiri=%s, kecamatan=%s, nomor=%s, info=%s, lokasi=%s WHERE id_ukm=%s"
        val = (nama_ukm, alamat, jenis_usaha, tahun, kec, nomor, info, lokasi, id_ukm)
        kursor.execute(sql, val)
        self.koneksiDB.commit()
        kursor.close()

    def hapusUKM(self, id_ukm):
        kursor = self.koneksiDB.cursor()
        kursor.execute("DELETE FROM daftar_ukm WHERE id_ukm=%s", (id_ukm,))
        self.koneksiDB.commit()
        kursor.close()

    def dataUKM(self):
        kursor = self.koneksiDB.cursor(dictionary=True)
        kursor.execute("SELECT * FROM daftar_ukm ORDER BY id_ukm ASC")
        return kursor.fetchall()

    def simpanKegiatan(self, id_kegiatan, nama_kegiatan, tanggal, tempat):
        kursor = self.koneksiDB.cursor()
        kursor.execute("INSERT INTO kegiatan (id_kegiatan, nama_kegiatan, tanggal, tempat) VALUES (%s, %s, %s, %s)",
                       (id_kegiatan, nama_kegiatan, tanggal, tempat))
        self.koneksiDB.commit()
        kursor.close()

    def ubahKegiatan(self, id_kegiatan, nama_kegiatan, tanggal, tempat):
        kursor = self.koneksiDB.cursor()
        kursor.execute("UPDATE kegiatan SET nama_kegiatan=%s, tanggal=%s, tempat=%s WHERE id_kegiatan=%s",
                       (nama_kegiatan, tanggal, tempat, id_kegiatan))
        self.koneksiDB.commit()
        kursor.close()

    def hapusKegiatan(self, id_kegiatan):
        kursor = self.koneksiDB.cursor()
        kursor.execute("DELETE FROM kegiatan WHERE id_kegiatan=%s", (id_kegiatan,))
        self.koneksiDB.commit()
        kursor.close()

    def dataKegiatan(self):
        kursor = self.koneksiDB.cursor(dictionary=True)
        kursor.execute("SELECT * FROM kegiatan ORDER BY id_kegiatan ASC")
        return kursor.fetchall()

    def simpanKomentar(self, id_komen, id_ukm, reply_from, nama, email, isi, tanggal):
        kursor = self.koneksiDB.cursor()
        sql = "INSERT INTO komentar (id_komen, id_ukm, reply_from, nama_komen, email_komen, isi_komen, tanggal) VALUES (%s,%s,%s,%s,%s,%s,%s)"
        val = (id_komen, id_ukm, reply_from, nama, email, isi, tanggal)
        kursor.execute(sql, val)
        self.koneksiDB.commit()
        kursor.close()

    def ubahKomentar(self, id_komen, id_ukm, reply_from, nama, email, isi, tanggal):
        kursor = self.koneksiDB.cursor()
        sql = "UPDATE komentar SET id_ukm=%s, reply_from=%s, nama_komen=%s, email_komen=%s, isi_komen=%s, tanggal=%s WHERE id_komen=%s"
        val = (id_ukm, reply_from, nama, email, isi, tanggal, id_komen)
        kursor.execute(sql, val)
        self.koneksiDB.commit()
        kursor.close()

    def hapusKomentar(self, id_komen):
        kursor = self.koneksiDB.cursor()
        kursor.execute("DELETE FROM komentar WHERE id_komen=%s", (id_komen,))
        self.koneksiDB.commit()
        kursor.close()

    def dataKomentar(self):
        kursor = self.koneksiDB.cursor(dictionary=True)
        kursor.execute("SELECT * FROM komentar ORDER BY id_komen ASC")
        return kursor.fetchall()

    def simpanPengurus(self, id_pengurus, nama, jabatan):
        kursor = self.koneksiDB.cursor()
        kursor.execute("INSERT INTO pengurus (id_pengurus, nama_pengurus, jabatan) VALUES (%s, %s, %s)",
                       (id_pengurus, nama, jabatan))
        self.koneksiDB.commit()
        kursor.close()

    def ubahPengurus(self, id_pengurus, nama, jabatan):
        kursor = self.koneksiDB.cursor()
        kursor.execute("UPDATE pengurus SET nama_pengurus=%s, jabatan=%s WHERE id_pengurus=%s",
                       (nama, jabatan, id_pengurus))
        self.koneksiDB.commit()
        kursor.close()

    def hapusPengurus(self, id_pengurus):
        kursor = self.koneksiDB.cursor()
        kursor.execute("DELETE FROM pengurus WHERE id_pengurus=%s", (id_pengurus,))
        self.koneksiDB.commit()
        kursor.close()

    def dataPengurus(self):
        kursor = self.koneksiDB.cursor(dictionary=True)
        kursor.execute("SELECT * FROM pengurus ORDER BY id_pengurus ASC")
        return kursor.fetchall()
