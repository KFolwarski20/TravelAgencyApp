import sys
import time

from typing import Callable
from PyQt6 import QtCore, QtGui, QtWidgets
from TravelAgencyUI.mainwindow import UiForm
from TravelAgencyUI.login_logic import LoginLogic
from TravelAgencyUI.message_boxes import MessageBox
from TravelAgencyUI.register_logic import RegisterLogic


class UiWidget(object):
    def __init__(self, window: str, widget_name: QtWidgets.QWidget) -> None:
        self.window = window
        self.widget = widget_name
        self.labelTitle = QtWidgets.QLabel(self.widget)
        self.frame = QtWidgets.QFrame(self.widget)
        self.lineEditLogin = QtWidgets.QLineEdit(self.frame)
        self.lineEditPassword = QtWidgets.QLineEdit(self.frame)
        self.labelLogin = QtWidgets.QLabel(self.frame)
        self.labelPassword = QtWidgets.QLabel(self.frame)
        self.labelTravelAgencyIcon = QtWidgets.QLabel(self.widget)
        self.lineSeparator = QtWidgets.QFrame(self.widget)
        self.labelProgressbar = QtWidgets.QLabel(self.widget)
        self.pushButtonExit = QtWidgets.QPushButton(self.widget)
        self.movie = QtGui.QMovie("images/loading.gif")

        if window == "login":
            self.pushButtonSignIn = QtWidgets.QPushButton(self.frame)
            self.labelCreateAccount = QtWidgets.QLabel(self.widget)
            self.pushButtonCreateAccount = QtWidgets.QPushButton(self.widget)
        else:
            self.pushButtonRegister = QtWidgets.QPushButton(self.frame)
            self.lineEditConfirmPassword = QtWidgets.QLineEdit(self.frame)
            self.labelConfirmPassword = QtWidgets.QLabel(self.frame)
            self.pushButtonBackToMenu = QtWidgets.QPushButton(self.widget)

        self.setup_ui()

    def setup_ui(self) -> None:

        self.widget.setObjectName("Widget")
        self.widget.resize(2560, 1600)
        self.widget.setMaximumSize(QtCore.QSize(1440, 900))
        icon = QtGui.QIcon.fromTheme("application-exit")
        self.widget.setWindowIcon(icon)
        self.widget.setStyleSheet(
            "#Widget {\n"
            "background: qconicalgradient(cx:0.0895522, cy:0, angle:135, stop:0 rgba(0, 45, 255, 48),"
            "stop:0.333333 rgba(9, 0, 14, 130), stop:0.375 rgba(11, 0, 56, 255), stop:0.423533 rgba(3, 24, 35, 255),"
            "stop:0.45 rgba(32, 5, 104, 208), stop:0.497512 rgba(26, 19, 40, 255),"
            "stop:0.616915 rgba(18, 34, 35, 130), stop:0.651741 rgba(45, 34, 92, 255),"
            "stop:0.681592 rgba(16, 0, 45, 255), stop:1 rgba(255, 255, 0, 69));}"
        )

        self.labelTitle.setGeometry(QtCore.QRect(370, 85, 700, 60))
        font = QtGui.QFont()
        font.setFamily("Georgia")
        font.setPointSize(24)
        self.labelTitle.setFont(font)
        self.labelTitle.setStyleSheet(
            "color: #f9faed; font-family: 'CopperPlate', serif; font-size: 45px; font-weight: normal;"
            "line-height: 48px;"
            "padding-bottom: 10px;"
        )
        self.labelTitle.setFrameShape(QtWidgets.QFrame.Shape.NoFrame)
        self.labelTitle.setFrameShadow(QtWidgets.QFrame.Shadow.Plain)
        self.labelTitle.setObjectName("labelTitle")

        self.frame.setGeometry(QtCore.QRect(610, 350, 220, 200))
        self.frame.setStyleSheet(
            "#frame {\n"
            "background: rgba(130, 130, 160, 80);\n"
            "border: 1px solid rgba(234, 255, 65, 97);\n"
            "border-radius: 50%;}"
        )
        self.frame.setFrameShape(QtWidgets.QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QtWidgets.QFrame.Shadow.Plain)
        self.frame.setLineWidth(1)
        self.frame.setObjectName("frame")

        self.lineEditLogin.setGeometry(QtCore.QRect(50, 40, 150, 24))
        self.create_line_edit_for_input_data(
            line_edit=self.lineEditLogin,
            line_edit_name="lineEditLogin",
            is_password=False,
        )
        self.lineEditPassword.setGeometry(QtCore.QRect(50, 80, 150, 24))
        self.create_line_edit_for_input_data(
            line_edit=self.lineEditPassword,
            line_edit_name="lineEditPassword",
            is_password=True,
        )

        self.labelLogin.setGeometry(QtCore.QRect(26, 40, 24, 24))
        self.labelLogin.setStyleSheet("border: 1px solid rgb(139, 0, 255); ")
        self.labelLogin.setText("")
        self.labelLogin.setPixmap(QtGui.QPixmap("images/user_logo.jpeg"))
        self.labelLogin.setScaledContents(True)
        self.labelLogin.setObjectName("labelLogin")

        self.labelPassword.setGeometry(QtCore.QRect(26, 80, 24, 24))
        self.labelPassword.setStyleSheet("border: 1px solid rgb(139, 0, 255);")
        self.labelPassword.setText("")
        self.labelPassword.setPixmap(QtGui.QPixmap("images/password_logo.jpeg"))
        self.labelPassword.setScaledContents(True)
        self.labelPassword.setObjectName("labelPassword")

        self.labelTravelAgencyIcon.setGeometry(QtCore.QRect(650, 280, 140, 80))
        self.labelTravelAgencyIcon.setAutoFillBackground(False)
        self.labelTravelAgencyIcon.setStyleSheet("border: 2px solid rgb(139, 0, 255);")
        self.labelTravelAgencyIcon.setFrameShape(QtWidgets.QFrame.Shape.StyledPanel)
        self.labelTravelAgencyIcon.setTextFormat(QtCore.Qt.TextFormat.PlainText)
        self.labelTravelAgencyIcon.setPixmap(
            QtGui.QPixmap("images/travel_agency_logo.png")
        )
        self.labelTravelAgencyIcon.setScaledContents(True)
        self.labelTravelAgencyIcon.setWordWrap(False)
        self.labelTravelAgencyIcon.setObjectName("labelTravelAgencyIcon")

        self.lineSeparator.setGeometry(QtCore.QRect(300, 160, 840, 20))
        self.lineSeparator.setStyleSheet("")
        self.lineSeparator.setFrameShape(QtWidgets.QFrame.Shape.HLine)
        self.lineSeparator.setFrameShadow(QtWidgets.QFrame.Shadow.Sunken)
        self.lineSeparator.setObjectName("lineSeparator")

        self.labelProgressbar.setMovie(self.movie)
        self.labelProgressbar.setGeometry(QtCore.QRect(580, 200, 281, 63))
        self.labelProgressbar.setStyleSheet("background: rgba(0,0,0,0);")
        self.labelProgressbar.setScaledContents(True)
        self.movie.setSpeed(400)

        self.pushButtonExit.setGeometry(QtCore.QRect(1050, 180, 80, 80))
        self.create_round_push_button_with_icon(
            push_button=self.pushButtonExit,
            push_button_name="pushButtonExit",
            path_to_icon="images/exit.png",
        )
        self.pushButtonExit.clicked.connect(self.button_close_app)

        if self.window == "login":

            self.pushButtonSignIn.setGeometry(QtCore.QRect(25, 130, 173, 30))
            self.pushButtonSignIn.setCursor(
                QtGui.QCursor(QtCore.Qt.CursorShape.PointingHandCursor)
            )
            self.pushButtonSignIn.setFocusPolicy(QtCore.Qt.FocusPolicy.ClickFocus)
            self.pushButtonSignIn.setStyleSheet(
                "#pushButtonSignIn {\n"
                "border: 1px solid rgb(185, 255, 85);\n"
                "background: rgba(3, 120, 215, 0.86);\n"
                "color: #f9faed; font-family: 'CopperPlate', serif; font-size: 20px; font-weight: normal;\n"
                "}\n"
                "#pushButtonSignIn:hover {\n"
                "background: rgb(89, 15, 35);\n"
                "color: rgb(185, 255, 85);}"
            )
            self.pushButtonSignIn.setAutoDefault(False)
            self.pushButtonSignIn.setObjectName("pushButtonSignIn")
            self.pushButtonSignIn.clicked.connect(self.button_sign_in_click)

            self.labelCreateAccount.setGeometry(QtCore.QRect(560, 570, 220, 40))
            font_for_create_account = QtGui.QFont()
            font_for_create_account.setPointSize(18)
            self.labelCreateAccount.setFont(font_for_create_account)
            self.labelCreateAccount.setStyleSheet("color: rgb(247,255,64);")
            self.labelTitle.setObjectName("labelCreateAccount")

            self.pushButtonCreateAccount.setGeometry(QtCore.QRect(770, 570, 140, 40))
            self.pushButtonCreateAccount.setCursor(
                QtGui.QCursor(QtCore.Qt.CursorShape.PointingHandCursor)
            )
            self.pushButtonCreateAccount.setFont(font_for_create_account)
            self.pushButtonCreateAccount.setFocusPolicy(
                QtCore.Qt.FocusPolicy.ClickFocus
            )
            self.pushButtonCreateAccount.setStyleSheet(
                "#pushButtonCreateAccount "
                "{border: none;text-decoration: underline;"
                "color: rgb(255,255,255);}"
                "#pushButtonCreateAccount:hover {"
                "color: rgb(247, 255, 64);}"
            )
            self.pushButtonCreateAccount.setAutoDefault(False)
            self.pushButtonCreateAccount.setObjectName("pushButtonCreateAccount")
            self.pushButtonCreateAccount.clicked.connect(
                self.button_go_to_create_account_window
            )

        else:

            self.pushButtonRegister.setGeometry(QtCore.QRect(40, 160, 140, 24))
            self.pushButtonRegister.setCursor(
                QtGui.QCursor(QtCore.Qt.CursorShape.PointingHandCursor)
            )
            self.pushButtonRegister.setFocusPolicy(QtCore.Qt.FocusPolicy.ClickFocus)
            self.pushButtonRegister.setStyleSheet(
                "#pushButtonRegister {\n"
                "border: 1px solid rgb(185, 255, 85);\n"
                "background: rgba(3, 120, 215, 0.86);\n"
                "color: #f9faed; font-family: 'CopperPlate', serif; font-size: 20px; font-weight: normal;\n"
                "}\n"
                "#pushButtonRegister:hover {\n"
                "background: rgb(89, 15, 35);\n"
                "color: rgb(185, 255, 85);}"
            )
            self.pushButtonRegister.setAutoDefault(False)
            self.pushButtonRegister.setObjectName("pushButtonRegister")
            self.pushButtonRegister.clicked.connect(self.button_create_account_click)

            self.labelConfirmPassword.setGeometry(QtCore.QRect(26, 120, 24, 24))
            self.labelConfirmPassword.setStyleSheet(
                "border: 1px solid rgb(139, 0, 255);"
            )
            self.labelConfirmPassword.setText("")
            self.labelConfirmPassword.setPixmap(
                QtGui.QPixmap("images/password_logo.jpeg")
            )
            self.labelConfirmPassword.setScaledContents(True)
            self.labelConfirmPassword.setObjectName("labelConfirmPassword")

            self.lineEditConfirmPassword.setGeometry(QtCore.QRect(50, 120, 150, 24))
            self.create_line_edit_for_input_data(
                line_edit=self.lineEditConfirmPassword,
                line_edit_name="lineEditConfirmPassword",
                is_password=True,
            )

            self.pushButtonBackToMenu.setGeometry(QtCore.QRect(950, 180, 80, 80))
            self.create_round_push_button_with_icon(
                push_button=self.pushButtonBackToMenu,
                push_button_name="pushButtonBackToMenu",
                path_to_icon="images/back_logo.jpeg",
            )
            self.pushButtonBackToMenu.clicked.connect(self.button_back_to_menu_click)

        self.retranslate_ui()
        QtCore.QMetaObject.connectSlotsByName(self.widget)

    def retranslate_ui(self) -> None:

        _translate = QtCore.QCoreApplication.translate
        self.widget.setWindowTitle(_translate("Widget", "Travel Agency"))
        self.labelTitle.setText(_translate("Widget", "Travel Agency Managing App"))
        self.lineEditLogin.setPlaceholderText(_translate("Widget", "Login"))
        self.lineEditPassword.setPlaceholderText(_translate("Widget", "Password"))

        if self.window == "login":
            self.pushButtonSignIn.setText(_translate("Widget", "Sign In"))
            self.pushButtonSignIn.setShortcut(_translate("Widget", "Return"))
            self.labelCreateAccount.setText(
                _translate("Widget", "Don't you have an account?")
            )
            self.pushButtonCreateAccount.setText(_translate("Widget", "Register now"))

        else:
            self.pushButtonRegister.setText(_translate("Widget", "Register"))
            self.pushButtonRegister.setShortcut(_translate("Widget", "Return"))
            self.lineEditConfirmPassword.setPlaceholderText(
                _translate("Widget", "Confirm Password")
            )

    def button_sign_in_click(self) -> None:
        if (
            login_logic.check_user_login_and_password(
                login=self.lineEditLogin.text(), password=self.lineEditPassword.text()
            )
            is True
        ):
            self.change_status_of_elements(
                elements=[
                    self.pushButtonSignIn,
                    self.lineEditLogin,
                    self.lineEditPassword,
                    self.pushButtonCreateAccount,
                    self.pushButtonExit,
                ],
                status=False,
            )

            self.run_gif_for_label_progressbar(
                self.show_main_application_by_login_window
            )

        elif (
            len(self.lineEditLogin.text()) == 0
            or len(self.lineEditPassword.text()) == 0
        ):
            msg = MessageBox(
                "You should fill all empty fields!",
                path_to_icon="images/warning_icon.png",
            )
            msg.messagebox.exec()

        elif (
            login_logic.check_user_login_and_password(
                login=self.lineEditLogin.text(), password=self.lineEditPassword.text()
            )
            is False
        ):
            msg_incorrect_data = MessageBox(
                "Incorrect username or password!", path_to_icon="images/error_icon.png"
            )
            msg_incorrect_data.messagebox.exec()

        else:
            raise ValueError("Something went wrong!")

    def button_create_account_click(self) -> None:
        if (
            len(self.lineEditLogin.text()) == 0
            or len(self.lineEditPassword.text()) == 0
            or len(self.lineEditConfirmPassword.text()) == 0
        ):
            msg = MessageBox(
                "You should fill all empty fields!",
                path_to_icon="images/warning_icon.png",
            )
            msg.messagebox.exec()

        elif (
            register_logic.check_exists_of_username(login=self.lineEditLogin.text())
            is True
        ):
            msg_login_exists = MessageBox(
                "Username already exists, input other login!",
                path_to_icon="images/warning_icon.png",
            )
            msg_login_exists.messagebox.exec()

        elif self.lineEditPassword.text() != self.lineEditConfirmPassword.text():
            msg_different_password = MessageBox(
                "Passwords are different!",
                path_to_icon="images/error_icon.png",
            )
            msg_different_password.messagebox.exec()

        elif (
            register_logic.check_exists_of_username(login=self.lineEditLogin.text())
            is False
        ):
            register_logic.create_account(
                login=self.lineEditLogin.text(), password=self.lineEditPassword.text()
            )
            self.change_status_of_elements(
                elements=[
                    self.pushButtonRegister,
                    self.lineEditLogin,
                    self.lineEditPassword,
                    self.lineEditConfirmPassword,
                    self.pushButtonBackToMenu,
                    self.pushButtonExit,
                ],
                status=False,
            )

            self.run_gif_for_label_progressbar(
                self.show_main_application_by_create_account_window
            )

        else:
            raise ValueError("Something went wrong!")

    def button_close_app(self) -> None:
        time.sleep(0.5)
        self.widget.close()

    def show_main_application_by_login_window(self) -> None:
        widget_log_in.hide()
        self.labelProgressbar.hide()
        self.change_status_of_elements(
            elements=[
                self.pushButtonSignIn,
                self.lineEditLogin,
                self.lineEditPassword,
                self.pushButtonCreateAccount,
                self.pushButtonExit,
            ],
            status=True,
        )
        form.show()

    def show_main_application_by_create_account_window(self) -> None:
        widget_create_account.hide()
        self.labelProgressbar.hide()
        self.change_status_of_elements(
            elements=[
                self.pushButtonRegister,
                self.lineEditLogin,
                self.lineEditPassword,
                self.lineEditConfirmPassword,
                self.pushButtonBackToMenu,
                self.pushButtonExit,
            ],
            status=True,
        )
        form.show()

    @staticmethod
    def show_login_window_and_hide_main_application() -> None:
        form.hide()
        login_ui.lineEditLogin.clear()
        login_ui.lineEditPassword.clear()
        create_account_ui.lineEditLogin.clear()
        create_account_ui.lineEditPassword.clear()
        create_account_ui.lineEditConfirmPassword.clear()
        widget_log_in.show()

    def button_go_to_create_account_window(self) -> None:
        widget_log_in.hide()
        self.lineEditLogin.clear()
        self.lineEditPassword.clear()
        widget_create_account.show()

    def button_back_to_menu_click(self) -> None:
        widget_create_account.hide()
        self.lineEditLogin.clear()
        self.lineEditPassword.clear()
        self.lineEditConfirmPassword.clear()
        widget_log_in.show()

    def run_gif_for_label_progressbar(self, function_name: Callable) -> None:
        self.labelProgressbar.show()
        self.movie.start()
        timer = QtCore.QTimer()
        timer.singleShot(3200, function_name)
        self.movie.jumpToFrame(0)

    @staticmethod
    def change_status_of_elements(elements: list[QtWidgets], status: bool) -> None:
        for element in elements:
            element.setEnabled(status)

    @staticmethod
    def create_line_edit_for_input_data(
        line_edit: QtWidgets.QLineEdit, line_edit_name: str, is_password: bool
    ) -> None:
        font = QtGui.QFont()
        font.setPointSize(18)
        line_edit.setFont(font)
        line_edit.setFocusPolicy(QtCore.Qt.FocusPolicy.StrongFocus)
        line_edit.setStyleSheet(
            "#%s {\n"
            "background: white;\n"
            "color: rgb(102, 113, 106);}\n"
            "#%s:focus {\n"
            "color: rgb(0,0,0);}" % (line_edit_name, line_edit_name)
        )
        line_edit.setInputMask("")
        line_edit.setText("")
        line_edit.setObjectName(f"{line_edit_name}")
        if is_password is True:
            line_edit.setEchoMode(QtWidgets.QLineEdit.EchoMode.Password)

    @staticmethod
    def create_round_push_button_with_icon(
        push_button: QtWidgets.QPushButton, push_button_name: str, path_to_icon: str
    ) -> None:
        push_button.setIcon(QtGui.QIcon(f"{path_to_icon}"))
        push_button.setIconSize(QtCore.QSize(75, 75))
        push_button.setCursor(QtCore.Qt.CursorShape.PointingHandCursor)
        push_button.setStyleSheet(
            "background: rgb(255, 255, 255); "
            "border: 2px solid rgb(234, 255, 65);"
            "border-radius: 40px;"
        )
        push_button.setObjectName(f"{push_button_name}")


if __name__ == "__main__":

    app = QtWidgets.QApplication(sys.argv)

    widget_log_in = QtWidgets.QWidget()
    widget_create_account = QtWidgets.QWidget()

    login_ui = UiWidget(window="login", widget_name=widget_log_in)
    create_account_ui = UiWidget(
        window="create_account", widget_name=widget_create_account
    )

    login_logic = LoginLogic()
    register_logic = RegisterLogic()

    widget_log_in.showFullScreen()
    form = QtWidgets.QWidget()

    ui = UiForm(form_name=form)

    ui.pushButtonLogOut.clicked.connect(
        login_ui.show_login_window_and_hide_main_application
    )

    sys.exit(app.exec())
