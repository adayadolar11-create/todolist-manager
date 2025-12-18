import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox, QListWidgetItem
from PySide6.QtGui import QFont, QColor 
from uitodolist_app import Ui_ToDoList  
from task import TaskManager
from detail import TaskDetailsDialog

class ToDoApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_ToDoList()
        self.ui.setupUi(self)
        
        self.manager = TaskManager("my_tasks.txt")
        
        self.ui.pushButton_3.clicked.connect(self.add_task)     
        self.ui.pushButton.clicked.connect(self.mark_complete)   
        self.ui.pushButton_2.clicked.connect(self.delete_task)   
        self.ui.pushButton_4.clicked.connect(self.save_and_exit) 
    
        self.ui.listWidget.itemDoubleClicked.connect(self.open_details)

        self.refresh_list()

    def refresh_list(self):
        self.ui.listWidget.clear()
        self.manager.tasks.sort(key=lambda x: x.is_completed)
        for i, task in enumerate(self.manager.tasks, start=1):
            display_text = task.display_task(i)
            item = QListWidgetItem(display_text)
            if task.is_completed:
                font = item.font()
                font.setStrikeOut(True) 
                item.setFont(font)
                item.setForeground(QColor("gray"))
            self.ui.listWidget.addItem(item)

    def add_task(self):
        desc = self.ui.lineEdit.text().strip()
        if desc:
            self.manager.add_task(desc)
            self.ui.lineEdit.clear()
            self.refresh_list()
        else:
            QMessageBox.warning(self, "Error", "Deskripsi tidak boleh kosong!")

    def mark_complete(self):
        row = self.ui.listWidget.currentRow()
        if row >= 0:
            self.manager.complete_task(row + 1)
            self.refresh_list()
        else:
            QMessageBox.warning(self, "Pilih", "Pilih tugas dulu!")

    def delete_task(self):
        row = self.ui.listWidget.currentRow()
        if row >= 0:
            self.manager.delete_task(row + 1)
            self.refresh_list()
        else:
            QMessageBox.warning(self, "Pilih", "Pilih tugas dulu!")

    def open_details(self, item):
        row = self.ui.listWidget.row(item)
        selected_task = self.manager.tasks[row]
        
        # Buka Dialog
        dialog = TaskDetailsDialog(selected_task)
        if dialog.exec(): # Jika user menekan Save (accept)
            self.manager.save_tasks() 
            self.refresh_list()      

    def save_and_exit(self):
        print("Tombol Save & Quit ditekan...")
        self.manager.save_tasks()
        self.close()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ToDoApp()
    window.show()
    sys.exit(app.exec())