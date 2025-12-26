# -*- coding: utf-8 -*-

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QLabel, QLineEdit, QListWidget,
    QListWidgetItem, QMainWindow, QMenuBar, QPushButton,
    QSizePolicy, QStatusBar, QWidget, QVBoxLayout, QHBoxLayout)

class Ui_ToDoList(object):
    def setupUi(self, ToDoList):
        if not ToDoList.objectName():
            ToDoList.setObjectName(u"ToDoList")
        ToDoList.resize(600, 500)
        ToDoList.setStyleSheet(u"QWidget {\n"
"    background-color: #F7F1F8\n"
"}\n"
"")
        self.centralwidget = QWidget(ToDoList)
        self.centralwidget.setObjectName(u"centralwidget")
        
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setSpacing(15)
        self.verticalLayout.setContentsMargins(20, 20, 20, 20)
        
        # 1. JUDUL
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        font = QFont()
        font.setFamilies([u"Century"])
        font.setBold(True)
        font.setItalic(False)
        self.label.setFont(font)
        self.label.setStyleSheet(u"QLabel {\n"
"	font: 14pt \"Century\";\n"
"    font-size: 35px;\n"
"    font-weight: 600;\n"
"    color: black;\n"
"}")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.verticalLayout.addWidget(self.label)

        # 2. INPUT
        self.inputLayout = QHBoxLayout()
        self.inputLayout.setObjectName(u"inputLayout")
        
        self.lineEdit = QLineEdit(self.centralwidget)
        self.lineEdit.setObjectName(u"lineEdit")
        self.lineEdit.setMinimumSize(QSize(0, 45))
        self.lineEdit.setStyleSheet(u"QLineEdit {\n"
"    background-color: #F8F3FF;\n"
"    border: 2px solid #DCCBFF;\n"
"    border-radius: 12px;\n"
"    padding: 6px 10px;\n"
"    font-size: 14px;\n"
"    color: black;\n"
"}\n"
"QLineEdit:focus {\n"
"    border: 2px solid #C1A6FF;\n"
"    background-color: #FFFFFF;\n"
"}\n"
"")
        self.inputLayout.addWidget(self.lineEdit)

        self.pushButton_3 = QPushButton(self.centralwidget)
        self.pushButton_3.setObjectName(u"pushButton_3")
        self.pushButton_3.setMinimumSize(QSize(120, 45))
        self.pushButton_3.setStyleSheet(u"QPushButton {\n"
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
        self.inputLayout.addWidget(self.pushButton_3)
        self.verticalLayout.addLayout(self.inputLayout)

        # 3. LIST WIDGET
        self.listWidget = QListWidget(self.centralwidget)
        self.listWidget.setObjectName(u"listWidget")
        self.listWidget.setStyleSheet(u"QListWidget {\n"
"	color: black;\n"
"    background: #f8f3ff;\n"
"    border-radius: 16px;\n"
"    padding: 8px;\n"
"    font-size: 14px;\n"
"}\n"
"QListWidget::item {\n"
"    color: black;\n"
"    background: #fdfaff;\n"
"    margin: 4px;\n"
"    padding: 8px;\n"
"    border-radius: 12px;\n"
"}\n"
"QListWidget::item:selected {\n"
"    background: #e9dbff;\n"
"    border: 1px solid #c8afff;\n"
"    color: black;\n"
"}\n"
"QListWidget::item:hover {\n"
"    background: #f4e8ff;\n"
"    color: black;\n"
"}\n"
"QScrollBar:vertical {\n"
"    border: none;\n"
"    background: #f0e6ff;\n"
"    width: 12px;\n"
"    border-radius: 6px;\n"
"}\n"
"QScrollBar::handle:vertical {\n"
"    background: #b19cd9;\n"
"    min-height: 20px;\n"
"    border-radius: 6px;\n"
"}\n"
"")
        self.listWidget.setAlternatingRowColors(True)
        self.verticalLayout.addWidget(self.listWidget)

        # 4. ACTION BUTTONS (Atas)
        self.actionLayout = QHBoxLayout()
        self.actionLayout.setObjectName(u"actionLayout")
        
        self.pushButton = QPushButton(self.centralwidget)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setMinimumSize(QSize(0, 40))
        self.pushButton.setStyleSheet(u"QPushButton {\n"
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
"")
        self.actionLayout.addWidget(self.pushButton)

        self.pushButton_2 = QPushButton(self.centralwidget)
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setMinimumSize(QSize(0, 40))
        self.pushButton_2.setStyleSheet(u"QPushButton {\n"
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
"")
        self.actionLayout.addWidget(self.pushButton_2)
        self.verticalLayout.addLayout(self.actionLayout)

        # --- [MODIFIKASI] BAGIAN BAWAH: SAVE & EXIT TERPISAH ---
        self.bottomLayout = QHBoxLayout()
        self.bottomLayout.setObjectName(u"bottomLayout")

        # Tombol Simpan (pushButton_4)
        self.pushButton_4 = QPushButton(self.centralwidget)
        self.pushButton_4.setObjectName(u"pushButton_4")
        self.pushButton_4.setMinimumSize(QSize(0, 40))
        self.pushButton_4.setStyleSheet(u"QPushButton {\n"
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
"")
        self.bottomLayout.addWidget(self.pushButton_4)

        # Tombol Keluar (Baru)
        self.pushButton_exit = QPushButton(self.centralwidget)
        self.pushButton_exit.setObjectName(u"pushButton_exit")
        self.pushButton_exit.setMinimumSize(QSize(0, 40))
        self.pushButton_exit.setStyleSheet(u"QPushButton {\n"
"	font: 10pt \"Small Fonts\";\n"
"    background-color: #e6ccec;\n" # Agak beda warnanya dikit
"    color: black;\n"
"    border-radius: 12px;\n"
"    padding: 8px 14px;\n"
"    font-size: 15px;\n"
"}\n"
"QPushButton:hover {\n"
"    background-color: #dcb3e6;\n"
"}\n"
"QPushButton:pressed {\n"
"    background-color: #cfa1dc;\n"
"    padding-top: 10px;\n"
"    padding-bottom: 6px;\n"
"}\n"
"")
        self.bottomLayout.addWidget(self.pushButton_exit)
        
        self.verticalLayout.addLayout(self.bottomLayout)
        # -------------------------------------------------------

        ToDoList.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(ToDoList)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 600, 33))
        ToDoList.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(ToDoList)
        self.statusbar.setObjectName(u"statusbar")
        ToDoList.setStatusBar(self.statusbar)

        self.retranslateUi(ToDoList)

        QMetaObject.connectSlotsByName(ToDoList)

    def retranslateUi(self, ToDoList):
        ToDoList.setWindowTitle(QCoreApplication.translate("ToDoList", u"To-Do List Manager", None))
        self.label.setText(QCoreApplication.translate("ToDoList", u"To-Do List! \u2661", None))
        self.pushButton.setText(QCoreApplication.translate("ToDoList", u"Task Finished", None))
        self.pushButton_2.setText(QCoreApplication.translate("ToDoList", u"Delete Tasks", None))
        self.pushButton_3.setText(QCoreApplication.translate("ToDoList", u"Add Task", None))
        
        # Update Nama Tombol
        self.pushButton_4.setText(QCoreApplication.translate("ToDoList", u"Simpan Data", None))
        self.pushButton_exit.setText(QCoreApplication.translate("ToDoList", u"Keluar", None))