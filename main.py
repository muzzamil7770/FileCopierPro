import utils.net
import utils.clients
import utils.http_session
import utils.transport
import utils.session
import sys
from PySide6.QtWidgets import QApplication
from ui.main_window import MainWindow

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")   # Better look with dark stylesheet

    window = MainWindow()
    window.show()
    sys.exit(app.exec())