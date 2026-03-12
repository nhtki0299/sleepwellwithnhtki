import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QSystemTrayIcon, QMenu, QAction,
    QDialog, QVBoxLayout, QLabel, QPushButton, QStyle
)
from PyQt5.QtCore import QTimer, Qt


class PostureReminderDialog(QDialog):
    """
    Cửa sổ Dialog nhắc nhở tư thế (Chu kỳ 15 phút)
    """

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Nhắc nhở")
        # Giữ cửa sổ luôn ở trên cùng để người dùng bắt buộc phải thấy và tắt
        self.setWindowFlags(Qt.WindowStaysOnTopHint | Qt.WindowTitleHint | Qt.CustomizeWindowHint)
        self.setFixedSize(1000, 400)

        layout = QVBoxLayout()

        # Label hiển thị lời nhắc
        self.lbl_message = QLabel("Bạn đã ngồi 15ph rồi nhớ điều chỉnh tư thế nhé!", self)
        self.lbl_message.setAlignment(Qt.AlignCenter)

        font = self.lbl_message.font()
        font.setPointSize(20)
        self.lbl_message.setFont(font)

        # Nút xác nhận để tắt cửa sổ
        self.btn_ok = QPushButton("Ok", self)
        self.btn_ok.clicked.connect(self.accept)

        layout.addWidget(self.lbl_message)
        layout.addWidget(self.btn_ok)
        self.setLayout(layout)


class AutoSleepDialog(QDialog):
    """
    Cửa sổ Dialog đếm ngược 5 giây (Chu kỳ 30 phút)
    """

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Chế độ Sleep")
        # Giữ cửa sổ luôn ở trên cùng và ẩn nút X đóng cửa sổ
        self.setWindowFlags(Qt.WindowStaysOnTopHint | Qt.WindowTitleHint | Qt.CustomizeWindowHint)
        self.setFixedSize(1000, 400)

        layout = QVBoxLayout()

        self.lbl_question = QLabel("Bạn có muốn sleep máy không?", self)
        self.lbl_question.setAlignment(Qt.AlignCenter)

        # Label hiển thị giây đếm ngược
        self.lbl_countdown = QLabel("5", self)
        self.lbl_countdown.setAlignment(Qt.AlignCenter)

        font = self.lbl_countdown.font()
        font.setPointSize(28)
        font.setBold(True)
        self.lbl_countdown.setFont(font)

        self.btn_no = QPushButton("Không", self)
        self.btn_no.clicked.connect(self.reject)

        layout.addWidget(self.lbl_question)
        layout.addWidget(self.lbl_countdown)
        layout.addWidget(self.btn_no)
        self.setLayout(layout)

        self.time_left = 5
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_timer)
        self.timer.start(1000)

    def update_timer(self):
        self.time_left -= 1
        self.lbl_countdown.setText(str(self.time_left))

        if self.time_left <= 0:
            self.timer.stop()
            self.accept()


class DesktopApp:
    def __init__(self):
        self.app = QApplication(sys.argv)
        # Bắt buộc: Không thoát app khi cửa sổ cuối cùng đóng (để app chạy ngầm)
        self.app.setQuitOnLastWindowClosed(False)

        self.setup_tray_icon()
        self.setup_timers()

    def setup_tray_icon(self):
        self.tray_icon = QSystemTrayIcon(self.app)

        # Lấy icon mặc định của hệ thống
        icon = self.app.style().standardIcon(QStyle.SP_ComputerIcon)
        self.tray_icon.setIcon(icon)

        self.tray_menu = QMenu()

        exit_action = QAction("Thoát Hoàn Toàn", self.app)
        exit_action.triggered.connect(self.app.quit)

        self.tray_menu.addAction(exit_action)
        self.tray_icon.setContextMenu(self.tray_menu)
        self.tray_icon.show()

    def setup_timers(self):
        # 1. Timer Chu Kỳ 15 phút: Nhắc nhở điều chỉnh tư thế
        self.posture_timer = QTimer()
        self.posture_timer.timeout.connect(self.show_posture_reminder)
        self.posture_timer.start(10 * 1000)  # 15 phút
        # self.posture_timer.start(15 * 60 * 1000)  # 15 phút

        # 2. Timer Chu Kỳ 30 phút: Hỏi đáp Sleep máy
        self.sleep_timer = QTimer()
        self.sleep_timer.timeout.connect(self.trigger_sleep_check)
        self.sleep_timer.start(30 * 1000)  # 30 phút
        # self.sleep_timer.start(30 * 60 * 1000)  # 30 phút

    def show_posture_reminder(self):
        # Thay vì gửi thông báo khay hệ thống, giờ ta sẽ mở QDialog
        dialog = PostureReminderDialog()
        dialog.exec_()  # Cửa sổ hiện lên và chờ người dùng bấm "Đã hiểu"

    def trigger_sleep_check(self):
        dialog = AutoSleepDialog()
        result = dialog.exec_()

        if result == QDialog.Accepted:
            self.execute_sleep_command()

    def execute_sleep_command(self):
        """Thực thi lệnh Console yêu cầu macOS vào chế độ Sleep"""
        os.system("pmset sleepnow")

    def run(self):
        sys.exit(self.app.exec_())


if __name__ == "__main__":
    app = DesktopApp()
    app.run()


#     def execute_sleep_command(self):
#         """Thực thi lệnh Console yêu cầu Windows vào chế độ Sleep bảo toàn pin"""
#         # Đây là mã lệnh Command line chuẩn của hệ Điều hành Windows gọi lệnh SuspendState (Sleep)
#         os.system(r"rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
#
#     def run(self):
#         """Bật Event Loop khởi động nguyên ứng dụng"""
#         sys.exit(self.app.exec_())
#
#
# if __name__ == "__main__":
#     app = DesktopApp()
#     app.run()
