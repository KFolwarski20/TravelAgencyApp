from PyQt6 import QtCore, QtGui, QtWidgets


class HotelLogic(object):
    def __init__(self, form_name: QtWidgets.QWidget):
        self.form = form_name
        self.add_hotel_to_trip_frame = QtWidgets.QFrame(self.form)
        self.label_add_hotel_to_trip = QtWidgets.QLabel(self.add_hotel_to_trip_frame)
        self.lineedit_hotel_name = QtWidgets.QLineEdit(self.add_hotel_to_trip_frame)
        self.lineedit_hotel_address = QtWidgets.QLineEdit(self.add_hotel_to_trip_frame)
        self.lineedit_hotel_phone = QtWidgets.QLineEdit(self.add_hotel_to_trip_frame)
        self.lineedit_hotel_email = QtWidgets.QLineEdit(self.add_hotel_to_trip_frame)
        self.lineedit_hotel_webpage = QtWidgets.QLineEdit(self.add_hotel_to_trip_frame)
        self.lineedit_hotel_grade = QtWidgets.QLineEdit(self.add_hotel_to_trip_frame)
        self.lineedit_hotel_price = QtWidgets.QLineEdit(self.add_hotel_to_trip_frame)
        self.label_date_from = QtWidgets.QLabel(self.add_hotel_to_trip_frame)
        self.date_edit_from = QtWidgets.QDateEdit(self.add_hotel_to_trip_frame)
        self.label_date_to = QtWidgets.QLabel(self.add_hotel_to_trip_frame)
        self.date_edit_to = QtWidgets.QDateEdit(self.add_hotel_to_trip_frame)
        self.label_combobox_trip_id = QtWidgets.QLabel(self.add_hotel_to_trip_frame)
        self.combobox_trip_id = QtWidgets.QComboBox(self.add_hotel_to_trip_frame)
        self.push_button_add_hotel_to_trip = QtWidgets.QPushButton(self.add_hotel_to_trip_frame)
        self.add_additional_services_frame = QtWidgets.QFrame(self.form)
        self.label_add_additional_services_to_hotel = QtWidgets.QLabel(self.add_additional_services_frame)
        self.label_combobox_hotel_id = QtWidgets.QLabel(self.add_additional_services_frame)
        self.combobox_hotel_id = QtWidgets.QComboBox(self.add_additional_services_frame)
        self.add_additional_services_text_edit = QtWidgets.QTextEdit(self.add_additional_services_frame)
        self.push_button_add_additional_services = QtWidgets.QPushButton(self.add_additional_services_frame)
        self.add_transportation_details_frame = QtWidgets.QFrame(self.form)
        self.label_add_transportation_details = QtWidgets.QLabel(self.add_transportation_details_frame)
        self.label_combobox_hotel_id_for_transport = QtWidgets.QLabel(self.add_transportation_details_frame)
        self.combobox_hotel_id_for_transport = QtWidgets.QComboBox(self.add_transportation_details_frame)
        self.add_transportation_details_to_hotel = QtWidgets.QTextEdit(self.add_transportation_details_frame)
        self.add_transportation_details_from_hotel = QtWidgets.QTextEdit(self.add_transportation_details_frame)
        self.push_button_add_transportation_details = QtWidgets.QPushButton(self.add_transportation_details_frame)
        self.add_hotel_opinion_frame = QtWidgets.QFrame(self.form)
        self.label_add_hotel_opinion = QtWidgets.QLabel(self.add_hotel_opinion_frame)
        self.lineedit_first_name = QtWidgets.QLineEdit(self.add_hotel_opinion_frame)
        self.lineedit_last_name = QtWidgets.QLineEdit(self.add_hotel_opinion_frame)
        self.lineedit_email = QtWidgets.QLineEdit(self.add_hotel_opinion_frame)
        self.label_date_of_stay = QtWidgets.QLabel(self.add_hotel_opinion_frame)
        self.date_edit_of_stay = QtWidgets.QDateEdit(self.add_hotel_opinion_frame)
        self.label_combobox_hotel_id_for_opinion = QtWidgets.QLabel(self.add_hotel_opinion_frame)
        self.combobox_hotel_id_for_opinion = QtWidgets.QComboBox(self.add_hotel_opinion_frame)
        self.label_combobox_hotel_grade = QtWidgets.QLabel(self.add_hotel_opinion_frame)
        self.combobox_hotel_grade = QtWidgets.QComboBox(self.add_hotel_opinion_frame)
        self.add_hotel_opinion_text_edit = QtWidgets.QTextEdit(self.add_hotel_opinion_frame)
        self.push_button_add_hotel_opinion = QtWidgets.QPushButton(self.add_hotel_opinion_frame)
        self.setupUi()

    def setupUi(self):
        self.add_hotel_to_trip_frame.setGeometry(QtCore.QRect(250, 30, 1140, 200))
        self.create_frame_for_ui(
            frame=self.add_hotel_to_trip_frame, frame_name="add_hotel_to_trip_frame"
        )
        self.label_add_hotel_to_trip.setGeometry(QtCore.QRect(47, 20, 700, 50))
        self.create_label_for_ui(
            label=self.label_add_hotel_to_trip, label_name="label_add_hotel_to_trip", font_size=32
        )
        self.lineedit_hotel_name.setGeometry(QtCore.QRect(47, 70, 325, 25))
        self.create_line_edit_for_ui(
            lineedit=self.lineedit_hotel_name, lineedit_name="line_edit_hotel_name"
        )
        self.lineedit_hotel_address.setGeometry(QtCore.QRect(47, 100, 325, 25))
        self.create_line_edit_for_ui(
            lineedit=self.lineedit_hotel_address, lineedit_name="line_edit_hotel_address"
        )
        self.lineedit_hotel_phone.setGeometry(QtCore.QRect(47, 130, 325, 25))
        self.create_line_edit_for_ui(
            lineedit=self.lineedit_hotel_phone, lineedit_name="line_edit_hotel_phone"
        )
        self.lineedit_hotel_email.setGeometry(QtCore.QRect(47, 160, 325, 25))
        self.create_line_edit_for_ui(
            lineedit=self.lineedit_hotel_email, lineedit_name="line_edit_hotel_email"
        )
        self.lineedit_hotel_webpage.setGeometry(QtCore.QRect(450, 70, 325, 25))
        self.create_line_edit_for_ui(
            lineedit=self.lineedit_hotel_webpage, lineedit_name="line_edit_hotel_webpage"
        )
        self.lineedit_hotel_grade.setGeometry(QtCore.QRect(450, 100, 325, 25))
        self.create_line_edit_for_ui(
            lineedit=self.lineedit_hotel_grade, lineedit_name="line_edit_hotel_grade"
        )
        self.lineedit_hotel_price.setGeometry(QtCore.QRect(450, 130, 325, 25))
        self.create_line_edit_for_ui(
            lineedit=self.lineedit_hotel_price, lineedit_name="line_edit_hotel_price"
        )
        self.label_combobox_trip_id.setGeometry(QtCore.QRect(450, 165, 80, 25))
        self.create_label_for_ui(
            label=self.label_combobox_trip_id, label_name="label_combobox_trip_id", font_size=18
        )
        self.combobox_trip_id.setGeometry(QtCore.QRect(550, 162, 230, 25))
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
        self.label_date_from.setGeometry(QtCore.QRect(880, 70, 150, 25))
        self.create_label_for_ui(
            label=self.label_date_from, label_name="label_date_from", font_size=20
        )
        self.date_edit_from.setGeometry(QtCore.QRect(880, 90, 150, 25))
        self.label_date_to.setGeometry(QtCore.QRect(880, 130, 150, 25))
        self.create_label_for_ui(
            label=self.label_date_to, label_name="label_date_to", font_size=20
        )
        self.date_edit_to.setGeometry(QtCore.QRect(880, 150, 150, 25))
        self.push_button_add_hotel_to_trip.setGeometry(QtCore.QRect(830, 30, 270, 25))
        self.create_push_button_for_ui(
            self.push_button_add_hotel_to_trip,
            "push_button_add_hotel_to_trip",
        )
        self.add_additional_services_frame.setGeometry(QtCore.QRect(250, 250, 1140, 150))
        self.create_frame_for_ui(
            frame=self.add_additional_services_frame, frame_name="add_additional_services_frame"
        )
        self.label_add_additional_services_to_hotel.setGeometry(QtCore.QRect(47, 20, 700, 50))
        self.create_label_for_ui(
            label=self.label_add_additional_services_to_hotel, label_name="label_add_additional_services_to_hotel",
            font_size=32)
        self.label_combobox_hotel_id.setGeometry(QtCore.QRect(47, 70, 120, 25))
        self.create_label_for_ui(
            label=self.label_combobox_hotel_id, label_name="label_combobox_hotel_id", font_size=18
        )
        self.combobox_hotel_id.setGeometry(QtCore.QRect(47, 100, 120, 25))
        font = QtGui.QFont()
        font.setFamily("Georgia")
        font.setPointSize(18)
        self.combobox_trip_id.setFont(font)
        self.combobox_trip_id.setStyleSheet(
            "color: #f9faed; font-family: 'CopperPlate', serif; font-size: 25px; font-weight: normal;\n"
            "margin: 0px;\n"
            "padding-left: 10px; padding-bottom: 5px;"
        )
        self.combobox_trip_id.setObjectName("comboboxHotelId")
        self.add_additional_services_text_edit.setGeometry(QtCore.QRect(180, 70, 930, 55))
        self.add_additional_services_text_edit.setFont(font)
        self.add_additional_services_text_edit.setObjectName("add_additional_services_text_edit")
        self.push_button_add_additional_services.setGeometry(QtCore.QRect(830, 30, 270, 25))
        self.create_push_button_for_ui(
            self.push_button_add_additional_services,
            "push_button_add_additional_services",
        )
        self.add_transportation_details_frame.setGeometry(QtCore.QRect(250, 430, 1140, 150))
        self.create_frame_for_ui(
            frame=self.add_transportation_details_frame, frame_name="add_transportation_details_frame"
        )
        self.label_add_transportation_details.setGeometry(QtCore.QRect(47, 20, 700, 50))
        self.create_label_for_ui(
            label=self.label_add_transportation_details, label_name="label_add_transportation_details", font_size=32)
        self.label_combobox_hotel_id_for_transport.setGeometry(QtCore.QRect(47, 70, 120, 25))
        self.create_label_for_ui(
            label=self.label_combobox_hotel_id_for_transport, label_name="label_combobox_hotel_id_for_transport",
            font_size=18)
        self.combobox_hotel_id_for_transport.setGeometry(QtCore.QRect(47, 100, 120, 25))
        font = QtGui.QFont()
        font.setFamily("Georgia")
        font.setPointSize(18)
        self.combobox_hotel_id_for_transport.setFont(font)
        self.combobox_hotel_id_for_transport.setStyleSheet(
            "color: #f9faed; font-family: 'CopperPlate', serif; font-size: 25px; font-weight: normal;\n"
            "margin: 0px;\n"
            "padding-left: 10px; padding-bottom: 5px;"
        )
        self.combobox_hotel_id_for_transport.setObjectName("comboboxHotelIdForTransport")
        self.add_transportation_details_from_hotel.setGeometry(QtCore.QRect(180, 70, 465, 55))
        self.add_transportation_details_from_hotel.setFont(font)
        self.add_transportation_details_from_hotel.setObjectName("add_transportation_details_from_hotel")
        self.add_transportation_details_to_hotel.setGeometry(QtCore.QRect(650, 70, 465, 55))
        self.add_transportation_details_to_hotel.setFont(font)
        self.add_transportation_details_to_hotel.setObjectName("add_transportation_details_to_hotel")
        self.push_button_add_transportation_details.setGeometry(QtCore.QRect(830, 30, 270, 25))
        self.create_push_button_for_ui(
            self.push_button_add_transportation_details,
            "push_button_add_transportation_details",
        )
        self.add_hotel_opinion_frame.setGeometry(QtCore.QRect(250, 620, 1140, 250))
        self.create_frame_for_ui(
            frame=self.add_hotel_opinion_frame, frame_name="add_hotel_opinion_frame"
        )
        self.label_add_hotel_opinion.setGeometry(QtCore.QRect(47, 20, 700, 50))
        self.create_label_for_ui(
            label=self.label_add_hotel_opinion, label_name="label_add_hotel_opinion", font_size=32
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
        self.label_date_of_stay.setGeometry(QtCore.QRect(47, 190, 200, 25))
        self.create_label_for_ui(
            label=self.label_date_of_stay, label_name="label_date_of_stay", font_size=20
        )
        self.date_edit_of_stay.setGeometry(QtCore.QRect(200, 183, 125, 25))
        self.label_combobox_hotel_id_for_opinion.setGeometry(QtCore.QRect(420, 30, 250, 30))
        self.create_label_for_ui(
            label=self.label_combobox_hotel_id_for_opinion, label_name="label_combobox_hotel_id_for_opinion",
            font_size=18)
        self.combobox_hotel_id_for_opinion.setGeometry(QtCore.QRect(420, 60, 250, 50))
        font = QtGui.QFont()
        font.setFamily("Georgia")
        font.setPointSize(18)
        self.combobox_hotel_id_for_opinion.setFont(font)
        self.combobox_hotel_id_for_opinion.setStyleSheet(
            "color: #f9faed; font-family: 'CopperPlate', serif; font-size: 25px; font-weight: normal;\n"
            "margin: 0px;\n"
            "padding-left: 10px; padding-bottom: 5px;"
        )
        self.combobox_trip_id.setObjectName("comboboxHotelIdForOpinion")
        self.label_combobox_hotel_grade.setGeometry(QtCore.QRect(420, 130, 250, 30))
        self.create_label_for_ui(
            label=self.label_combobox_hotel_grade, label_name="label_combobox_hotel_grade", font_size=18
        )
        self.combobox_hotel_grade.setGeometry(QtCore.QRect(420, 160, 250, 50))
        font = QtGui.QFont()
        font.setFamily("Georgia")
        font.setPointSize(18)
        self.combobox_hotel_grade.setFont(font)
        self.combobox_hotel_grade.setStyleSheet(
            "color: #f9faed; font-family: 'CopperPlate', serif; font-size: 25px; font-weight: normal;\n"
            "margin: 0px;\n"
            "padding-left: 10px; padding-bottom: 5px;"
        )
        self.combobox_trip_id.setObjectName("comboboxHotelGrade")
        self.combobox_hotel_grade.addItems(
            ["1/10", "2/10", "3/10", "4/10", "5/10", "6/10", "7/10", "8/10", "9/10", "10/10"])
        self.add_hotel_opinion_text_edit.setGeometry(QtCore.QRect(710, 70, 400, 130))
        self.add_hotel_opinion_text_edit.setFont(font)
        self.add_hotel_opinion_text_edit.setObjectName("add_trip_opinion_text_edit")
        self.push_button_add_hotel_opinion.setGeometry(QtCore.QRect(830, 30, 250, 25))
        self.create_push_button_for_ui(
            self.push_button_add_hotel_opinion,
            "push_button_add_trip_opinion",
        )
        self.retranslateUi()

    def retranslateUi(self):
        _translate = QtCore.QCoreApplication.translate
        self.form.setWindowTitle(_translate("Hotels", "Hotels"))
        self.label_add_hotel_to_trip.setText(_translate("Hotels", "Add hotel to trip"))
        self.lineedit_hotel_name.setPlaceholderText(_translate("Hotels", "Hotel name"))
        self.lineedit_hotel_address.setPlaceholderText(_translate("Hotels", "Hotel address"))
        self.lineedit_hotel_phone.setPlaceholderText(_translate("Hotels", "Hotel phone"))
        self.lineedit_hotel_email.setPlaceholderText(_translate("Hotels", "Hotel email"))
        self.lineedit_hotel_webpage.setPlaceholderText(_translate("Hotels", "Hotel webpage"))
        self.lineedit_hotel_grade.setPlaceholderText(_translate("Hotels", "Hotel grade"))
        self.lineedit_hotel_price.setPlaceholderText(_translate("Hotels", "Hotel price"))
        self.label_combobox_trip_id.setText(_translate("Hotels", "Trip ID:"))
        self.label_date_from.setText(_translate("Hotels", "Date from:"))
        self.label_date_to.setText(_translate("Hotels", "Date to:"))
        self.push_button_add_hotel_to_trip.setText(_translate("Hotels", "Add hotel to trip"))
        self.label_add_additional_services_to_hotel.setText(
            _translate("Hotels", "Add additional services to hotel"))
        self.label_combobox_hotel_id.setText(_translate("Hotels", "Hotel ID:"))
        self.add_additional_services_text_edit.setPlaceholderText(
            _translate("Hotels", "Provide information about additional services for hotel here..."))
        self.push_button_add_additional_services.setText(
            _translate("Hotels", "Add additional services to hotel"))
        self.label_add_transportation_details.setText(
            _translate("Hotels", "Add transportation details"))
        self.label_combobox_hotel_id_for_transport.setText(_translate("Hotels", "Hotel ID:"))
        self.add_transportation_details_from_hotel.setPlaceholderText(
            _translate("Hotels", "Provide information about transportation details from hotel here..."))
        self.add_transportation_details_to_hotel.setPlaceholderText(
            _translate("Hotels", "Provide information about transportation details to hotel here..."))
        self.push_button_add_transportation_details.setText(
            _translate("Hotels", "Add transportation details"))
        self.label_add_hotel_opinion.setText(_translate("Hotels", "Add opinion to hotel"))
        self.label_combobox_hotel_id_for_opinion.setText(_translate("Hotels", "Hotel ID:"))
        self.label_combobox_hotel_grade.setText(_translate("Hotels", "Hotel grade:"))
        self.lineedit_first_name.setPlaceholderText(_translate("Hotels", "First name"))
        self.lineedit_last_name.setPlaceholderText(_translate("Hotels", "Last name"))
        self.lineedit_email.setPlaceholderText(_translate("Hotels", "Email"))
        self.label_date_of_stay.setText(_translate("Hotels", "Date of stay:"))
        self.add_hotel_opinion_text_edit.setPlaceholderText(
            _translate("Hotels", "Provide personal opinion of hotel here..."))
        self.push_button_add_hotel_opinion.setText(_translate("Hotels", "Add opinion to hotel"))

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
        self.add_hotel_to_trip_frame.hide()
        self.add_additional_services_frame.hide()
        self.add_transportation_details_frame.hide()
        self.add_hotel_opinion_frame.hide()

    def show(self):
        self.add_hotel_to_trip_frame.show()
        self.add_additional_services_frame.show()
        self.add_transportation_details_frame.show()
        self.add_hotel_opinion_frame.show()
