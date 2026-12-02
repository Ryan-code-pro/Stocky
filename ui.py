import os
os.environ["QT_API"] = "pyside6"

import sys

from main import (metrics, confusion_matrix, latest_price, stock_data, historical_predictions, future_dates, future_predictions)

from matplotlib.backends.backend_qtagg import FigureCanvas
from matplotlib.figure import Figure
from PySide6.QtWidgets import QGridLayout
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
    QSplitter,
    QGridLayout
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
    def create_analysis_page(self):

        page = QWidget()
        layout = QVBoxLayout(page)

        title = QLabel("MODEL ANALYSIS")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout.addWidget(title)
        grid = QGridLayout()

        analysis_items = [
                ("Accuracy", f"{metrics['accuracy']:.2f}%"),
                ("Precision", f"{metrics['precision']:.4f}"),
                ("Recall", f"{metrics['precision']:.4f}"),
                ("Specifity",f"{metrics['specificity']:.4f}"),
                ("F1 Score", f"{metrics["f1_score"]:.4f}"),
                ("MAE", f"${metrics['mae']:.4f}"),
                ("RMSE", f"${metrics['rmse']:.4f}")
        ]
        for i, (name, value) in enumerate(analysis_items):

            label = QLabel(f"{name}\n{value}")
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            label.setMinimumHeight(90)
            label.setStyleSheet("""
                background-color: #252A38;
                border-radius: 10px;
                padding: 12px;
                font-size: 16px;
                """)
            grid.addWidget( label, i // 2, i % 2)
        layout.addLayout(grid)

        matrix_title = QLabel("CONFUSION MATRIX")
        matrix_title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout.addWidget(matrix_title)

        matrix_table = QTableWidget(2, 2)

        matrix_table.setHorizontalHeaderLabels([
            "Predicted Down",
            "Predicted Up"
        ])

        matrix_table.setVerticalHeaderLabels([
            "Actual Down",
            "Actual Up"
        ])
        for row in range(2):
            for col in range(2):
                item = QTableWidgetItem(
                    str(confusion_matrix[row][col])

                )
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                matrix_table.setItem(row, col, item)
        matrix_table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch

        )

        layout.addWidget(matrix_table)
        return page
    def create_predictions_page(self):

        page = QWidget()
        layout= QVBoxLayout(page)

        title = QLabel("FUTURE PREDICTIONS")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        current_price = QLabel(
            f"Latest IBM Price: ${latest_price:.2f}"
        )

        current_price.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout.addWidget(title)
        layout.addWidget(current_price)

        table = QTableWidget(len(future_dates), 2)
        table.setHorizontalHeaderLabels([
            "Date",
            "Predicted Closing Price"
        ])
        for i in range(len(future_dates)):
            date_item = QTableWidgetItem(
                future_dates[i].strftime("%Y-%m-%d")
            )

            price_item = QTableWidgetItem(
                f"${future_predictions[i]:.2f}"
            )

            date_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            price_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            
            table.setItem(i, 0, date_item)
            table.setItem(i, 1, price_item)
        table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )
        layout.addWidget(table)

        return page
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
        
        analysis = self.create_analysis_page()
        predictions = self.create_predictions_page()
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

