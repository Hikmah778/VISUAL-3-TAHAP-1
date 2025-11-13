# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'komentar.ui'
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

class Ui_FormKomentar(object):
    def setupUi(self, FormKomentar):
        if not FormKomentar.objectName():
            FormKomentar.setObjectName(u"FormKomentar")
        FormKomentar.resize(650, 600)
        self.formLayoutWidget = QWidget(FormKomentar)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(50, 20, 431, 220))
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

        self.editID_UKM = QLineEdit(self.formLayoutWidget)
        self.editID_UKM.setObjectName(u"editID_UKM")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.editID_UKM)

        self.l3 = QLabel(self.formLayoutWidget)
        self.l3.setObjectName(u"l3")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.l3)

        self.editReply = QLineEdit(self.formLayoutWidget)
        self.editReply.setObjectName(u"editReply")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.editReply)

        self.l4 = QLabel(self.formLayoutWidget)
        self.l4.setObjectName(u"l4")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.l4)

        self.editNama = QLineEdit(self.formLayoutWidget)
        self.editNama.setObjectName(u"editNama")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.editNama)

        self.l5 = QLabel(self.formLayoutWidget)
        self.l5.setObjectName(u"l5")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.l5)

        self.editEmail = QLineEdit(self.formLayoutWidget)
        self.editEmail.setObjectName(u"editEmail")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.editEmail)

        self.l6 = QLabel(self.formLayoutWidget)
        self.l6.setObjectName(u"l6")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.LabelRole, self.l6)

        self.editIsi = QLineEdit(self.formLayoutWidget)
        self.editIsi.setObjectName(u"editIsi")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.FieldRole, self.editIsi)

        self.l7 = QLabel(self.formLayoutWidget)
        self.l7.setObjectName(u"l7")

        self.formLayout.setWidget(6, QFormLayout.ItemRole.LabelRole, self.l7)

        self.editTanggal = QLineEdit(self.formLayoutWidget)
        self.editTanggal.setObjectName(u"editTanggal")

        self.formLayout.setWidget(6, QFormLayout.ItemRole.FieldRole, self.editTanggal)

        self.btnSimpan = QPushButton(FormKomentar)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(60, 260, 90, 29))
        self.btnHapus = QPushButton(FormKomentar)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(170, 260, 90, 29))
        self.btnUbah = QPushButton(FormKomentar)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(280, 260, 90, 29))
        self.btnBersih = QPushButton(FormKomentar)
        self.btnBersih.setObjectName(u"btnBersih")
        self.btnBersih.setGeometry(QRect(390, 260, 90, 29))
        self.tabelKomentar = QTableWidget(FormKomentar)
        if (self.tabelKomentar.columnCount() < 4):
            self.tabelKomentar.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabelKomentar.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabelKomentar.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tabelKomentar.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tabelKomentar.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        self.tabelKomentar.setObjectName(u"tabelKomentar")
        self.tabelKomentar.setGeometry(QRect(50, 310, 550, 250))

        self.retranslateUi(FormKomentar)

        QMetaObject.connectSlotsByName(FormKomentar)
    # setupUi

    def retranslateUi(self, FormKomentar):
        FormKomentar.setWindowTitle(QCoreApplication.translate("FormKomentar", u"Komentar", None))
        self.l1.setText(QCoreApplication.translate("FormKomentar", u"ID Komen", None))
        self.l2.setText(QCoreApplication.translate("FormKomentar", u"ID UKM", None))
        self.l3.setText(QCoreApplication.translate("FormKomentar", u"Reply From", None))
        self.l4.setText(QCoreApplication.translate("FormKomentar", u"Nama", None))
        self.l5.setText(QCoreApplication.translate("FormKomentar", u"Email", None))
        self.l6.setText(QCoreApplication.translate("FormKomentar", u"Isi", None))
        self.l7.setText(QCoreApplication.translate("FormKomentar", u"Tanggal", None))
        self.btnSimpan.setText(QCoreApplication.translate("FormKomentar", u"Simpan", None))
        self.btnHapus.setText(QCoreApplication.translate("FormKomentar", u"Hapus", None))
        self.btnUbah.setText(QCoreApplication.translate("FormKomentar", u"Ubah", None))
        self.btnBersih.setText(QCoreApplication.translate("FormKomentar", u"Bersih", None))
        ___qtablewidgetitem = self.tabelKomentar.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("FormKomentar", u"ID", None));
        ___qtablewidgetitem1 = self.tabelKomentar.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("FormKomentar", u"Nama", None));
        ___qtablewidgetitem2 = self.tabelKomentar.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("FormKomentar", u"Email", None));
        ___qtablewidgetitem3 = self.tabelKomentar.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("FormKomentar", u"Isi", None));
    # retranslateUi

