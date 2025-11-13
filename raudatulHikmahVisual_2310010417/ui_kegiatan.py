# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'kegiatan.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QFormLayout, QHeaderView, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QTableWidget,
    QTableWidgetItem, QWidget)

class Ui_FormKegiatan(object):
    def setupUi(self, FormKegiatan):
        if not FormKegiatan.objectName():
            FormKegiatan.setObjectName(u"FormKegiatan")
        FormKegiatan.resize(600, 500)
        self.formLayoutWidget = QWidget(FormKegiatan)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(50, 20, 431, 130))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.l1 = QLabel(self.formLayoutWidget)
        self.l1.setObjectName(u"l1")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.l1)

        self.editID = QLineEdit(self.formLayoutWidget)
        self.editID.setObjectName(u"editID")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.editID)

        self.l2 = QLabel(self.formLayoutWidget)
        self.l2.setObjectName(u"l2")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.l2)

        self.editNama = QLineEdit(self.formLayoutWidget)
        self.editNama.setObjectName(u"editNama")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.editNama)

        self.l3 = QLabel(self.formLayoutWidget)
        self.l3.setObjectName(u"l3")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.l3)

        self.editTanggal = QLineEdit(self.formLayoutWidget)
        self.editTanggal.setObjectName(u"editTanggal")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.editTanggal)

        self.l4 = QLabel(self.formLayoutWidget)
        self.l4.setObjectName(u"l4")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.l4)

        self.editTempat = QLineEdit(self.formLayoutWidget)
        self.editTempat.setObjectName(u"editTempat")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.editTempat)

        self.btnSimpan = QPushButton(FormKegiatan)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(60, 170, 90, 29))
        self.btnHapus = QPushButton(FormKegiatan)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(170, 170, 90, 29))
        self.btnUbah = QPushButton(FormKegiatan)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(280, 170, 90, 29))
        self.btnBersih = QPushButton(FormKegiatan)
        self.btnBersih.setObjectName(u"btnBersih")
        self.btnBersih.setGeometry(QRect(390, 170, 90, 29))
        self.tabelKegiatan = QTableWidget(FormKegiatan)
        if (self.tabelKegiatan.columnCount() < 4):
            self.tabelKegiatan.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabelKegiatan.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabelKegiatan.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tabelKegiatan.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tabelKegiatan.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        self.tabelKegiatan.setObjectName(u"tabelKegiatan")
        self.tabelKegiatan.setGeometry(QRect(50, 220, 500, 250))

        self.retranslateUi(FormKegiatan)

        QMetaObject.connectSlotsByName(FormKegiatan)
    # setupUi

    def retranslateUi(self, FormKegiatan):
        FormKegiatan.setWindowTitle(QCoreApplication.translate("FormKegiatan", u"Kegiatan", None))
        self.l1.setText(QCoreApplication.translate("FormKegiatan", u"ID Kegiatan", None))
        self.l2.setText(QCoreApplication.translate("FormKegiatan", u"Nama Kegiatan", None))
        self.l3.setText(QCoreApplication.translate("FormKegiatan", u"Tanggal", None))
        self.l4.setText(QCoreApplication.translate("FormKegiatan", u"Tempat", None))
        self.btnSimpan.setText(QCoreApplication.translate("FormKegiatan", u"Simpan", None))
        self.btnHapus.setText(QCoreApplication.translate("FormKegiatan", u"Hapus", None))
        self.btnUbah.setText(QCoreApplication.translate("FormKegiatan", u"Ubah", None))
        self.btnBersih.setText(QCoreApplication.translate("FormKegiatan", u"Bersih", None))
        ___qtablewidgetitem = self.tabelKegiatan.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("FormKegiatan", u"ID", None));
        ___qtablewidgetitem1 = self.tabelKegiatan.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("FormKegiatan", u"Nama", None));
        ___qtablewidgetitem2 = self.tabelKegiatan.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("FormKegiatan", u"Tanggal", None));
        ___qtablewidgetitem3 = self.tabelKegiatan.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("FormKegiatan", u"Tempat", None));
    # retranslateUi

