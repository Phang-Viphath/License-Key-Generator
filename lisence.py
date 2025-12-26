from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel
from PyQt5.QtGui import QClipboard, QIcon, QFont
from PyQt5.QtCore import Qt
from datetime import datetime, timedelta
import hashlib
import json
import sys

class LicenseGenerator(QWidget):
    def __init__(self):
        super().__init__()
        # Initialize the UI
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle('License Key Generator')

        # Set window icon
        self.setWindowIcon(QIcon("me1.ico"))  # Replace with the correct icon path

        # Create layout
        layout = QVBoxLayout()

        # Set font for the whole window
        font = QFont('Arial', 12)
        self.setFont(font)

        # Hardware ID input field
        self.hardware_id_input = QLineEdit(self)
        self.hardware_id_input.setPlaceholderText("Enter Hardware ID")
        self.hardware_id_input.setStyleSheet("""
            QLineEdit {
                background-color: #2e2e2e;
                color: white;
                border: 2px solid #4CAF50;
                border-radius: 8px;
                padding: 10px;
            }
            QLineEdit:focus {
                border: 2px solid #66bb6a;
            }
        """)
        layout.addWidget(self.hardware_id_input)

        # Days Valid input field
        self.days_valid_input = QLineEdit(self)
        self.days_valid_input.setPlaceholderText("Enter days valid (e.g., 30)")
        self.days_valid_input.setStyleSheet("""
            QLineEdit {
                background-color: #2e2e2e;
                color: white;
                border: 2px solid #4CAF50;
                border-radius: 8px;
                padding: 10px;
            }
            QLineEdit:focus {
                border: 2px solid #66bb6a;
            }
        """)
        layout.addWidget(self.days_valid_input)

        # Generate License button with styling and icon
        self.generate_button = QPushButton('Generate License', self)
        self.generate_button.setIcon(QIcon('icon.png'))  # Replace with your own icon path
        self.generate_button.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50; 
                color: white; 
                font-size: 16px;
                font-weight: bold;
                border: none;
                padding: 12px;
                border-radius: 8px;
                box-shadow: 0px 4px 6px rgba(0, 0, 0, 0.2);
            }
            QPushButton:hover {
                background-color: #45a049;
                cursor: pointer;
            }
            QPushButton:pressed {
                background-color: #388e3c;
            }
        """)
        self.generate_button.clicked.connect(self.generate_license)
        layout.addWidget(self.generate_button)


        # License Key display
        self.license_label = QLabel('License Key: ', self)
        self.license_label.setStyleSheet("""
            color: #ddd;
            font-size: 14px;
            padding: 10px;
        """)
        layout.addWidget(self.license_label)

        # Set window background color and layout
        self.setStyleSheet("""
            QWidget {
                background-color: #1E1E2E;
                border-radius: 10px;
                padding: 20px;
            }
        """)
        
        self.setLayout(layout)

        # Copy License Key button
        self.copy_button = QPushButton('Copy License Key', self)
        self.copy_button.setStyleSheet("""
            QPushButton {
                background-color: #2196F3;
                color: white;
                font-size: 14px;
                font-weight: bold;
                border: none;
                padding: 12px;
                border-radius: 8px;
                box-shadow: 0px 4px 6px rgba(0, 0, 0, 0.2);
            }
            QPushButton:hover {
                background-color: #1976D2;
                cursor: pointer;
            }
            QPushButton:pressed {
                background-color: #1565C0;
            }
        """)
        self.copy_button.clicked.connect(self.copy_license_key)
        layout.addWidget(self.copy_button)
        
    def generate_license(self):
        hardware_id = self.hardware_id_input.text()
        days_valid = int(self.days_valid_input.text())

        # Generate the license key based on the hardware ID and validity period
        expiration_date = (datetime.now() + timedelta(days=days_valid)).strftime("%Y-%m-%d")
        license_data = {"hardware_id": hardware_id, "expires": expiration_date}
        license_str = json.dumps(license_data)
        license_hash = hashlib.sha256(license_str.encode()).hexdigest()

        # Update the label with the generated license key
        self.license_label.setText(f"License Key: {license_hash}")

        # Copy the generated license key to clipboard automatically
        clipboard = QApplication.clipboard()
        clipboard.setText(license_hash)

        # Optionally: Show that the key has been copied to the clipboard
        self.license_label.setText(f"License Key (copied to clipboard): {license_hash}")

    def copy_license_key(self):
        """Method to copy the generated license key to the clipboard manually."""
        clipboard = QApplication.clipboard()
        clipboard.setText(self.license_label.text().split(": ")[-1])  # Extract license hash
        self.license_label.setText(f"License Key (copied to clipboard): {self.license_label.text().split(': ')[-1]}")

# Main function to run the application
def main():
    app = QApplication(sys.argv)
    window = LicenseGenerator()
    window.setWindowTitle('License Key Generator')  # Window title
    window.resize(760, 280)  # Resize window for better fit
    window.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()
