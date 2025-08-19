from PyQt6 import QtCore, QtGui, QtWidgets


class TripLogic(object):
    def __init__(self, form_name: QtWidgets.QWidget):
        self.form = form_name
        self.add_trip_frame = QtWidgets.QFrame(self.form)
        self.label_add_trip = QtWidgets.QLabel(self.add_trip_frame)
        self.label_date_from = QtWidgets.QLabel(self.add_trip_frame)
        self.date_edit_from = QtWidgets.QDateEdit(self.add_trip_frame)
        self.label_date_to = QtWidgets.QLabel(self.add_trip_frame)
        self.date_edit_to = QtWidgets.QDateEdit(self.add_trip_frame)
        self.line_edit_trip_place = QtWidgets.QLineEdit(self.add_trip_frame)
        self.push_button_add_trip = QtWidgets.QPushButton(self.add_trip_frame)
        self.add_trip_attraction_frame = QtWidgets.QFrame(self.form)
        self.label_add_trip_attraction = QtWidgets.QLabel(self.add_trip_attraction_frame)
        self.label_combobox_trip_id = QtWidgets.QLabel(self.add_trip_attraction_frame)
        self.combobox_trip_id = QtWidgets.QComboBox(self.add_trip_attraction_frame)
        self.add_trip_attraction_text_edit = QtWidgets.QTextEdit(self.add_trip_attraction_frame)
        self.push_button_add_trip_attraction = QtWidgets.QPushButton(self.add_trip_attraction_frame)
        self.add_trip_opinion_frame = QtWidgets.QFrame(self.form)
        self.label_add_trip_opinion = QtWidgets.QLabel(self.add_trip_opinion_frame)
        self.lineedit_first_name = QtWidgets.QLineEdit(self.add_trip_opinion_frame)
        self.lineedit_last_name = QtWidgets.QLineEdit(self.add_trip_opinion_frame)
        self.lineedit_email = QtWidgets.QLineEdit(self.add_trip_opinion_frame)
        self.label_combobox_trip_id_for_opinion = QtWidgets.QLabel(self.add_trip_opinion_frame)
        self.combobox_trip_id_for_opinion = QtWidgets.QComboBox(self.add_trip_opinion_frame)
        self.label_combobox_trip_grade = QtWidgets.QLabel(self.add_trip_opinion_frame)
        self.combobox_trip_grade = QtWidgets.QComboBox(self.add_trip_opinion_frame)
        self.add_trip_opinion_text_edit = QtWidgets.QTextEdit(self.add_trip_opinion_frame)
        self.push_button_add_trip_opinion = QtWidgets.QPushButton(self.add_trip_opinion_frame)
        self.setupUi()

    def setupUi(self):
        self.add_trip_frame.setGeometry(QtCore.QRect(250, 30, 1140, 150))
        self.create_frame_for_ui(
            frame=self.add_trip_frame, frame_name="add_trip_frame"
        )
        self.label_add_trip.setGeometry(QtCore.QRect(47, 20, 700, 50))
        self.create_label_for_ui(
            label=self.label_add_trip, label_name="label_add_trip", font_size=32
        )
        self.label_date_from.setGeometry(QtCore.QRect(50, 95, 125, 25))
        self.create_label_for_ui(
            label=self.label_date_from, label_name="label_date_from", font_size=20
        )
        self.date_edit_from.setGeometry(QtCore.QRect(180, 90, 150, 25))
        self.label_date_to.setGeometry(QtCore.QRect(355, 95, 125, 25))
        self.create_label_for_ui(
            label=self.label_date_to, label_name="label_date_to", font_size=20
        )
        self.date_edit_to.setGeometry(QtCore.QRect(460, 90, 150, 25))
        self.line_edit_trip_place.setGeometry(QtCore.QRect(635, 90, 150, 25))
        self.create_line_edit_for_ui(
            lineedit=self.line_edit_trip_place, lineedit_name="line_edit_trip_place"
        )
        self.push_button_add_trip.setGeometry(QtCore.QRect(830, 90, 250, 25))
        self.create_push_button_for_ui(
            self.push_button_add_trip,
            "push_button_add_trip",
        )
        self.add_trip_attraction_frame.setGeometry(QtCore.QRect(250, 230, 1140, 340))
        self.create_frame_for_ui(
            frame=self.add_trip_attraction_frame, frame_name="add_trip_attraction_frame"
        )
        self.label_add_trip_attraction.setGeometry(QtCore.QRect(47, 20, 700, 50))
        self.create_label_for_ui(
            label=self.label_add_trip_attraction, label_name="label_add_trip_attraction", font_size=32
        )
        self.label_combobox_trip_id.setGeometry(QtCore.QRect(47, 65, 80, 50))
        self.create_label_for_ui(
            label=self.label_combobox_trip_id, label_name="label_combobox_trip_id", font_size=18
        )
        self.combobox_trip_id.setGeometry(QtCore.QRect(135, 60, 250, 50))
        font = QtGui.QFont()
        font.setFamily("Georgia")
        font.setPointSize(18)
        self.combobox_trip_id.setFont(font)
        self.combobox_trip_id.setStyleSheet(
            "color: #f9faed; font-family: 'CopperPlate', serif; font-size: 25px; font-weight: normal;\n"
            "margin: 0px;\n"
            "padding-left: 10px; padding-bottom: 5px;"
        )
        self.combobox_trip_id.setObjectName("comboboxTripId")
        self.add_trip_attraction_text_edit.setGeometry(QtCore.QRect(47, 120, 1046, 180))
        self.add_trip_attraction_text_edit.setFont(font)
        self.add_trip_attraction_text_edit.setObjectName("add_trip_attraction_text_edit")
        self.push_button_add_trip_attraction.setGeometry(QtCore.QRect(830, 60, 250, 25))
        self.create_push_button_for_ui(
            self.push_button_add_trip_attraction,
            "push_button_add_trip_attraction",
        )
        self.add_trip_opinion_frame.setGeometry(QtCore.QRect(250, 620, 1140, 250))
        self.create_frame_for_ui(
            frame=self.add_trip_opinion_frame, frame_name="add_trip_opinion_frame"
        )
        self.label_add_trip_opinion.setGeometry(QtCore.QRect(47, 20, 700, 50))
        self.create_label_for_ui(
            label=self.label_add_trip_opinion, label_name="label_add_trip_opinion", font_size=32
        )
        self.lineedit_first_name.setGeometry(QtCore.QRect(47, 70, 325, 25))
        self.create_line_edit_for_ui(
            lineedit=self.lineedit_first_name, lineedit_name="line_edit_first_name"
        )
        self.lineedit_last_name.setGeometry(QtCore.QRect(47, 110, 325, 25))
        self.create_line_edit_for_ui(
            lineedit=self.lineedit_last_name, lineedit_name="line_edit_last_name"
        )
        self.lineedit_email.setGeometry(QtCore.QRect(47, 150, 325, 25))
        self.create_line_edit_for_ui(
            lineedit=self.lineedit_email, lineedit_name="line_edit_email"
        )
        self.label_combobox_trip_id_for_opinion.setGeometry(QtCore.QRect(420, 30, 250, 30))
        self.create_label_for_ui(
            label=self.label_combobox_trip_id_for_opinion, label_name="label_combobox_trip_id_for_opinion", font_size=18
        )
        self.combobox_trip_id_for_opinion.setGeometry(QtCore.QRect(420, 60, 250, 50))
        font = QtGui.QFont()
        font.setFamily("Georgia")
        font.setPointSize(18)
        self.combobox_trip_id_for_opinion.setFont(font)
        self.combobox_trip_id_for_opinion.setStyleSheet(
            "color: #f9faed; font-family: 'CopperPlate', serif; font-size: 25px; font-weight: normal;\n"
            "margin: 0px;\n"
            "padding-left: 10px; padding-bottom: 5px;"
        )
        self.combobox_trip_id.setObjectName("comboboxTripIdForOpinion")
        self.label_combobox_trip_grade.setGeometry(QtCore.QRect(420, 130, 250, 30))
        self.create_label_for_ui(
            label=self.label_combobox_trip_grade, label_name="label_combobox_trip_grade", font_size=18
        )
        self.combobox_trip_grade.setGeometry(QtCore.QRect(420, 160, 250, 50))
        font = QtGui.QFont()
        font.setFamily("Georgia")
        font.setPointSize(18)
        self.combobox_trip_grade.setFont(font)
        self.combobox_trip_grade.setStyleSheet(
            "color: #f9faed; font-family: 'CopperPlate', serif; font-size: 25px; font-weight: normal;\n"
            "margin: 0px;\n"
            "padding-left: 10px; padding-bottom: 5px;"
        )
        self.combobox_trip_id.setObjectName("comboboxTripGrade")
        self.combobox_trip_grade.addItems(
            ["1/10", "2/10", "3/10", "4/10", "5/10", "6/10", "7/10", "8/10", "9/10", "10/10"])
        self.add_trip_opinion_text_edit.setGeometry(QtCore.QRect(710, 70, 400, 130))
        self.add_trip_opinion_text_edit.setFont(font)
        self.add_trip_opinion_text_edit.setObjectName("add_trip_opinion_text_edit")
        self.push_button_add_trip_opinion.setGeometry(QtCore.QRect(830, 30, 250, 25))
        self.create_push_button_for_ui(
            self.push_button_add_trip_opinion,
            "push_button_add_trip_opinion",
        )
        self.retranslateUi()

    def retranslateUi(self):
        _translate = QtCore.QCoreApplication.translate
        self.form.setWindowTitle(_translate("Trips", "Trips"))
        self.label_add_trip.setText(_translate("Trips", "Add trip"))
        self.label_date_from.setText(_translate("Trips", "Date from:"))
        self.label_date_to.setText(_translate("Trips", "Date to:"))
        self.push_button_add_trip.setText(_translate("Trips", "Add trip"))
        self.line_edit_trip_place.setPlaceholderText(_translate("Trips", "trip place"))
        self.label_add_trip_attraction.setText(_translate("Trips", "Add attraction to trip"))
        self.label_combobox_trip_id.setText(_translate("Trips", "Trip ID:"))
        self.add_trip_attraction_text_edit.setPlaceholderText(
            _translate("Trips", "Provide information about attraction for trip here..."))
        self.push_button_add_trip_attraction.setText(_translate("Trips", "Add attraction to trip"))
        self.label_add_trip_opinion.setText(_translate("Trips", "Add opinion to trip"))
        self.label_combobox_trip_id_for_opinion.setText(_translate("Trips", "Trip ID:"))
        self.label_combobox_trip_grade.setText(_translate("Trips", "Trip grade:"))
        self.lineedit_first_name.setPlaceholderText(_translate("Trips", "First name"))
        self.lineedit_last_name.setPlaceholderText(_translate("Trips", "Last name"))
        self.lineedit_email.setPlaceholderText(_translate("Trips", "Email"))
        self.add_trip_opinion_text_edit.setPlaceholderText(
            _translate("Trips", "Provide personal opinion of trip here..."))
        self.push_button_add_trip_opinion.setText(_translate("Trips", "Add opinion to trip"))

    @staticmethod
    def create_frame_for_ui(
            frame: QtWidgets.QFrame, frame_name: str
    ) -> None:
        frame.setStyleSheet(
            "#%s {\n"
            "background: rgba(61, 14, 49, 0.8);\n"
            "border: 1px solid rgb(234, 255, 65);\n"
            "border-radius: 20px;}" % frame_name
        )
        frame.setFrameShape(QtWidgets.QFrame.Shape.StyledPanel)
        frame.setFrameShadow(QtWidgets.QFrame.Shadow.Plain)
        frame.setObjectName(f"{frame_name}")
        frame.setLineWidth(1)

    @staticmethod
    def create_label_for_ui(
            label: QtWidgets.QLabel, label_name: str, font_size: int
    ) -> None:
        font = QtGui.QFont()
        font.setFamily("Georgia")
        font.setPointSize(font_size)
        label.setFont(font)
        label.setStyleSheet(
            "color: #f9faed; font-family: 'CopperPlate', serif; font-weight: normal;"
            "line-height: 48px;"
            "padding-bottom: 10px;"
        )
        label.setObjectName(f"{label_name}")

    @staticmethod
    def create_push_button_for_ui(
            push_button: QtWidgets.QPushButton, push_button_name: str
    ) -> None:
        push_button.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.PointingHandCursor))
        push_button.setFocusPolicy(QtCore.Qt.FocusPolicy.ClickFocus)
        push_button.setStyleSheet(
            "#%s {\n"
            "border: 1px solid rgb(185, 255, 85);\n"
            "border-radius: 5px;\n"
            "background: rgba(3, 120, 215, 0.86);\n"
            "color: #f9faed; font-family: 'CopperPlate', serif; font-size: 15px; font-weight: normal;\n"
            "}\n"
            "#%s:hover {\n"
            "background: rgb(89, 15, 35);\n"
            "color: rgb(185, 255, 85);}" % (push_button_name, push_button_name)
        )
        push_button.setAutoDefault(False)
        push_button.setObjectName(f"{push_button_name}")

    @staticmethod
    def create_line_edit_for_ui(
            lineedit: QtWidgets.QLineEdit, lineedit_name: str
    ) -> None:
        font = QtGui.QFont()
        font.setPointSize(18)
        lineedit.setFont(font)
        lineedit.setFocusPolicy(QtCore.Qt.FocusPolicy.StrongFocus)
        lineedit.setStyleSheet(
            "#%s {\n"
            "background: rgb(0,0,0);\n"
            "color: rgb(255,255,255);}\n"
            "#%s:focus {\n"
            "color: rgb(102, 113, 106);}" % (lineedit_name, lineedit_name)
        )
        lineedit.setInputMask("")
        lineedit.setText("")
        lineedit.setObjectName(f"{lineedit_name}")

    def hide(self):
        self.add_trip_frame.hide()
        self.add_trip_attraction_frame.hide()
        self.add_trip_opinion_frame.hide()

    def show(self):
        self.add_trip_frame.show()
        self.add_trip_attraction_frame.show()
        self.add_trip_opinion_frame.show()
