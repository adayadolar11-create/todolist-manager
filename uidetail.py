# -*- coding: utf-8 -*-

################################################################################
## KODE INI MEMBUAT KALENDER & COMBOBOX MENJADI HITAM (FIXED)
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
        
        # --- PERBAIKAN TOTAL STYLE KALENDER ---
        self.dateEdit = QDateEdit(Dialog)
        self.dateEdit.setObjectName(u"dateEdit")
        self.dateEdit.setGeometry(QRect(10, 130, 121, 31))
        self.dateEdit.setStyleSheet(u"""
QDateEdit {
    font: 9pt "MS Serif";
    background-color: #f6edff;
    border: 2px solid #d6b6ff;
    border-radius: 12px;
    padding: 6px;
    color: black;
    font-size: 14px;
}
QDateEdit::drop-down {
    border: none;
    width: 30px;
    background-color: transparent;
}
QDateEdit::down-arrow {
    image: url(:/newPrefix/Calender_Arrow_Icon2.png);
    width: 18px; 
    height: 18px;
}
/* --- BAGIAN POPUP KALENDER --- */
QCalendarWidget QWidget {
    background-color: #fff6ff;
    color: black;
}
QCalendarWidget QAbstractItemView {
    background-color: #f4eaff;
    selection-background-color: #dcbcff;
    selection-color: black; 
    color: black; /* Warna tanggal */
}
QCalendarWidget QToolButton {
    color: black; /* Warna bulan & tahun */
    background-color: #e8d7ff;
    icon-size: 20px;
}
QCalendarWidget QSpinBox {
    background-color: #f6edff;
    color: black; /* Warna input tahun */
    selection-background-color: #dcbcff;
    selection-color: black;
}
QCalendarWidget QMenu {
    background-color: white;
    color: black; /* Warna menu drop-down bulan */
}
""")
        self.dateEdit.setReadOnly(False)
        self.dateEdit.setMaximumDateTime(QDateTime(QDate(9999, 12, 29), QTime(19, 59, 59)))
        self.dateEdit.setCalendarPopup(True)

        self.pushButton_5 = QPushButton(Dialog)
        self.pushButton_5.setObjectName(u"pushButton_5")
        self.pushButton_5.setGeometry(QRect(10, 90, 121, 31))
        self.pushButton_5.setStyleSheet(u"QPushButton {\n"
"	font: 10pt \"Small Fonts\";\n"
"    background-color: #DCCBFF;\n"
"    color: black;\n"
"    border-radius: 12px;\n"
"    padding: 8px 14px;\n"
"    font-size: 15px;\n"
"}\n"
"")
        self.pushButton_6 = QPushButton(Dialog)
        self.pushButton_6.setObjectName(u"pushButton_6")
        self.pushButton_6.setGeometry(QRect(170, 90, 121, 31))
        self.pushButton_6.setStyleSheet(u"QPushButton {\n"
"	font: 10pt \"Small Fonts\";\n"
"    background-color: #DCCBFF;\n"
"    color: black;\n"
"    border-radius: 12px;\n"
"    padding: 8px 14px;\n"
"    font-size: 15px;\n"
"}\n"
"")
        self.pushButton_7 = QPushButton(Dialog)
        self.pushButton_7.setObjectName(u"pushButton_7")
        self.pushButton_7.setGeometry(QRect(90, 180, 121, 31))
        self.pushButton_7.setStyleSheet(u"QPushButton {\n"
"	font: 10pt \"Small Fonts\";\n"
"    background-color: #DCCBFF;\n"
"    color: black;\n"
"    border-radius: 12px;\n"
"    padding: 8px 14px;\n"
"    font-size: 15px;\n"
"}\n"
"")
        self.textEdit = QTextEdit(Dialog)
        self.textEdit.setObjectName(u"textEdit")
        self.textEdit.setGeometry(QRect(60, 230, 181, 31))
        self.textEdit.setStyleSheet(u"QTextEdit {\n"
"	color: black;\n"
"    border: 2px solid #c4a8e6;\n"
"    border-radius: 10px;\n"
"    padding: 6px;\n"
"    background: white;\n"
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
"    color: black;\n"
"    border-radius: 12px;\n"
"    padding: 8px 14px;\n"
"    font-size: 15px;\n"
"}\n"
"QPushButton:hover {\n"
"    background-color: #CBB7FF;\n"
"}\n"
"QPushButton:pressed {\n"
"    background-color: #B8A2FF;\n"
"    padding-top: 10px;\n"
"    padding-bottom: 6px;\n"
"}\n"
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
"")
        self.comboBox_2 = QComboBox(Dialog)
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.setObjectName(u"comboBox_2")
        self.comboBox_2.setGeometry(QRect(170, 130, 121, 31))
        
        # --- PERBAIKAN STYLE COMBOBOX ---
        self.comboBox_2.setStyleSheet(u"""
QComboBox {
    font: 9pt "MS Serif";
    background-color: #f6edff;
    border: 2px solid #d6b6ff;
    border-radius: 12px;
    padding: 6px;
    color: black;
    font-size: 14px;
}
QComboBox::drop-down {
    border: none;
    width: 24px;
    background-color: transparent;
}
/* INI BAGIAN PENTING AGAR LIST ITEM HITAM */
QComboBox QAbstractItemView {
    background-color: #ffffff;
    border: 2px solid #d6b6ff;
    border-radius: 10px;
    padding: 4px;
    outline: 0;
    color: black;
    selection-background-color: #e2d1ff;
    selection-color: black;
}
QComboBox QAbstractItemView::item {
    color: black;
    padding: 6px 10px;
}
""")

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
"    color: black;\n"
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
        self.comboBox_2.setItemText(0, QCoreApplication.translate("Dialog", u"School", None))
        self.comboBox_2.setItemText(1, QCoreApplication.translate("Dialog", u"Work", None))
        self.comboBox_2.setItemText(2, QCoreApplication.translate("Dialog", u"Personal", None))
        self.comboBox_2.setItemText(3, QCoreApplication.translate("Dialog", u"Errands", None))
        self.comboBox_2.setItemText(4, QCoreApplication.translate("Dialog", u"Events", None))
        self.label.setText(QCoreApplication.translate("Dialog", u"Task Details!", None))