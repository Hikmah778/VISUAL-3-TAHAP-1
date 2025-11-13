# This Python file uses the following encoding: utf-8
import sys
from PySide6.QtWidgets import QApplication, QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud import crud

class UKM(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        loader = QUiLoader()
        self.ui = loader.load(QFile("ukm.ui"), self)
        self.aksi = crud()
        self.tampilData()
        self.ui.btnSimpan.clicked.connect(self.simpan)
        self.ui.btnUbah.clicked.connect(self.ubah)
        self.ui.btnHapus.clicked.connect(self.hapus)
        self.ui.btnBersih.clicked.connect(self.bersih)

    def bersih(self):
        self.ui.editID.clear()
        self.ui.editNama.clear()
        self.ui.editAlamat.clear()
        self.ui.editJenis.clear()
        self.ui.editTahun.clear()
        self.ui.editKec.clear()
        self.ui.editNomor.clear()
        self.ui.editInfo.clear()
        self.ui.editLokasi.clear()

    def simpan(self):
        if not self.ui.editID.text():
            QMessageBox.warning(self, "Eror", "ID Kosong")
            return
        self.aksi.simpanUKM(
            self.ui.editID.text(), self.ui.editNama.text(), self.ui.editAlamat.text(),
            self.ui.editJenis.text(), self.ui.editTahun.text(), self.ui.editKec.text(),
            self.ui.editNomor.text(), self.ui.editInfo.text(), self.ui.editLokasi.text()
        )
        self.tampilData()
        self.bersih()

    def ubah(self):
        self.aksi.ubahUKM(
            self.ui.editID.text(), self.ui.editNama.text(), self.ui.editAlamat.text(),
            self.ui.editJenis.text(), self.ui.editTahun.text(), self.ui.editKec.text(),
            self.ui.editNomor.text(), self.ui.editInfo.text(), self.ui.editLokasi.text()
        )
        self.tampilData()
        self.bersih()

    def hapus(self):
        self.aksi.hapusUKM(self.ui.editID.text())
        self.tampilData()
        self.bersih()

    def tampilData(self):
        data = self.aksi.dataUKM()
        self.ui.tabelUKM.setRowCount(0)
        for i, row in enumerate(data):
            self.ui.tabelUKM.insertRow(i)
            self.ui.tabelUKM.setItem(i, 0, QTableWidgetItem(str(row['id_ukm'])))
            self.ui.tabelUKM.setItem(i, 1, QTableWidgetItem(str(row['nama_ukm'])))
            self.ui.tabelUKM.setItem(i, 2, QTableWidgetItem(str(row['alamat'])))
            self.ui.tabelUKM.setItem(i, 3, QTableWidgetItem(str(row['jenis_usaha'])))
            self.ui.tabelUKM.setItem(i, 4, QTableWidgetItem(str(row['tahun_berdiri'])))
