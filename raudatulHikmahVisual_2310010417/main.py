# This Python file uses the following encoding: utf-8
import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader

from produk import Produk
from ukm import UKM
from kegiatan import Kegiatan
from komentar import Komentar
from pengurus import Pengurus

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        loader = QUiLoader()
        self.ui = loader.load(QFile("main.ui"), self)

        self.ui.actionProduk.triggered.connect(self.buka_produk)
        self.ui.actionUKM.triggered.connect(self.buka_ukm)
        self.ui.actionKegiatan.triggered.connect(self.buka_kegiatan)
        self.ui.actionKomentar.triggered.connect(self.buka_komentar)
        self.ui.actionPengurus.triggered.connect(self.buka_pengurus)

    def buka_produk(self):
        self.window_produk = Produk()
        self.window_produk.show()

    def buka_ukm(self):
        self.window_ukm = UKM()
        self.window_ukm.show()

    def buka_kegiatan(self):
        self.window_kegiatan = Kegiatan()
        self.window_kegiatan.show()

    def buka_komentar(self):
        self.window_komentar = Komentar()
        self.window_komentar.show()

    def buka_pengurus(self):
        self.window_pengurus = Pengurus()
        self.window_pengurus.show()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.ui.show()
    sys.exit(app.exec())
