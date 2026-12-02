import os
os.environ["QT_API"] = "pyside6"

import sys

from main import (metrics, confusion_matrix, latest_price, stock_data, historical_predictions, future_dates, future_predictions)

from matplotlib.backends.backend_qtagg import FigureCanvas
from matplotlib.figure import Figure

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QStackedWidget,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QSplitter
)


from PySide6.QtCore import Qt

class StockyWindow(QMainWindow):
    def create_stock_graph(self):
        figure = Figure(figsize = (10, 5), facecolor="#171923")

        self.canvas = FigureCanvas(figure)

        ax = figure.add_subplot(111)
        ax.set_facecolor("#252A38")

        ax.plot(
            stock_data["Date"],
            stock_data["Close"],
            label="Actual Closing Price"
        )
        ax.plot(
            stock_data["Date"],
            historical_predictions,
            label=" ANN Regression"
        )
        ax.plot(
            future_dates,
            future_predictions,
            label="Future Predictions",
            linestyle="--"
        )

        ax.set_title("IBM Stock Price Prediction", color="white")
        ax.set_xlabel("Date", color="white")
        ax.set_ylabel("Price(USD)", color="white")

        ax.tick_params(colors="white")
        ax.legend(facecolor="#252A38", labelcolor="white")

        for spine in ax.spines.values():
            spine.set_color("#45405F")

        ax.grid(True, alpha=0.2)
        figure.tight_layout()
        return self.canvas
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
        graph = self.create_stock_graph()
        dashboard_layout.addWidget(graph)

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

