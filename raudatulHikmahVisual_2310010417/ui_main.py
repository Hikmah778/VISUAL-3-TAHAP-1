# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QLabel, QMainWindow, QMenu,
    QMenuBar, QSizePolicy, QStatusBar, QVBoxLayout,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        self.actionProduk = QAction(MainWindow)
        self.actionProduk.setObjectName(u"actionProduk")
        self.actionUKM = QAction(MainWindow)
        self.actionUKM.setObjectName(u"actionUKM")
        self.actionKegiatan = QAction(MainWindow)
        self.actionKegiatan.setObjectName(u"actionKegiatan")
        self.actionKomentar = QAction(MainWindow)
        self.actionKomentar.setObjectName(u"actionKomentar")
        self.actionPengurus = QAction(MainWindow)
        self.actionPengurus.setObjectName(u"actionPengurus")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.labelJudul = QLabel(self.centralwidget)
        self.labelJudul.setObjectName(u"labelJudul")
        font = QFont()
        font.setPointSize(20)
        font.setBold(True)
        self.labelJudul.setFont(font)
        self.labelJudul.setAlignment(Qt.AlignCenter)

        self.verticalLayout.addWidget(self.labelJudul)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 22))
        self.menuData = QMenu(self.menubar)
        self.menuData.setObjectName(u"menuData")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuData.menuAction())
        self.menuData.addAction(self.actionProduk)
        self.menuData.addAction(self.actionUKM)
        self.menuData.addAction(self.actionKegiatan)
        self.menuData.addSeparator()
        self.menuData.addAction(self.actionKomentar)
        self.menuData.addAction(self.actionPengurus)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Sistem Informasi Perikanan", None))
        self.actionProduk.setText(QCoreApplication.translate("MainWindow", u"Data Produk", None))
        self.actionUKM.setText(QCoreApplication.translate("MainWindow", u"Data UKM", None))
        self.actionKegiatan.setText(QCoreApplication.translate("MainWindow", u"Data Kegiatan", None))
        self.actionKomentar.setText(QCoreApplication.translate("MainWindow", u"Data Komentar", None))
        self.actionPengurus.setText(QCoreApplication.translate("MainWindow", u"Data Pengurus", None))
        self.labelJudul.setText(QCoreApplication.translate("MainWindow", u"SISTEM INFORMASI DATA PERIKANAN", None))
        self.menuData.setTitle(QCoreApplication.translate("MainWindow", u"Menu Data", None))
    # retranslateUi

