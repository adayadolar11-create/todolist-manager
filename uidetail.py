# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Task_Details.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDateEdit, QDialog,
    QLabel, QPushButton, QSizePolicy, QTextEdit,
    QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(304, 332)
        Dialog.setStyleSheet(u"QWidget {\n"
"    background-color: #F7F1F8\n"
"}")
        self.dateEdit = QDateEdit(Dialog)
        self.dateEdit.setObjectName(u"dateEdit")
        self.dateEdit.setGeometry(QRect(10, 130, 121, 31))
        self.dateEdit.setStyleSheet(u"QDateEdit {\n"
"	font: 9pt \"MS Serif\";\n"
"    background-color: #f6edff;\n"
"    border: 2px solid #d6b6ff;\n"
"    border-radius: 12px;\n"
"    padding: 6px;\n"
"    color: #5a4a7a;\n"
"    font-size: 14px;\n"
"}\n"
"\n"
"QDateEdit::drop-down {\n"
"    border: none;\n"
"    width: 30px;\n"
"    background-color: transparent;\n"
"}\n"
"\n"
"QCalendarWidget QWidget {\n"
"    background-color: #fff6ff;\n"
"}\n"
"\n"
"QCalendarWidget QAbstractItemView {\n"
"    selection-background-color: #dcbcff;\n"
"    background-color: #f4eaff;\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"QCalendarWidget QToolButton {\n"
"    background-color: #e8d7ff;\n"
"    border: 1px solid #c4a6ff;\n"
"    border-radius: 8px;\n"
"    padding: 4px;\n"
"    font-weight: bold;\n"
"    color: #5a4a7a;\n"
"}\n"
"\n"
"QCalendarWidget QToolButton::menu-indicator {\n"
"    image: none;\n"
"}\n"
"\n"
"QCalendarWidget QSpinBox {\n"
"    background-color: #f6edff;\n"
"    border: none;\n"
"}\n"
"\n"
"QDateEdit::down-arrow {\n"
"    image: url(:/newPrefix/Calender_Arrow_Icon2.png);\n"
"    width: 18px;\n"
"    height: 18px;\n"
"}\n"
"QDateEdit {\n"
"    border: 2px solid #d7b9ff;\n"
"    border-radius: 10px;\n"
"    padding: 4px;\n"
"}\n"
"\n"
"QDateEdit::up-button, QDateEdit::down-button {\n"
"    width: 18px;\n"
"    height: 10px;\n"
"    subcontrol-origin: content;\n"
"    subcontrol-position: right;\n"
"}\n"
"\n"
"QDateEdit::up-button {\n"
"    subcontrol-position: right top;\n"
"}\n"
"\n"
"QDateEdit::down-button {\n"
"    subcontrol-position: right bottom;\n"
"}\n"
"\n"
"")
        self.dateEdit.setReadOnly(False)
        self.dateEdit.setMaximumDateTime(QDateTime(QDate(9999, 12, 29), QTime(19, 59, 59)))
        self.dateEdit.setCalendarPopup(True)
        self.pushButton_5 = QPushButton(Dialog)
        self.pushButton_5.setObjectName(u"pushButton_5")
        self.pushButton_5.setGeometry(QRect(10, 90, 121, 31))
        self.pushButton_5.setStyleSheet(u"QPushButton {\n"
"	font: 10pt \"Small Fonts\";\n"
"    background-color: #DCCBFF;\n"
"    color: #443C55;\n"
"    border-radius: 12px;\n"
"    padding: 8px 14px;\n"
"    font-size: 15px;\n"
"}\n"
"\n"
"")
        self.pushButton_6 = QPushButton(Dialog)
        self.pushButton_6.setObjectName(u"pushButton_6")
        self.pushButton_6.setGeometry(QRect(170, 90, 121, 31))
        self.pushButton_6.setStyleSheet(u"QPushButton {\n"
"	font: 10pt \"Small Fonts\";\n"
"    background-color: #DCCBFF;\n"
"    color: #443C55;\n"
"    border-radius: 12px;\n"
"    padding: 8px 14px;\n"
"    font-size: 15px;\n"
"}\n"
"\n"
"")
        self.pushButton_7 = QPushButton(Dialog)
        self.pushButton_7.setObjectName(u"pushButton_7")
        self.pushButton_7.setGeometry(QRect(90, 180, 121, 31))
        self.pushButton_7.setStyleSheet(u"QPushButton {\n"
"	font: 10pt \"Small Fonts\";\n"
"    background-color: #DCCBFF;\n"
"    color: #443C55;\n"
"    border-radius: 12px;\n"
"    padding: 8px 14px;\n"
"    font-size: 15px;\n"
"}\n"
"")
        self.textEdit = QTextEdit(Dialog)
        self.textEdit.setObjectName(u"textEdit")
        self.textEdit.setGeometry(QRect(60, 230, 181, 31))
        self.textEdit.setStyleSheet(u"QTextEdit {\n"
"	color: rgb(0, 0, 0);\n"
"    border: 2px solid #c4a8e6;   /* border color */\n"
"    border-radius: 10px;\n"
"/* rounded corners */\n"
"    padding: 6px;                /* inner spacing */\n"
"    background: white;\n"
"/* optional */\n"
"}\n"
"QTextEdit {\n"
"    hscrollbar-policy: alwaysOff;\n"
"}\n"
"")
        self.pushButton_8 = QPushButton(Dialog)
        self.pushButton_8.setObjectName(u"pushButton_8")
        self.pushButton_8.setGeometry(QRect(90, 280, 121, 31))
        self.pushButton_8.setStyleSheet(u"QPushButton {\n"
"	font: 10pt \"Small Fonts\";\n"
"    background-color: #DCCBFF;\n"
"    color: #443C55;\n"
"    border-radius: 12px;\n"
"    padding: 8px 14px;\n"
"    font-size: 15px;\n"
"}\n"
"\n"
"/* Hover */\n"
"QPushButton:hover {\n"
"    background-color: #CBB7FF;\n"
"}\n"
"\n"
"/* Pressed (looks like it goes down) */\n"
"QPushButton:pressed {\n"
"    background-color: #B8A2FF;\n"
"    padding-top: 10px;\n"
"    /* move text down 2px */\n"
"    padding-bottom: 6px;\n"
"    /* compensate height */\n"
"}\n"
"\n"
"QPushButton {\n"
"    background-color: #DCCBFF;\n"
"    border-radius: 15px;\n"
"    padding: 8px 16px;\n"
"    box-shadow: 0px 3px 0px #C6B3EB;\n"
"}\n"
"QPushButton:pressed {\n"
"    box-shadow: 0px 1px 0px #B49ED6;\n"
"    transform: translateY(2px);\n"
"}\n"
"\n"
"\n"
"")
        self.comboBox_2 = QComboBox(Dialog)
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.setObjectName(u"comboBox_2")
        self.comboBox_2.setGeometry(QRect(170, 130, 121, 31))
        
        # --- PERBAIKAN WARNA (StyleSheet) ---
        # Saya ubah color menjadi 'black' dan background list menjadi 'white'
        self.comboBox_2.setStyleSheet(u"QComboBox {\n"
"	font: 9pt \"MS Serif\";\n"
"    background-color: #f6edff;\n"
"    border: 2px solid #d6b6ff;\n"
"    border-radius: 12px;\n"
"    padding: 6px;\n"
"    color: black;\n"  # <-- Tulisan utama jadi Hitam
"    font-size: 14px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(:/newPrefix/Calender_Arrow_Icon2.png);\n"
"    width: 18px;\n"
"    height: 18px;\n"
"}\n"
"QComboBox::drop-down {\n"
"    border: none;\n"
"    width: 24px;\n"
"    background-color: transparent;\n"
"}\n"
"QComboBox QAbstractItemView {\n"
"    background-color: #ffffff;\n" # <-- Background list jadi Putih
"    border: 2px solid #d6b6ff;\n"
"    border-radius: 10px;\n"
"    padding: 4px;\n"
"    outline: 0;\n"
"    selection-background-color: #e2d1ff;\n"
"    selection-color: black;\n" # <-- Tulisan saat dipilih jadi Hitam
"    color: black;\n" # <-- Tulisan list jadi Hitam
"}\n"
"\n"
"QComboBox {\n"
"    font: 10pt \"MS Serif\";\n"
"    color: black;\n" # <-- Pastikan Hitam lagi
"}\n"
"QComboBox QAbstractItemView::item {\n"
"    padding: 6px 10px;\n"
"}")
        self.label = QLabel(Dialog)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(0, 30, 311, 41))
        font = QFont()
        font.setFamilies([u"Terminal"])
        font.setBold(True)
        font.setItalic(False)
        self.label.setFont(font)
        self.label.setStyleSheet(u"QLabel {\n"
"	font: 14pt \"Terminal\";\n"
"    font-size: 100px;\n"
"    font-weight: 600;\n"
"    color: #5A4A66;\n"
"}")
        self.label.setLineWidth(0)
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.dateEdit.raise_()
        self.pushButton_5.raise_()
        self.pushButton_6.raise_()
        self.pushButton_7.raise_()
        self.textEdit.raise_()
        self.pushButton_8.raise_()
        self.comboBox_2.raise_()
        self.label.raise_()

        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.pushButton_5.setText(QCoreApplication.translate("Dialog", u"Task Deadline", None))
        self.pushButton_6.setText(QCoreApplication.translate("Dialog", u"Task Category", None))
        self.pushButton_7.setText(QCoreApplication.translate("Dialog", u"Notes", None))
        self.textEdit.setHtml(QCoreApplication.translate("Dialog", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Segoe UI'; font-size:9pt; font-weight:400; font-style:normal;\">\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-size:14px;\"><br /></p></body></html>", None))
        self.pushButton_8.setText(QCoreApplication.translate("Dialog", u"Save!", None))
        
        # --- PERBAIKAN SIMBOL (Sudah Bersih) ---
        self.comboBox_2.setItemText(0, QCoreApplication.translate("Dialog", u"School", None))
        self.comboBox_2.setItemText(1, QCoreApplication.translate("Dialog", u"Work", None))
        self.comboBox_2.setItemText(2, QCoreApplication.translate("Dialog", u"Personal", None))
        self.comboBox_2.setItemText(3, QCoreApplication.translate("Dialog", u"Errands", None))
        self.comboBox_2.setItemText(4, QCoreApplication.translate("Dialog", u"Events", None))

        self.label.setText(QCoreApplication.translate("Dialog", u"Task Details!", None))
    # retranslateUi