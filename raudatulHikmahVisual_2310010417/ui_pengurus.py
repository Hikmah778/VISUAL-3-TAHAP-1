# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'pengurus.ui'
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

class Ui_FormPengurus(object):
    def setupUi(self, FormPengurus):
        if not FormPengurus.objectName():
            FormPengurus.setObjectName(u"FormPengurus")
        FormPengurus.resize(600, 500)
        self.formLayoutWidget = QWidget(FormPengurus)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(50, 20, 431, 100))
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

        self.editJabatan = QLineEdit(self.formLayoutWidget)
        self.editJabatan.setObjectName(u"editJabatan")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.editJabatan)

        self.btnSimpan = QPushButton(FormPengurus)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(60, 140, 90, 29))
        self.btnHapus = QPushButton(FormPengurus)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(170, 140, 90, 29))
        self.btnUbah = QPushButton(FormPengurus)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(280, 140, 90, 29))
        self.btnBersih = QPushButton(FormPengurus)
        self.btnBersih.setObjectName(u"btnBersih")
        self.btnBersih.setGeometry(QRect(390, 140, 90, 29))
        self.tabelPengurus = QTableWidget(FormPengurus)
        if (self.tabelPengurus.columnCount() < 3):
            self.tabelPengurus.setColumnCount(3)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabelPengurus.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabelPengurus.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tabelPengurus.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        self.tabelPengurus.setObjectName(u"tabelPengurus")
        self.tabelPengurus.setGeometry(QRect(50, 190, 500, 280))

        self.retranslateUi(FormPengurus)

        QMetaObject.connectSlotsByName(FormPengurus)
    # setupUi

    def retranslateUi(self, FormPengurus):
        FormPengurus.setWindowTitle(QCoreApplication.translate("FormPengurus", u"Pengurus", None))
        self.l1.setText(QCoreApplication.translate("FormPengurus", u"ID Pengurus", None))
        self.l2.setText(QCoreApplication.translate("FormPengurus", u"Nama", None))
        self.l3.setText(QCoreApplication.translate("FormPengurus", u"Jabatan", None))
        self.btnSimpan.setText(QCoreApplication.translate("FormPengurus", u"Simpan", None))
        self.btnHapus.setText(QCoreApplication.translate("FormPengurus", u"Hapus", None))
        self.btnUbah.setText(QCoreApplication.translate("FormPengurus", u"Ubah", None))
        self.btnBersih.setText(QCoreApplication.translate("FormPengurus", u"Bersih", None))
        ___qtablewidgetitem = self.tabelPengurus.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("FormPengurus", u"ID", None));
        ___qtablewidgetitem1 = self.tabelPengurus.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("FormPengurus", u"Nama", None));
        ___qtablewidgetitem2 = self.tabelPengurus.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("FormPengurus", u"Jabatan", None));
    # retranslateUi

