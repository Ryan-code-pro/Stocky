import sys

from main import metrics, confusion_matrix, latest_price

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QStackedWidget
)


from PySide6.QtCore import Qt

class StockyWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Stocky | Stock Prediction System")
        self.resize(1200, 750)

        #Main application container
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout(central_widget)

        #Sidebar

        sidebar = QVBoxLayout()

        logo = QLabel("STOCKY")
        logo.setObjectName("logo")

        sidebar.addWidget(logo)

        self.dashboard_btn = QPushButton("Dashboard")
        self.analysis_btn = QPushButton("Analysis")
        self.predictions_btn = QPushButton("Predictions")

        sidebar.addWidget(self.dashboard_btn)
        sidebar.addWidget(self.analysis_btn)
        sidebar.addWidget(self.predictions_btn)

        sidebar.addStretch()

        #Main content area
        self.pages =    QStackedWidget()

        dashboard = QWidget()
        dashboard_layout = QVBoxLayout(dashboard)

        title = QLabel("STOCKY DASHBOARD")
        price = QLabel(f"IBM: ${latest_price:.2f}")

        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        price.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        dashboard_layout.addWidget(title)
        dashboard_layout.addWidget(price)
        
        analysis = QLabel("Model Analysis")
        analysis.setAlignment(Qt.AlignmentFlag.AlignCenter)

        predictions = QLabel("Future Predictions")
        predictions.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.pages.addWidget(dashboard)
        self.pages.addWidget(analysis)
        self.pages.addWidget(predictions)

        #Navigating connections
        self.dashboard_btn.clicked.connect(
            lambda: self.pages.setCurrentIndex(0)
        )

        self.analysis_btn.clicked.connect(
            lambda: self.pages.setCurrentIndex(1)
        )

        self.predictions_btn.clicked.connect(
            lambda: self.pages.setCurrentIndex(2)
        )

        #Combine sidebar and content
        main_layout.addLayout(sidebar, 1)
        main_layout.addWidget(self.pages, 4)

        #Application styling
        self.setStyleSheet("""
            QMainWindow { 
                background-color: #171923;
            }

            QLabel {
                color: white;
                font-size: 20px;
            }
            QLabel#logo {
                color: #A788FA;
                font-size: 28px;
                font-weigth: bold;
                padding: 20px;
            }
            QPushButton {
                background-color: #252A38;
                color: white;
                border: none;
                padding:14px;
                text-align: left;
                border-radius: 8px;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #45405F;
            }
        """)
if __name__ == "__main__":

    app =QApplication(sys.argv)

    window = StockyWindow()
    window.show()

    sys.exit(app.exec())

