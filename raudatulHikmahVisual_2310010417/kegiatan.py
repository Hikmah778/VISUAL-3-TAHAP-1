# This Python file uses the following encoding: utf-8
import sys
from PySide6.QtWidgets import QApplication, QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud import crud

class Kegiatan(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        loader = QUiLoader()
        self.ui = loader.load(QFile("kegiatan.ui"), self)
        self.aksi = crud()
        self.tampilData()
        self.ui.btnSimpan.clicked.connect(self.simpan)
        self.ui.btnUbah.clicked.connect(self.ubah)
        self.ui.btnHapus.clicked.connect(self.hapus)
        self.ui.btnBersih.clicked.connect(self.bersih)

    def bersih(self):
        self.ui.editID.clear()
        self.ui.editNama.clear()
        self.ui.editTanggal.clear()
        self.ui.editTempat.clear()

    def simpan(self):
        if not self.ui.editID.text():
            QMessageBox.warning(self, "Eror", "ID Kosong")
            return
        self.aksi.simpanKegiatan(self.ui.editID.text(), self.ui.editNama.text(), self.ui.editTanggal.text(), self.ui.editTempat.text())
        self.tampilData()
        self.bersih()

    def ubah(self):
        self.aksi.ubahKegiatan(self.ui.editID.text(), self.ui.editNama.text(), self.ui.editTanggal.text(), self.ui.editTempat.text())
        self.tampilData()
        self.bersih()

    def hapus(self):
        self.aksi.hapusKegiatan(self.ui.editID.text())
        self.tampilData()
        self.bersih()

    def tampilData(self):
        data = self.aksi.dataKegiatan()
        self.ui.tabelKegiatan.setRowCount(0)
        for i, row in enumerate(data):
            self.ui.tabelKegiatan.insertRow(i)
            self.ui.tabelKegiatan.setItem(i, 0, QTableWidgetItem(str(row['id_kegiatan'])))
            self.ui.tabelKegiatan.setItem(i, 1, QTableWidgetItem(str(row['nama_kegiatan'])))
            self.ui.tabelKegiatan.setItem(i, 2, QTableWidgetItem(str(row['tanggal'])))
            self.ui.tabelKegiatan.setItem(i, 3, QTableWidgetItem(str(row['tempat'])))
