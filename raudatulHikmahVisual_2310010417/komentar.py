# This Python file uses the following encoding: utf-8
import sys
from PySide6.QtWidgets import QApplication, QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud import crud

class Komentar(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        loader = QUiLoader()
        self.ui = loader.load(QFile("komentar.ui"), self)
        self.aksi = crud()
        self.tampilData()
        self.ui.btnSimpan.clicked.connect(self.simpan)
        self.ui.btnUbah.clicked.connect(self.ubah)
        self.ui.btnHapus.clicked.connect(self.hapus)
        self.ui.btnBersih.clicked.connect(self.bersih)

    def bersih(self):
        self.ui.editID.clear()
        self.ui.editID_UKM.clear()
        self.ui.editReply.clear()
        self.ui.editNama.clear()
        self.ui.editEmail.clear()
        self.ui.editIsi.clear()
        self.ui.editTanggal.clear()

    def simpan(self):
        if not self.ui.editID.text():
            QMessageBox.warning(self, "Eror", "ID Kosong")
            return
        self.aksi.simpanKomentar(self.ui.editID.text(), self.ui.editID_UKM.text(), self.ui.editReply.text(),
                                 self.ui.editNama.text(), self.ui.editEmail.text(), self.ui.editIsi.text(), self.ui.editTanggal.text())
        self.tampilData()
        self.bersih()

    def ubah(self):
        self.aksi.ubahKomentar(self.ui.editID.text(), self.ui.editID_UKM.text(), self.ui.editReply.text(),
                               self.ui.editNama.text(), self.ui.editEmail.text(), self.ui.editIsi.text(), self.ui.editTanggal.text())
        self.tampilData()
        self.bersih()

    def hapus(self):
        self.aksi.hapusKomentar(self.ui.editID.text())
        self.tampilData()
        self.bersih()

    def tampilData(self):
        data = self.aksi.dataKomentar()
        self.ui.tabelKomentar.setRowCount(0)
        for i, row in enumerate(data):
            self.ui.tabelKomentar.insertRow(i)
            self.ui.tabelKomentar.setItem(i, 0, QTableWidgetItem(str(row['id_komen'])))
            self.ui.tabelKomentar.setItem(i, 1, QTableWidgetItem(str(row['nama_komen'])))
            self.ui.tabelKomentar.setItem(i, 2, QTableWidgetItem(str(row['email_komen'])))
            self.ui.tabelKomentar.setItem(i, 3, QTableWidgetItem(str(row['isi_komen'])))
