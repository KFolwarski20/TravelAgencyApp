from PyQt6 import QtCore, QtGui, QtWidgets
from travel_agency.database_connection_manager import DBConnectionManager


class ReservationLogic(object):
    def __init__(self, form_name: QtWidgets.QWidget):
        self.form = form_name
        self.search_trip_frame = QtWidgets.QFrame(self.form)
        self.label_search_trip = QtWidgets.QLabel(self.search_trip_frame)
        self.label_date_from = QtWidgets.QLabel(self.search_trip_frame)
        self.date_edit_from = QtWidgets.QDateEdit(self.search_trip_frame)
        self.label_date_to = QtWidgets.QLabel(self.search_trip_frame)
        self.date_edit_to = QtWidgets.QDateEdit(self.search_trip_frame)
        self.push_button_find_trip = QtWidgets.QPushButton(self.search_trip_frame)
        self.reservation_frame = QtWidgets.QFrame(self.form)
        self.list_trips = QtWidgets.QListWidget(self.reservation_frame)
        self.label_list_trips = QtWidgets.QLabel(self.reservation_frame)
        self.list_hotels = QtWidgets.QListWidget(self.reservation_frame)
        self.label_list_hotels = QtWidgets.QLabel(self.reservation_frame)
        self.label_reservation = QtWidgets.QLabel(self.reservation_frame)
        self.line_edit_trip_reservation = QtWidgets.QLineEdit(self.reservation_frame)
        self.line_edit_hotel_reservation = QtWidgets.QLineEdit(self.reservation_frame)
        self.label_num_of_nights = QtWidgets.QLabel(self.reservation_frame)
        self.spin_box_num_of_nights = QtWidgets.QSpinBox(self.reservation_frame)
        self.label_client_data = QtWidgets.QLabel(self.reservation_frame)
        self.lineedit_first_name = QtWidgets.QLineEdit(self.reservation_frame)
        self.lineedit_last_name = QtWidgets.QLineEdit(self.reservation_frame)
        self.lineedit_address = QtWidgets.QLineEdit(self.reservation_frame)
        self.lineedit_mobile_phone = QtWidgets.QLineEdit(self.reservation_frame)
        self.lineedit_email = QtWidgets.QLineEdit(self.reservation_frame)
        self.push_button_confirm_reservation = QtWidgets.QPushButton(self.reservation_frame)
        self.setupUi()

    def setupUi(self):
        self.search_trip_frame.setGeometry(QtCore.QRect(250, 30, 1140, 150))
        self.create_frame_for_ui(
            frame=self.search_trip_frame, frame_name="search_trip_frame"
        )
        self.label_search_trip.setGeometry(QtCore.QRect(47, 20, 700, 50))
        self.create_label_for_ui(
            label=self.label_search_trip, label_name="label_search_trip", font_size=32
        )
        self.label_date_from.setGeometry(QtCore.QRect(50, 95, 125, 25))
        self.create_label_for_ui(
            label=self.label_date_from, label_name="label_date_from", font_size=20
        )
        self.date_edit_from.setGeometry(QtCore.QRect(200, 90, 150, 25))
        self.label_date_to.setGeometry(QtCore.QRect(400, 95, 125, 25))
        self.create_label_for_ui(
            label=self.label_date_to, label_name="label_date_to", font_size=20
        )
        self.date_edit_to.setGeometry(QtCore.QRect(550, 90, 150, 25))
        self.push_button_find_trip.setGeometry(QtCore.QRect(770, 90, 300, 25))
        self.create_push_button_for_ui(
            self.push_button_find_trip,
            "push_button_find_trip",
        )
        self.push_button_find_trip.clicked.connect(self.search_trip_for_the_given_date_range)
        self.reservation_frame.setGeometry(QtCore.QRect(250, 210, 1140, 650))
        self.create_frame_for_ui(
            frame=self.reservation_frame, frame_name="reservation_frame"
        )
        self.list_trips.setGeometry(QtCore.QRect(30, 70, 300, 550))
        self.label_list_trips.setGeometry(QtCore.QRect(100, 40, 200, 25))
        self.create_label_for_ui(
            label=self.label_list_trips, label_name="label_list_trips", font_size=20
        )
        self.list_hotels.setGeometry(QtCore.QRect(360, 70, 370, 550))
        self.label_list_hotels.setGeometry(QtCore.QRect(455, 40, 200, 25))
        self.create_label_for_ui(
            label=self.label_list_hotels, label_name="label_list_hotels", font_size=20
        )
        self.label_reservation.setGeometry(QtCore.QRect(830, 40, 200, 25))
        self.create_label_for_ui(
            label=self.label_reservation, label_name="label_reservation", font_size=20
        )
        self.line_edit_trip_reservation.setGeometry(QtCore.QRect(770, 70, 325, 25))
        self.line_edit_trip_reservation.setReadOnly(True)
        self.create_line_edit_for_ui(
            lineedit=self.line_edit_trip_reservation, lineedit_name="line_edit_trip_reservation"
        )
        self.line_edit_hotel_reservation.setGeometry(QtCore.QRect(770, 110, 325, 25))
        self.line_edit_hotel_reservation.setReadOnly(True)
        self.create_line_edit_for_ui(
            lineedit=self.line_edit_hotel_reservation, lineedit_name="line_edit_hotel_reservation"
        )
        self.label_num_of_nights.setGeometry(QtCore.QRect(830, 180, 325, 25))
        self.create_label_for_ui(
            label=self.label_num_of_nights, label_name="label_num_of_nights", font_size=20
        )
        self.spin_box_num_of_nights.setGeometry(QtCore.QRect(770, 230, 325, 25))
        self.spin_box_num_of_nights.setMinimum(1)
        self.spin_box_num_of_nights.setMaximum(10)
        self.label_client_data.setGeometry(QtCore.QRect(815, 300, 210, 25))
        self.create_label_for_ui(
            label=self.label_client_data, label_name="label_client_data", font_size=20
        )
        self.lineedit_first_name.setGeometry(QtCore.QRect(770, 340, 325, 25))
        self.create_line_edit_for_ui(
            lineedit=self.lineedit_first_name, lineedit_name="line_edit_first_name"
        )
        self.lineedit_last_name.setGeometry(QtCore.QRect(770, 380, 325, 25))
        self.create_line_edit_for_ui(
            lineedit=self.lineedit_last_name, lineedit_name="line_edit_last_name"
        )
        self.lineedit_address.setGeometry(QtCore.QRect(770, 420, 325, 25))
        self.create_line_edit_for_ui(
            lineedit=self.lineedit_address, lineedit_name="line_edit_address"
        )
        self.lineedit_mobile_phone.setGeometry(QtCore.QRect(770, 460, 325, 25))
        self.create_line_edit_for_ui(
            lineedit=self.lineedit_mobile_phone, lineedit_name="line_edit_mobile_phone"
        )
        self.lineedit_email.setGeometry(QtCore.QRect(770, 500, 325, 25))
        self.create_line_edit_for_ui(
            lineedit=self.lineedit_email, lineedit_name="line_edit_email"
        )
        self.push_button_confirm_reservation.setGeometry(QtCore.QRect(770, 560, 325, 25))
        self.create_push_button_for_ui(
            self.push_button_confirm_reservation,
            "push_button_confirm_reservation",
        )
        self.list_trips.itemSelectionChanged.connect(self.on_table_trips_selection_changed)
        self.list_hotels.itemSelectionChanged.connect(self.on_table_hotels_selection_changed)
        self.list_trips.itemClicked.connect(self.display_hotels_for_selected_trip)
        self.retranslateUi()

    def retranslateUi(self):
        _translate = QtCore.QCoreApplication.translate
        self.form.setWindowTitle(_translate("Reservations", "Reservations"))
        self.label_search_trip.setText(_translate("Reservations", "Look for trips in the given time period"))
        self.label_date_from.setText(_translate("Reservations", "Date from:"))
        self.label_date_to.setText(_translate("Reservations", "Date to:"))
        self.push_button_find_trip.setText(_translate("Reservations", "Search"))
        self.label_list_trips.setText(_translate("Reservations", "Available trips"))
        self.label_list_hotels.setText(_translate("Reservations", "Available hotels"))
        self.label_reservation.setText(_translate("Reservations", "Your reservation"))
        self.line_edit_trip_reservation.setPlaceholderText(_translate("Reservations", "SELECTED TRIP"))
        self.line_edit_hotel_reservation.setPlaceholderText(_translate("Reservations", "SELECTED HOTEL"))
        self.label_num_of_nights.setText(_translate("Reservations", "Number of nights"))
        self.label_client_data.setText(_translate("Reservations", "Your personal data"))
        self.lineedit_first_name.setPlaceholderText(_translate("Reservations", "First name"))
        self.lineedit_last_name.setPlaceholderText(_translate("Reservations", "Last name"))
        self.lineedit_address.setPlaceholderText(_translate("Reservations", "Address"))
        self.lineedit_mobile_phone.setPlaceholderText(_translate("Reservations", "Mobile phone"))
        self.lineedit_email.setPlaceholderText(_translate("Reservations", "Email"))
        self.push_button_confirm_reservation.setText(_translate("Reservations", "Confirm reservation"))

    def search_trip_for_the_given_date_range(self):
        self.list_trips.clear()
        self.list_hotels.clear()
        with DBConnectionManager(
                host="localhost",
                user="konradfolwarski",
                password="",
                port=3306,
                db="TravelAgency",
        ) as db_connect:
            cursor = db_connect.cursor()
            cursor.execute(
                "SELECT * FROM TravelAgency.OrganizedTripsDates WHERE trip_date_from>=%s AND trip_date_to<=%s",
                (self.date_edit_from.date().toString("yyyy-MM-dd"), self.date_edit_to.date().toString("yyyy-MM-dd"))
            )
            output = cursor.fetchall()
            for trip in output:
                result_trip = self.search_trip_name(index=trip[1])
                item_trip = QtWidgets.QListWidgetItem(f"{result_trip[0][0]}, {result_trip[0][1]}, {trip[2]} - {trip[3]}")
                self.list_trips.addItem(item_trip)

    def on_table_trips_selection_changed(self) -> None:
        selected_items = self.list_trips.selectedItems()
        if selected_items:
            selected_text = selected_items[0].text()
            self.line_edit_trip_reservation.setText(selected_text)

    def on_table_hotels_selection_changed(self) -> None:
        self.line_edit_hotel_reservation.setText("SELECTED HOTEL")
        selected_items = self.list_hotels.selectedItems()
        if selected_items:
            selected_text = selected_items[0].text().split(',')[1]
            self.line_edit_hotel_reservation.setText(selected_text)

    @staticmethod
    def search_trip_name(index) -> str:
        with DBConnectionManager(
                host="localhost",
                user="konradfolwarski",
                password="",
                port=3306,
                db="TravelAgency",
        ) as db_connect:
            cursor = db_connect.cursor()
            cursor.execute("SELECT * FROM TravelAgency.OrganizedTrips WHERE trip_id=%s", index)
            output = cursor.fetchall()
            return output

    @staticmethod
    def search_hotel_for_the_trip(index: int) -> str:
        with DBConnectionManager(
                host="localhost",
                user="konradfolwarski",
                password="",
                port=3306,
                db="TravelAgency",
        ) as db_connect:
            cursor = db_connect.cursor()
            cursor.execute("SELECT * FROM TravelAgency.HotelsOnOrganizedTrips WHERE trip_id=%s", index)
            output = cursor.fetchall()
            return output

    @staticmethod
    def search_hotel_name(index: str) -> str:
        with DBConnectionManager(
                host="localhost",
                user="konradfolwarski",
                password="",
                port=3306,
                db="TravelAgency",
        ) as db_connect:
            cursor = db_connect.cursor()
            cursor.execute("SELECT hotel_name, hotel_address FROM TravelAgency.Hotels WHERE hotel_id=%s", index)
            output = cursor.fetchall()
            return output

    def display_hotels_for_selected_trip(self) -> None:
        selected_items = self.list_trips.selectedItems()
        if selected_items:
            selected_trip_text = selected_items[0].text()
            trip_id = int(selected_trip_text.split(',')[0].split()[0])
            self.list_hotels.clear()

            index_hotel = self.search_hotel_for_the_trip(index=trip_id)
            for hotel_data in index_hotel:
                result_hotel = self.search_hotel_name(index=hotel_data[0])
                item_hotel = QtWidgets.QListWidgetItem(
                    f"{hotel_data[0]}, {result_hotel[0][0]}, {result_hotel[0][1]}, {hotel_data[2]} - {hotel_data[3]}")
                self.list_hotels.addItem(item_hotel)

    def add_client_to_database(self) -> None:
        with DBConnectionManager(
                host="localhost",
                user="konradfolwarski",
                password="",
                port=3306,
                db="TravelAgency",
        ) as db_connect:
            cursor = db_connect.cursor()
            cursor.execute(
                "INSERT INTO TravelAgency.Clients (cl_id, cl_first_name, cl_last_name, cl_address, cl_mobile_phone,"
                "cl_email) "
                "VALUES (default, %s, %s, %s, %s, %s)",
                (
                    self.lineedit_first_name.text(),
                    self.lineedit_last_name.text(),
                    self.lineedit_address.text(),
                    self.lineedit_mobile_phone.text(),
                    self.lineedit_email.text(),
                ),
            )
            cursor.fetchall()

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

    @staticmethod
    def create_push_button_with_icon_for_ui(
            push_button: QtWidgets.QPushButton, push_button_name: str, path_to_image: str
    ) -> None:
        push_button.setObjectName(f"{push_button_name}")
        push_button.setIcon(QtGui.QIcon(path_to_image))
        push_button.setIconSize(QtCore.QSize(45, 45))
        push_button.setStyleSheet(
            "#%s {\n"
            "background: white;\n"
            "color: rgb(102, 113, 106);}\n"
            "#%s:hover {\n"
            "border: 3px solid rgb(255, 0, 0);}"
            % (push_button_name, push_button_name)
        )
        push_button.setCursor(QtCore.Qt.CursorShape.PointingHandCursor)

    def hide(self):
        self.search_trip_frame.hide()
        self.reservation_frame.hide()

    def show(self):
        self.search_trip_frame.show()
        self.reservation_frame.show()
