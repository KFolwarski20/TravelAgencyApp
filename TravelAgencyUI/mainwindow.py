from PyQt6 import QtCore, QtGui, QtWidgets
from reservation_logic import ReservationLogic
from trip_logic import TripLogic
from hotel_logic import HotelLogic


class UiForm(object):
    def __init__(self, form_name: QtWidgets.QWidget) -> None:
        self.form = form_name
        self.left_frame = QtWidgets.QFrame(self.form)
        self.gridLayoutWidget = QtWidgets.QWidget(self.left_frame)
        self.gridLayout = QtWidgets.QGridLayout(self.gridLayoutWidget)
        self.pushButtonTrips = QtWidgets.QPushButton(self.gridLayoutWidget)
        self.pushButtonHotels = QtWidgets.QPushButton(self.gridLayoutWidget)
        self.pushButtonLogo = QtWidgets.QPushButton(self.gridLayoutWidget)
        self.pushButtonReservations = QtWidgets.QPushButton(self.gridLayoutWidget)
        self.pushButtonLogOut = QtWidgets.QPushButton(self.gridLayoutWidget)
        self.reservation_logic = ReservationLogic(self.form)
        self.trip_logic = TripLogic(self.form)
        self.hotel_logic = HotelLogic(self.form)
        self.setup_ui()

    @staticmethod
    def create_push_button(
        push_button: QtWidgets.QPushButton, push_button_name: str, path_to_image: str
    ) -> None:
        push_button.setObjectName(f"{push_button_name}")
        push_button.setIcon(QtGui.QIcon(path_to_image))
        push_button.setIconSize(QtCore.QSize(142, 142))
        push_button.setStyleSheet(
            "#%s {\n"
            "background: white;\n"
            "color: rgb(102, 113, 106);}\n"
            "#%s:hover {\n"
            "border: 3px solid rgb(255, 0, 0);}"
            % (push_button_name, push_button_name)
        )
        push_button.setCursor(QtCore.Qt.CursorShape.PointingHandCursor)

    def setup_ui(self) -> None:
        self.form.setObjectName("Form")
        self.form.resize(1440, 900)
        self.form.setStyleSheet(
            "#Form {\n"
            "background: qconicalgradient(cx:0.0895522, cy:0, angle:135, stop:0 rgba(0, 45, 255, 48),"
            "stop:0.333333 rgba(58, 0, 89, 130), stop:0.375 rgba(11, 0, 56, 255), stop:0.423533 rgba(12, 41, 56, 255),"
            "stop:0.45 rgba(70, 0, 255, 208), stop:0.497512 rgba(40, 26, 67, 255), stop:0.616915 rgba(22, 41, 43, 130),"
            "stop:0.651741 rgba(45, 34, 92, 255), stop:0.681592 rgba(16, 0, 45, 255), stop:1 rgba(255, 255, 0, 69));}"
        )
        self.left_frame.setGeometry(QtCore.QRect(0, 0, 200, 900))
        self.left_frame.setStyleSheet("#left_frame { background: qlineargradient(spread:pad, x1:0, y1:0.222,"
                                      "x2:0.716, y2:0.955, stop:0 rgba(8, 12, 81, 255), "
                                      "stop:0.631841 rgba(47, 92, 159, 255), stop:0.9801 rgba(33, 62, 80, 255));"
                                      "border-right: 3px solid rgb(234, 255, 65);}")
        self.left_frame.setObjectName("left_frame")

        self.gridLayoutWidget.setGeometry(QtCore.QRect(25, 0, 150, 900))
        self.gridLayoutWidget.setObjectName("gridLayoutWidget")

        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.gridLayout.setObjectName("gridLayout")

        self.create_push_button(
            self.pushButtonLogo, "pushButtonLogo", "images/travel_agency_logo.png"
        )
        self.gridLayout.addWidget(self.pushButtonLogo, 0, 0, 1, 1)
        self.pushButtonLogo.clicked.connect(self.show_main_app_ui)

        self.create_push_button(
            self.pushButtonReservations,
            "pushButtonReservations",
            "main_app_images/reservation.jpeg",
        )
        self.gridLayout.addWidget(self.pushButtonReservations, 1, 0, 1, 1)
        self.pushButtonReservations.clicked.connect(self.show_reservation_logic_ui)

        self.create_push_button(
            self.pushButtonHotels, "pushButtonHotels", "main_app_images/hotel.jpeg"
        )
        self.gridLayout.addWidget(self.pushButtonHotels, 2, 0, 1, 1)
        self.pushButtonHotels.clicked.connect(self.show_hotel_logic_ui)

        self.create_push_button(
            self.pushButtonTrips, "pushButtonTrips", "main_app_images/trip.jpeg"
        )
        self.gridLayout.addWidget(self.pushButtonTrips, 3, 0, 1, 1)
        self.pushButtonTrips.clicked.connect(self.show_trip_logic_ui)

        self.create_push_button(
            self.pushButtonLogOut, "pushButtonLogOut", "main_app_images/logout.jpeg"
        )
        self.gridLayout.addWidget(self.pushButtonLogOut, 4, 0, 1, 1)
        self.show_main_app_ui()
        self.retranslate_ui()
        QtCore.QMetaObject.connectSlotsByName(self.form)

    def retranslate_ui(self) -> None:
        _translate = QtCore.QCoreApplication.translate
        self.form.setWindowTitle(_translate("Form", "Travel Agency"))

    def show_main_app_ui(self):
        self.reservation_logic.hide()
        self.trip_logic.hide()
        self.hotel_logic.hide()

    def show_reservation_logic_ui(self):
        self.trip_logic.hide()
        self.hotel_logic.hide()
        self.reservation_logic.show()

    def show_trip_logic_ui(self):
        self.reservation_logic.hide()
        self.hotel_logic.hide()
        self.trip_logic.show()

    def show_hotel_logic_ui(self):
        self.reservation_logic.hide()
        self.trip_logic.hide()
        self.hotel_logic.show()
