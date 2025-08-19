from PyQt6 import QtWidgets, QtCore, QtGui


class MessageBox:
    def __init__(self, message: str, path_to_icon: str) -> None:
        self.messagebox = QtWidgets.QMessageBox()
        self.message = message
        self.label_icon = QtWidgets.QLabel(self.messagebox)
        self.path_to_icon = path_to_icon
        self.message_box_settings()

    def message_box_settings(self) -> None:
        self.messagebox.setText(self.message)
        self.messagebox.setStyleSheet(
            "background: rgb(255,255,255); color: rgb(0,0,0);"
        )

        self.label_icon.setGeometry(QtCore.QRect(10, 10, 24, 24))
        self.label_icon.setStyleSheet("border: 1px solid rgb(0, 0, 0);")
        self.label_icon.setPixmap(QtGui.QPixmap(self.path_to_icon))
        self.label_icon.setScaledContents(True)
        self.label_icon.setObjectName("labelIcon")
