from PySide6.QtWidgets import QDialog, QMessageBox
from PySide6.QtCore import QDate
from uidetail import Ui_Dialog 

class TaskDetailsDialog(QDialog):
    def __init__(self, task):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.task = task
        
        # --- ISI FORM SAAT DIBUKA ---
        self.ui.label.setText("Edit Detail") # Judul
        self.ui.textEdit.setText(task.notes) # Isi Notes lama
        
        # Isi Kategori lama
        index = self.ui.comboBox_2.findText(task.category)
        if index >= 0:
            self.ui.comboBox_2.setCurrentIndex(index)
            
        # Isi Tanggal lama
        if task.deadline:
            qdate = QDate.fromString(task.deadline, "yyyy-MM-dd")
            self.ui.dateEdit.setDate(qdate)
        else:
            self.ui.dateEdit.setDate(QDate.currentDate())

        # Hubungkan Tombol Save (pushButton_8)
        self.ui.pushButton_8.clicked.connect(self.save_changes)

    def save_changes(self):
        # 1. Ambil data dari GUI
        new_notes = self.ui.textEdit.toPlainText()
        new_category = self.ui.comboBox_2.currentText()
        new_deadline = self.ui.dateEdit.date().toString("yyyy-MM-dd")
        
        # 2. Update objek Task
        self.task.notes = new_notes
        self.task.category = new_category
        self.task.deadline = new_deadline
        
        print(f"Disimpan: {new_category} - {new_deadline}") 
        
        # 3. Tutup Dialog
        self.accept()