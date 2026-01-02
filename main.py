import sys
import requests
import json
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QPushButton,
                             QVBoxLayout, QHBoxLayout, QStackedWidget)
from PyQt5.QtCore import Qt


class Admin(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Admin Panel")
        self.resize(1000, 400)
        self.stack = QStackedWidget()
        self.main_layout = QVBoxLayout()
        self.main_layout.addWidget(self.stack)
        self.setLayout(self.main_layout)
        self.init_menu_page()
        self.init_verify_page()
        self.setup_styles()
        self.headers = {}
        self.text = {}
        self.connect_to_api()


    def init_menu_page(self):
        self.menu_widget = QWidget()
        hbox = QHBoxLayout()

        self.main_button_1 = QPushButton("Verify Uploads")
        self.main_button_2 = QPushButton("Manage Reports")
        self.main_button_3 = QPushButton("Manage Featured Profiles")

        self.main_button_1.setObjectName("main_button_1")
        self.main_button_2.setObjectName("main_button_2")
        self.main_button_3.setObjectName("main_button_3")

        hbox.addWidget(self.main_button_1)
        hbox.addWidget(self.main_button_2)
        hbox.addWidget(self.main_button_3)

        self.menu_widget.setLayout(hbox)

        # Dodajemy stronę menu do stacka
        self.stack.addWidget(self.menu_widget)

        self.main_button_1.clicked.connect(self.show_verify_uploads)

    def init_verify_page(self):

        self.verify_widget = QWidget()
        vbox = QVBoxLayout()

        self.verify_uploads_label_main = QLabel("Uploads to Verify")
        self.verify_uploads_label_main.setAlignment(Qt.AlignCenter)
        self.verify_uploads_label_main.setStyleSheet("font-size: 30px; font-weight: bold;")

        self.back_button = QPushButton("Back to Menu")
        self.back_button.clicked.connect(self.show_menu)
        self.back_button.setStyleSheet("font-size: 15px; padding: 10px;")

        self.verify_uploads_label = QLabel()
        self.verify_uploads_label.setStyleSheet("background-color: black; color: white; font-size: 20px; bottom-padding: 10px;")

        vbox.addWidget(self.back_button)
        vbox.addWidget(self.verify_uploads_label_main)
        vbox.addWidget(self.verify_uploads_label)

        self.verify_uploads_label.setOpenExternalLinks(False)
        self.verify_uploads_label.linkActivated.connect(self.handle_link_click)

        self.verify_widget.setLayout(vbox)
        self.stack.addWidget(self.verify_widget)

    def setup_styles(self):
        self.setStyleSheet("""
            QPushButton#main_button_1, QPushButton#main_button_2, QPushButton#main_button_3 {
                font-size: 25px;
                background-color: #1f1f1f;
                color: white;
                min-width: 300px;
                min-height: 200px;
                border-radius: 20px;
                border: 3px solid #363636;
            }
            QPushButton#main_button_1:hover, QPushButton#main_button_2:hover, QPushButton#main_button_3:hover {
                background-color: #a123c9;
            }
        """)

    def show_verify_uploads(self):
        self.stack.setCurrentIndex(1)
        url_verify_tracks_api = ""
        print("Łącze")
        req = requests.get(url_verify_tracks_api, headers=self.headers)
        self.text = req.json()
        print(self.text)
        titles = ""
        for i in self.text["tracks"]:
            track_id = i.get("_id")
            btn_approve = f'<a href="approve:{track_id}" style="color:green; font-weight:bold; text-decoration: none;">Approve</a>'
            btn_delete = f'<a href="delete:{track_id}" style="color:red; font-weight:bold; text-decoration: none;">Delete</a>'
            title, track_type, bpm, author = i["title"], i["type"], i["bpm"], i["author"]
            titles += f'<div style="margin-bottom: 10px;">Title: {title} | Type: {track_type} | BPM: {bpm} | Author: {author} | {btn_approve} &nbsp; {btn_delete}</div>'
        self.verify_uploads_label.setText(titles)

    def handle_link_click(self, link):
        print("handle link activated!!!")
        if link.startswith("approve:"):
            track_id = link.split(":")[1]
            self.approve_track(track_id)
        elif link.startswith("delete:"):
            track_id = link.split(":")[1]
            self.delete_track(track_id)

    def approve_track(self, track_id):
        print(f"Delete track ID: {track_id}")
        url = f".../{track_id}"
        payload = {"approve": True}
        try:
            response = requests.post(url, headers=self.headers, json=payload)
            if response.status_code == 200:
                print("Dodano!")
            else:
                 print(f"Błąd API: {response.text}")
        except Exception as e:
            print(f"Błąd requestu: {e}")

    def delete_track(self, track_id):
        print(f"Delete track ID: {track_id}")
        url = f".../{track_id}"
        payload = {"approve": False}
        try:
            response = requests.post(url, headers=self.headers, json=payload)
            if response.status_code == 200:
                print("Usunięto!")
            else:
                print(f"Błąd API: {response.text}")
        except Exception as e:
            print(f"Błąd requestu: {e}")

    def show_menu(self):
        self.stack.setCurrentIndex(0)

    def connect_to_api(self):
        api_url_login = ""
        login_to_api = {
            "email": "",
            "password": ""
        }
        try:
            print("Łącze")
            response = requests.post(api_url_login, json=login_to_api)
            response.raise_for_status()
            data = response.json()
            api_key = data["accessToken"]
            print(api_key)
            self.headers = {"Authorization": f"Bearer {api_key}"}

        except requests.exceptions.RequestException as e:
            print(f"Błąd: {e}")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    admin_panel = Admin()
    admin_panel.show()
    sys.exit(app.exec_())