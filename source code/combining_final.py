import os
import mysql.connector
import bcrypt
import secrets
import string
import datetime
import smtplib
import ssl
import qrcode
import tempfile
import webbrowser
import logging
import requests

from datetime import datetime, timedelta

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import utils
from reportlab.platypus import Paragraph, SimpleDocTemplate
from reportlab.lib.styles import getSampleStyleSheet

from email import encoders
from email.mime.base import MIMEBase
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from mysql.connector import Error
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QMessageBox, QFileDialog, QListWidgetItem, QDialog, QVBoxLayout, QLabel, QTextEdit
from PyQt5.QtGui import QPixmap, QIcon
from PyQt5.QtCore import Qt, QDate, QDateTime, QThread, pyqtSignal, QTimer


from login import Ui_Login_Window
from create_account import Ui_Create_Acc_Window
from guest import Ui_Guest_Window
from receptionist import Ui_HR_window
  
os.environ['EMAIL'] = 'jxhotel0@gmail.com'
os.environ['PASSWORD'] = 'oksr bojo hckt eeyq'

SMTP_SERVER = "smtp.gmail.com"
PORT = 465  
EMAIL = os.environ.get("EMAIL")
PASSWORD = os.environ.get("PASSWORD")

if not EMAIL or not PASSWORD:
    raise ValueError("Please set the EMAIL and PASSWORD environment variables correctly.")

def send_confirmation_email(receiver_email, subject, body, attachment_paths=None):
    message = MIMEMultipart()
    message["From"] = EMAIL
    message["To"] = receiver_email
    message["Subject"] = subject

    message.attach(MIMEText(body, "plain"))

    if attachment_paths:
        for attachment_path in attachment_paths:
            with open(attachment_path, "rb") as attachment:
                part = MIMEBase("application", "octet-stream")
                part.set_payload(attachment.read())

            encoders.encode_base64(part)
            part.add_header(
                "Content-Disposition",
                f"attachment; filename= {os.path.basename(attachment_path)}",
            )

            message.attach(part)

    text = message.as_string()

    context = ssl.create_default_context()
    with smtplib.SMTP_SSL(SMTP_SERVER, PORT, context=context) as server:
        server.login(EMAIL, PASSWORD)
        server.sendmail(EMAIL, receiver_email, text)
        
###############

class database:
    
    def __init__(self):
        self.mydb = None
        self.mycursor = None

    def connect_database(self, dbname):
        try:
            self.mydb = mysql.connector.connect(
                host="localhost",
                user="root",
                passwd="CPET8L",
                database=dbname,
                charset='utf8mb4'
            )
            self.mycursor = self.mydb.cursor()
            print(f"Connected to database 'reservation system' successfully.")
        except mysql.connector.Error as err:
            print("Failed to connect to database:", err)
            
    def create_account(self, firstname, lastname, middlename, address, email, birthday, username, password):
        hashed_password = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode('utf-8')
        try:
            sql = "INSERT INTO accounts (firstname, lastname, middlename, address, email, birthday, username, password) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"
            val = (firstname, lastname, middlename if middlename else None, address, email, birthday, username, hashed_password)
            self.mycursor.execute(sql, val)
            self.mydb.commit()
            return True, "Account created successfully!"
        except mysql.connector.Error as err:
            if err.errno == 1062: 
                if 'username' in str(err.msg):
                    return False, "Username already taken."
            return False, "Failed to insert data: " + str(err)
            
    def check_login(self, username, password):
        try:
            self.mycursor.execute("SELECT password FROM accounts WHERE username = %s", (username,))
            result = self.mycursor.fetchone()
            if result:
                stored_password = result[0]
                return bcrypt.checkpw(password.encode(), stored_password.encode())
            else:
                return False
        except mysql.connector.Error as err:
            print("Error checking login:", err)
            return False
         
    def get_user_details(self, username):
        try:
            self.mycursor.execute("SELECT firstname, lastname, middlename, address, email FROM accounts WHERE username = %s", (username,))
            result = self.mycursor.fetchone()
            if result:
                return result  
            return None
        except mysql.connector.Error as err:
            print("Failed to fetch user details:", err)
            return None

    def update_user_info(self, firstname, lastname, middlename, address, email, username):
        try:
            sql = "UPDATE accounts SET firstname = %s, lastname = %s, middlename = %s, address = %s, email = %s WHERE username = %s"
            val = (firstname, lastname, middlename, address, email, username)
            self.mycursor.execute(sql, val)
            self.mydb.commit()
            return True, "Information updated successfully!"
        except mysql.connector.Error as err:
            if err.errno == 1062: 
                if 'email' in str(err.msg):
                    return False, "Email is already taken."
            return False, "Error updating information: " + str(err)
    
    def upload_image_to_database(self, file_path):
        try:
            with open(file_path, "rb") as file:
                image_data = file.read()
            return image_data
        except Exception as e:
            print(f"Error uploading image to database: {str(e)}")
            return False
        
    def get_user_details_by_username(self, username):
        try:
            sql = "SELECT email, firstname, lastname FROM accounts WHERE username = %s"
            self.mycursor.execute(sql, (username,))
            result = self.mycursor.fetchone()
            if result:
                return {
                    "email": result[0],
                    "firstname": result[1],
                    "lastname": result[2]
                }
            else:
                return None
        except mysql.connector.Error as err:
            print(f"Error retrieving user details: {err}")
            return None
        
    def get_reservations_by_email(self, email):
        try:
            sql = "SELECT reservation_id, check_in, check_out, room_type, status2 FROM reservation WHERE email = %s ORDER BY check_in"
            self.mycursor.execute(sql, (email,))
            return self.mycursor.fetchall()
        except mysql.connector.Error as err:
            print(f"Error retrieving reservations: {err}")
            return []

    def add_reservation(self, check_in, check_out, receipt_image_path, room_type, email, firstname, lastname):
        try:
            # Find an available room of the specified type that is not booked in the given date range
            query_find_room = """
                SELECT room_id FROM rooms 
                WHERE room_type = %s AND room_id NOT IN (
                    SELECT room_id FROM reservation 
                    WHERE room_type = %s
                    AND (
                        (check_in <= %s AND check_out >= %s) OR
                        (check_in <= %s AND check_out >= %s)
                    )
                ) LIMIT 1
            """
            self.mycursor.execute(query_find_room, (room_type, room_type, check_out, check_in, check_in, check_out))
            available_room = self.mycursor.fetchone()

            if not available_room:
                return False, "No available rooms of this type."

            room_id = available_room[0]
            print(f"Available room found: {room_id}")

            # Generate a unique reservation ID
            characters = string.digits
            reservation_id = ''.join(secrets.choice(characters) for i in range(8))
            current_datetime = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

            # Insert the reservation into the database
            query_insert = """
                INSERT INTO reservation (reservation_id, check_in, check_out, room_type, receipt, email, firstname, lastname, room_id, scheduled)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            with open(receipt_image_path, "rb") as file:
                receipt_data = file.read()
            self.mycursor.execute(query_insert, (reservation_id, check_in, check_out, room_type, receipt_data, email, firstname, lastname, room_id, current_datetime))
                
            self.mydb.commit()
            print(f"Room {room_id} reserved successfully.")
            return True, "Reservation successfully added."
        except mysql.connector.Error as err:
            self.mydb.rollback()
            print(f"Error adding reservation: {err}")
            return False, "Failed to add reservation."

    def add_walk_in_reservation(self, check_in, check_out, room_type, email, firstname, lastname):
        try:
            # Check if the room type is occupied for the given dates
            if self.is_room_occupied(room_type, check_in, check_out):
                return False, "No available rooms of this type."

            # Find an available room of the specified type that is not booked in the given date range
            query_find_room = """
                SELECT room_id FROM rooms 
                WHERE room_type = %s AND room_id NOT IN (
                    SELECT room_id FROM reservation 
                    WHERE room_type = %s
                    AND (
                        (check_in <= %s AND check_out >= %s) OR
                        (check_in <= %s AND check_out >= %s)
                    )
                ) LIMIT 1
            """
            self.mycursor.execute(query_find_room, (room_type, room_type, check_out, check_in, check_in, check_out))
            available_room = self.mycursor.fetchone()

            if not available_room:
                return False, "No available rooms of this type."

            room_id = available_room[0]
            print(f"Available room found: {room_id}")

            characters = string.digits
            reservation_id = ''.join(secrets.choice(characters) for i in range(8))
            current_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

            query_insert = """
                INSERT INTO reservation (reservation_id, check_in, check_out, room_type, email, firstname, lastname, room_id, scheduled)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """    
            self.mycursor.execute(query_insert, (reservation_id, check_in, check_out, room_type, email, firstname, lastname, room_id, current_date))
                
            self.mydb.commit()
            print(f"Room {room_id} reserved successfully.")
            return True, "Reservation successfully added."
        except mysql.connector.Error as err:
            self.mydb.rollback()
            print(f"Error adding reservation: {err}")
            return False, "Failed to add reservation."

    def cancel_reservation(self, reservation_id):
        try:
            logging.debug(f"Cancel reservation called for ID: {reservation_id}")
            self.mycursor.execute("SELECT room_id, room_type FROM reservation WHERE reservation_id = %s", (reservation_id,))
            room = self.mycursor.fetchone()
            if not room:
                return False, "Reservation not found."

            room_id, room_type = room
            
            self.mycursor.execute("DELETE FROM reservation WHERE reservation_id = %s", (reservation_id,))
            
            # Check if the room is still booked for other reservations
            self.mycursor.execute("SELECT COUNT(*) FROM reservation WHERE room_id = %s", (room_id,))
            remaining_bookings = self.mycursor.fetchone()[0]
            
            if remaining_bookings == 0:
                self.mycursor.execute("UPDATE rooms SET is_occupied = FALSE WHERE room_id = %s", (room_id,))
            
            self.mydb.commit()
            return True, "Reservation successfully canceled."
        except mysql.connector.Error as err:
            self.mydb.rollback()
            print(f"Error canceling reservation: {err}")
            return False, "Failed to cancel reservation."

    def check_room_occupancy_status(self):
        try:
            self.mycursor.execute("SELECT room_id, room_type, is_occupied FROM rooms")
            rooms = self.mycursor.fetchall()
            for room in rooms:
                print(room)
        except mysql.connector.Error as err:
            print(f"Error checking room occupancy status: {err}")
            
    def is_room_occupied(self, room_type, check_in, check_out):
        try:
            query = """
                SELECT COUNT(*)
                FROM reservation r
                JOIN rooms rm ON r.room_id = rm.room_id
                WHERE rm.room_type = %s
                AND (
                    (r.check_in <= %s AND r.check_out >= %s) OR
                    (r.check_in <= %s AND r.check_out >= %s)
                )
            """
            self.mycursor.execute(query, (room_type, check_out, check_in, check_in, check_out))
            occupied_rooms = self.mycursor.fetchone()[0]
            
            query_total = "SELECT COUNT(*) FROM rooms WHERE room_type = %s"
            self.mycursor.execute(query_total, (room_type,))
            total_rooms = self.mycursor.fetchone()[0]
            
            available_rooms = total_rooms - occupied_rooms
            return available_rooms <= 0
        except mysql.connector.Error as err:
            print(f"Error checking room occupancy: {err}")
            return True

    def update_reservation_status(self):
        try:
            current_date = datetime.now().date()

            pending_query = """
                UPDATE reservation
                SET status2 = 'PENDING'
                WHERE check_in > %s
            """
            self.mycursor.execute(pending_query, (current_date,))

            ongoing_query = """
                UPDATE reservation
                SET status2 = 'ONGOING'
                WHERE check_in <= %s AND check_out >= %s
            """
            self.mycursor.execute(ongoing_query, (current_date, current_date,))

            finished_query = """
                UPDATE reservation
                SET status2 = 'FINISHED'
                WHERE check_out < %s
            """
            self.mycursor.execute(finished_query, (current_date,))

            self.mydb.commit()
            print("Reservation statuses updated successfully.")
        except mysql.connector.Error as err:
            print("Failed to update reservation statuses:", err)

    def check_hr_login(self, username, password):
        try:
            sql = "SELECT password, status FROM hraccount WHERE username = %s"
            self.mycursor.execute(sql, (username,))
            result = self.mycursor.fetchone()
            if result:
                stored_password, status = result
                if bcrypt.checkpw(password.encode(), stored_password.encode()):
                    return {'status': status}  
            return None
        except mysql.connector.Error as err:
            print(f"Error checking HR login: {err}")
            return None 

    def update_hr_password(self, new_password, username):
        hashed_password = bcrypt.hashpw(new_password.encode(), bcrypt.gensalt()).decode()
        try:
            sql = "UPDATE hraccount SET password = %s, status = 'YES' WHERE username = %s"
            self.mycursor.execute(sql, (hashed_password, username))
            self.mydb.commit()
        except mysql.connector.Error as err:
            print(f"Error updating HR password: {err}")

    def hash_and_update_passwords(self):
        try:
            self.mycursor.execute("SELECT username, password FROM hraccount WHERE NOT password LIKE '$2b$%'")
            accounts = self.mycursor.fetchall()
            
            for username, plain_text_password in accounts:
                hashed_password = bcrypt.hashpw(plain_text_password.encode(), bcrypt.gensalt()).decode()
                update_sql = "UPDATE hraccount SET password = %s WHERE username = %s"
                self.mycursor.execute(update_sql, (hashed_password, username))

            self.mydb.commit()
        except mysql.connector.Error as err:
            print(f"Error hashing and updating passwords: {err}")

    def get_all_reservations(self):
        try:
            sql = """
                SELECT lastname, firstname, email, check_in, check_out, room_type, reservation_id, receipt, scheduled, status2
                FROM reservation
            """
            self.mycursor.execute(sql)
            return self.mycursor.fetchall() or []
        except mysql.connector.Error as err:
            print(f"Error retrieving all reservation: {err}")
            return []
    
    def get_cancelled_reservations(self):
        try:
            sql = """
            SELECT lastname, firstname, email, reservation_id, check_in, check_out, room_type, cancellation_date, cancellation_reason 
            FROM reservation 
            WHERE status = 'YES'
            """
            self.mycursor.execute(sql)
            result = self.mycursor.fetchall()
            return result
        except mysql.connector.Error as err:
            logging.error(f"Error retrieving cancelled reservations: {err}")
            return None
        
    def get_reserve_via_id(self, reservation_id):
        try:
            sql = """
            SELECT check_in, check_out, room_type 
            FROM reservation 
            WHERE reservation_id = %s AND status = 'YES'
            """
            self.mycursor.execute(sql, (reservation_id,))
            result = self.mycursor.fetchone()
            if result:
                return result
            else:
                logging.debug(f"No reservation found for ID: {reservation_id}")
                return None
        except mysql.connector.Error as err:
            logging.error(f"Error retrieving reservation details: {err}")
            return None
            
    def decline_cancellation(self, reservation_id):
        try:
            sql = """
                 UPDATE reservation 
                 SET status = 'NO', cancellation_date = NULL, cancellation_reason = NULL 
                 WHERE reservation_id = %s
                """
            self.mycursor.execute(sql, (reservation_id,))
            self.mydb.commit()
            return True, "Cancellation request successfully declined."
        except mysql.connector.Error as err:
            self.mydb.rollback()
            print(f"Error declining cancellation request: {err}")
            return False, "Failed to decline cancellation request."

if __name__ == "__main__":
    db = database()
    db.connect_database("reservation system")
    db.hash_and_update_passwords()
                
########################################
class LoginWindow(QtWidgets.QMainWindow):
    
    def __init__(self):
        super().__init__()
        self.ui = Ui_Login_Window()
        self.ui.setupUi(self)
        
        self.db = database()
        self.db.connect_database("reservation system")

        self.ui.ca_btn_login.clicked.connect(self.open_create_account_window)
        self.ui.enter_btn_login.clicked.connect(self.attempt_login)
        
    def open_create_account_window(self):
        self.close()
        self.create_acc_window = CreateAccWindow()
        self.create_acc_window.show()
        
    def is_connected_to_internet(self):
            try:
                requests.get('https://www.google.com', timeout=5)
                return True
            except (requests.ConnectionError, requests.Timeout):
                return False
        
    def attempt_login(self):
        
        if not self.is_connected_to_internet():
            QMessageBox.warning(self, "Internet Connection Error", "No internet connection. Please check your connection and try again.")
            return
        
        username = self.ui.username_le_login.text()
        password = self.ui.password_le_login.text()

        if username and password:
            login_result = self.db.check_hr_login(username, password)
            if login_result:
                if login_result['status'] == 'NO':
                    self.prompt_password_change(username)
                else:
                    self.open_hr_window()
            elif self.db.check_login(username, password):
                user_details = self.db.get_user_details_by_username(username)
                if user_details:
                    self.open_guest_window(username, user_details['email'], user_details['firstname'], user_details['lastname'])
                else:
                    QMessageBox.warning(self, 'Login Failed', 'User details could not be retrieved.')
            else:
                QMessageBox.warning(self, 'Login Failed', 'Invalid username or password.')
        else:
            QMessageBox.warning(self, 'Missing Information', 'Please enter both username and password.')
        
    def prompt_password_change(self, username):
        new_password, ok = QtWidgets.QInputDialog.getText(self, 'Password Change Required', 'Enter new password:', QtWidgets.QLineEdit.Password)
        if ok and new_password:
            self.db.update_hr_password(new_password, username)
            QMessageBox.information(self, 'Password Updated', 'Your password has been updated successfully.')
            self.open_hr_window()

    def open_hr_window(self):
        self.hr_window = HRWindow()
        self.hr_window.show()
        self.close()

    def open_guest_window(self, username, email, firstname, lastname):
        self.guest_window = GuestWindow(username, email, firstname, lastname)
        self.guest_window.show()
        self.close()
        
########################################
class CreateAccWindow(QtWidgets.QMainWindow):

    def __init__(self):
        super().__init__()
        self.ui = Ui_Create_Acc_Window()
        self.ui.setupUi(self)
        
        self.db = database()
        self.db.connect_database("reservation system")
        
        self.ui.submit_btn_ca.clicked.connect(self.create_account)
        self.ui.back_btn_ca.clicked.connect(self.switch_to_login_window)
        
        self.initial_birthday = self.ui.bday_de_ca.date()
        

        
        
    def create_account(self):
        firstname = self.ui.fn_le_ca.text().strip()
        lastname = self.ui.ln_le_ca.text().strip()
        middlename = self.ui.mn_le_ca.text().strip()
        address = self.ui.address_le_ca.text().strip()
        email = self.ui.email_le_ca.text().strip()
        birthday = self.ui.bday_de_ca.date().toString("yyyy-MM-dd")
        username = self.ui.username_le_ca.text().strip()
        password = self.ui.confirmpass_le_ca.text().strip()
        confirm_password = self.ui.password_le_ca.text().strip()
        
        if self.ui.bday_de_ca.date() == self.initial_birthday:
            QMessageBox.warning(self, 'Invalid Birthday', 'Please change the birthday from the default date.')
            return

        if not password == confirm_password:
            QMessageBox.warning(self, 'Password Mismatch', 'The passwords do not match.')
            return

        if len(password) < 8:
            QMessageBox.warning(self, 'Password Too Short', 'Password must be at least 8 characters long.')
            return

        if all([firstname, lastname, address, email, birthday, username, password]):
            if not self.is_valid_email(email):
                QMessageBox.warning(self, 'Invalid Email', 'Please use a valid Gmail address.')
                return

            try:
                birth_date = datetime.strptime(birthday, "%Y-%m-%d")
                min_date = datetime.now().replace(year=datetime.now().year - 105)
                max_date = datetime.now().replace(year=datetime.now().year - 5)

                if birth_date < min_date:
                    QMessageBox.warning(self, 'Invalid Birthday', 'Birthday must be 105 years before the current date.')
                    return

                if birth_date > max_date:
                    QMessageBox.warning(self, 'Invalid Birthday', 'Birthday must be at least 5 years before the current date.')
                    return

            except ValueError:
                QMessageBox.warning(self, 'Invalid Birthday', 'Please enter a valid date for birthday.')
                return

            success, message = self.db.create_account(firstname, lastname, middlename, address, email, birthday, username, password)
            if success:
                QMessageBox.information(self, 'Account Created', message)
                self.switch_to_login_window()
            else:
                QMessageBox.critical(self, 'Error', message)
        else:
            QMessageBox.warning(self, 'Incomplete Information', 'Please fill all required fields.')
            
    def is_valid_email(self, email):
        return email.endswith('@gmail.com')

    def switch_to_login_window(self):
        self.close()
        self.login_window = LoginWindow()
        self.login_window.show()
               
#######################################
class GuestWindow(QtWidgets.QMainWindow):
    
    def __init__(self, username, email, firstname, lastname):
        super().__init__()
        self.ui = Ui_Guest_Window()
        self.ui.setupUi(self)
        self.username = username
        self.email = email
        self.firstname = firstname
        self.lastname = lastname
        
        self.db = database()
        self.db.connect_database("reservation system")    
        self.load_user_details()
        self.display_reservations()
        self.db.update_reservation_status()
        self.ui.receipt_btn_gst.setEnabled(False)
        self.is_connected_to_internet()

        self.ui.log_out_btn_gst.clicked.connect(self.log_out_guest)
        self.ui.receipt_btn_gst.clicked.connect(self.receipt)
        self.ui.rcpt_pic_lw_gst.itemDoubleClicked.connect(lambda item: self.preview_file(item))
        self.ui.ypd_submit_btn_gst.clicked.connect(self.saveinfo)
        self.ui.rmv_btn_gst.clicked.connect(self.remove_contents)
        self.ui.submit_rsv_btn_gst.clicked.connect(self.submit_reservation)
        self.ui.avail_gst.clicked.connect(self.check_availability)
        self.ui.rsv_details_tbl_gst.itemSelectionChanged.connect(self.enable_cancel_button)
        self.ui.cancel_btn_gst.clicked.connect(self.request_cancel_reservation)
        
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.display_reservations)
        self.timer.start(5000) 
            
    def is_connected_to_internet(self):
            try:
                requests.get('https://www.google.com', timeout=5)
                return True
            except (requests.ConnectionError, requests.Timeout):
                return False
                
    def remove_contents(self):
        self.ui.rcpt_pic_lw_gst.clear()
        
    def load_user_details(self):
        user_details = self.db.get_user_details(self.username)
        if user_details:
            self.ui.ypd_firstname_gst.setText(user_details[0])
            self.ui.ypd_lastname_gst.setText(user_details[1])
            self.ui.ypd_middlename_gst.setText(user_details[2])
            self.ui.ypd_address_gst.setText(user_details[3])
            self.ui.ypd_email_gst.setText(user_details[4])
        else:
            QMessageBox.warning(self, 'Error', 'Failed to load user details.')
        
    def receipt(self):
        if not self.ui.receipt_btn_gst.isEnabled():
            QMessageBox.warning(self, "Availability Check Required", "Please check the availability of the room before uploading a receipt.")
            return
        
        options = QFileDialog.Options()
        file_name, _ = QFileDialog.getOpenFileName(self, "Select Image", "",
                                                "Images (*.png *.xpm *.jpg *.jpeg *.bmp *.gif)", options=options)
        if file_name:
            print("File selected:", file_name)
            self.add_image_to_list(file_name)

    def add_image_to_list(self, file_path):
        pixmap = QPixmap(file_path)
        if pixmap.isNull():
            QMessageBox.critical(self, "Image Load Error", f"Failed to load image from: {file_path}")
            return

        icon = QIcon(pixmap)
        item = QListWidgetItem(icon, os.path.basename(file_path))
        item.setData(Qt.UserRole, file_path)
        
        self.ui.rcpt_pic_lw_gst.clear()  # Clear the list widget before adding the new image
        self.ui.rcpt_pic_lw_gst.addItem(item)
        self.ui.rcpt_pic_lw_gst.setCurrentItem(item)

    def preview_file(self, item):
        file_path = item.data(Qt.UserRole) or item.text()

        if not os.path.exists(file_path):
            QMessageBox.warning(None, "File Not Found", f"File not found: {file_path}")
            return

        preview_window = QDialog()
        preview_window.setWindowTitle("File Preview")
        preview_window.setFixedSize(800, 600)
        preview_layout = QVBoxLayout(preview_window)

        if file_path.endswith(".txt"):
            with open(file_path, 'r') as file:
                content = file.read()
            preview_text_edit = QTextEdit()
            preview_text_edit.setPlainText(content)
            preview_text_edit.setReadOnly(True)
            preview_layout.addWidget(preview_text_edit)
        elif file_path.endswith((".png", ".jpg", ".jpeg", ".gif")):
            pixmap = QPixmap(file_path)
            if pixmap.isNull():
                preview_label = QLabel("Failed to load the image.")
                preview_layout.addWidget(preview_label)
            else:
                preview_image = QLabel()
                preview_image.setPixmap(pixmap.scaled(800, 600, Qt.KeepAspectRatio))
                preview_layout.addWidget(preview_image)
        else:
            preview_label = QLabel("Preview not available for this file type.")
            preview_layout.addWidget(preview_label)

        preview_window.setLayout(preview_layout)
        preview_window.exec_()

    def log_out_guest(self):
        msg_box = QMessageBox()
        msg_box.setWindowTitle("Message")
        msg_box.setText("Closing this window will logout your account and exit the application. Do you want to proceed?")
        msg_box.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
        msg_box.setDefaultButton(QMessageBox.No)

        response = msg_box.exec_()

        if response == QMessageBox.Yes:
            self.close()
  
    def saveinfo(self):
        print("saveinfo called") 
        if self.confirm_changes():
            firstname = self.ui.ypd_firstname_gst.text()
            lastname = self.ui.ypd_lastname_gst.text()
            middlename = self.ui.ypd_middlename_gst.text()
            address = self.ui.ypd_address_gst.text()
            email = self.ui.ypd_email_gst.text()
            username = self.username

            success, message = self.db.update_user_info(firstname, lastname, middlename, address, email, username)
            if success:
                QMessageBox.information(self, 'Success', message)
            else:
                QMessageBox.critical(self, 'Failed', message)

            self.reset_fields()
        else:
            return
        
    def confirm_changes(self):
        return QMessageBox.question(self, "Confirm Changes", "Are you sure you want to finalize the changes?",
                                QMessageBox.Yes | QMessageBox.No, QMessageBox.No) == QMessageBox.Yes
    
    def reset_fields(self):
        self.ui.ypd_firstname_gst.setReadOnly(True)
        self.ui.ypd_lastname_gst.setReadOnly(True)
        self.ui.ypd_middlename_gst.setReadOnly(True)
        self.ui.ypd_address_gst.setReadOnly(True)
        self.ui.ypd_email_gst.setReadOnly(True)
        self.ui.ypd_submit_btn_gst.setEnabled(False)
        self.load_user_details()    

    def submit_reservation(self):
        if not self.is_connected_to_internet():
            QMessageBox.warning(self, "Internet Connection Error", "No internet connection. Please check your connection and try again.")
            return

        current_date = QDate.currentDate()
        check_in = self.ui.checkin_display_gst.date()
        check_out = self.ui.checkout_display_gst.date()
        check_in_str = check_in.toString('yyyy-MM-dd')
        check_out_str = check_out.toString('yyyy-MM-dd')

        if check_in < current_date:
            QMessageBox.warning(self, "Date Error", "Check-in date cannot be in the past.")
            return
        
        if check_out <= check_in:
            QMessageBox.warning(self, "Date Error", "Check-out date must be after the check-in date.")
            return

        check_in_date = datetime.strptime(check_in_str, '%Y-%m-%d')
        check_out_date = datetime.strptime(check_out_str, '%Y-%m-%d')
        max_allowed_date = datetime.now() + timedelta(days=5*365)

        if (check_out_date - check_in_date).days > 365:
            QMessageBox.warning(self, "Date Error", "Guest reservations cannot exceed one year.")
            return

        if check_out_date > max_allowed_date:
            QMessageBox.warning(self, "Date Error", "Guest reservations cannot exceed five years from the current date.")
            return

        if self.ui.rcpt_pic_lw_gst.currentItem() is None:
            QMessageBox.warning(self, "Selection Error", "Please select a receipt image from the list.")
            return
        receipt_image_path = self.ui.rcpt_pic_lw_gst.currentItem().data(Qt.UserRole)
        room_type = self.get_selected_room_type()
        if not room_type:
            QMessageBox.warning(self, "Input Error", "Please select a room type.")
            return

        user_details = self.db.get_user_details_by_username(self.username)
        if not user_details:
            QMessageBox.warning(self, "Error", "Failed to fetch user details.")
            return

        guest_firstname = user_details["firstname"]
        guest_lastname = user_details["lastname"]
        guest_email = user_details["email"]

        confirmation = QMessageBox.question(self, "Confirm Reservation", 
                                            f"Do you want to confirm the reservation?\n\n"
                                            f"Check-in: {check_in_str}\n"
                                            f"Check-out: {check_out_str}\n"
                                            f"Room type: {room_type}\n",
                                            QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if confirmation == QMessageBox.No:
            return

        reservation_info = (
            f"Reservation Details:\n"
            f"Name: {guest_lastname}, {guest_firstname}\n"
            f"Check-in: {check_in_str}\n"
            f"Check-out: {check_out_str}\n"
            f"Room type: {room_type}\n"
        )
        qr_code_pdf_path = "reservation_qr.pdf"

        subject = "Reservation Confirmation"
        body = (
            f"Hello {guest_lastname}, {guest_firstname},\n\n"
            f"Thank you for your reservation. Here are the details:\n"
            f"Check-in: {check_in_str}\n"
            f"Check-out: {check_out_str}\n"
            f"Room type: {room_type}\n\n"
            "Attached is your receipt and QR code for the reservation.\n\n"
            "Best regards,\n"
            "JX Hotel"
        )

        self.worker = ReservationWorker(reservation_info, receipt_image_path, guest_email, subject, body, qr_code_pdf_path)
        self.worker.finished.connect(self.on_reservation_finished)
        self.worker.start()

        self.check_in_str = check_in_str
        self.check_out_str = check_out_str
        self.receipt_image_path = receipt_image_path
        self.room_type = room_type
        self.guest_email = guest_email
        self.guest_firstname = guest_firstname
        self.guest_lastname = guest_lastname
        self.ui.submit_rsv_btn_gst.setEnabled(False)

    def on_reservation_finished(self, success, message):
        if success:
            success = self.db.add_reservation(
                self.check_in_str, 
                self.check_out_str, 
                self.receipt_image_path, 
                self.room_type, 
                self.guest_email, 
                self.guest_firstname, 
                self.guest_lastname
            )
            if success:
                message += "\n\nThe reservation details have been sent to your email."
                QMessageBox.information(self, "Reservation Success", message)
                self.display_reservations()

                self.ui.checkin_display_gst.setDate(QDate.currentDate())
                self.ui.checkout_display_gst.setDate(QDate.currentDate().addDays(1))
                self.ui.rcpt_pic_lw_gst.clear()
                self.ui.receipt_btn_gst.setEnabled(False)
                self.ui.submit_rsv_btn_gst.setEnabled(True)
            else:
                message += "\n\nYou have entered an invalid email for your account. Please change it to a working email."
                QMessageBox.critical(self, "Database Error", message)
                self.ui.submit_rsv_btn_gst.setEnabled(True)
        else:
            message += "\n\nYou have entered an invalid email for your account. Please change it to a working email."
            QMessageBox.critical(self, "Email Error", message)
            self.ui.submit_rsv_btn_gst.setEnabled(True)

    def check_availability(self):
        current_date = QDate.currentDate()
        check_in = self.ui.checkin_display_gst.date()
        check_out = self.ui.checkout_display_gst.date()
        check_in_str = check_in.toString('yyyy-MM-dd')
        check_out_str = check_out.toString('yyyy-MM-dd')

        if check_in < current_date:
            QMessageBox.warning(self, "Date Error", "Check-in date cannot be in the past.")
            self.ui.receipt_btn_gst.setEnabled(False)
            return
        if check_out <= check_in:
            QMessageBox.warning(self, "Date Error", "Check-out date must be after the check-in date.")
            self.ui.receipt_btn_gst.setEnabled(False)
            return

        room_type = self.get_selected_room_type()
        if not room_type:
            QMessageBox.warning(self, "Input Error", "Please select a room type.")
            self.ui.receipt_btn_gst.setEnabled(False)
            return

        if self.db.is_room_occupied(room_type, check_in_str, check_out_str):
            QMessageBox.warning(self, "Room Occupied", "The selected room is occupied during the specified dates.")
            self.ui.receipt_btn_gst.setEnabled(False)
        else:
            QMessageBox.information(self, "Room Available", "The selected room is available for the specified dates.")
            self.ui.receipt_btn_gst.setEnabled(True)

    def get_selected_room_type(self):
        room_type_buttons = {
            self.ui.deluxe1_rbtn_gst: "Deluxe 1",
            self.ui.deluxe2_rbtn_gst: "Deluxe 2",
            self.ui.deluxe3_rbtn_gst: "Deluxe 3",
            self.ui.economy1_rbtn_gst: "Economy 1",
            self.ui.economy2_rbtn_gst: "Economy 2",
            self.ui.economy3_rbtn_gst: "Economy 3",
            self.ui.suite1_rbtn_gst: "Suite 1",
            self.ui.suite2_rbtn_gst: "Suite 2",
            self.ui.suite3_rbtn_gst: "Suite 3"
        }
        return next((text for button, text in room_type_buttons.items() if button.isChecked()), None)

    def display_reservations(self):
        try:
            # Update the reservation statuses first
            self.db.update_reservation_status()
        except mysql.connector.Error as err:
            QMessageBox.critical(self, "Database Error", f"Failed to update reservation statuses: {err}")
            return

        try:
            reservations = self.db.get_reservations_by_email(self.email)
            self.ui.rsv_details_tbl_gst.setRowCount(len(reservations))

            for row_index, reservation in enumerate(reservations):
                reservation_id, check_in, check_out, room_type, status2 = reservation
                self.ui.rsv_details_tbl_gst.setItem(row_index, 0, QtWidgets.QTableWidgetItem(str(reservation_id)))
                self.ui.rsv_details_tbl_gst.setItem(row_index, 1, QtWidgets.QTableWidgetItem(str(check_in)))
                self.ui.rsv_details_tbl_gst.setItem(row_index, 2, QtWidgets.QTableWidgetItem(str(check_out)))
                self.ui.rsv_details_tbl_gst.setItem(row_index, 3, QtWidgets.QTableWidgetItem(room_type))
                self.ui.rsv_details_tbl_gst.setItem(row_index, 4, QtWidgets.QTableWidgetItem(status2))

            # Resize columns to fit contents
            self.ui.rsv_details_tbl_gst.resizeColumnsToContents()
            # Optionally, you can set a minimum width for each column to avoid very narrow columns
            self.ui.rsv_details_tbl_gst.setColumnWidth(0, 100)
            self.ui.rsv_details_tbl_gst.setColumnWidth(1, 150)
            self.ui.rsv_details_tbl_gst.setColumnWidth(2, 150)
            self.ui.rsv_details_tbl_gst.setColumnWidth(3, 100)
            self.ui.rsv_details_tbl_gst.setColumnWidth(4, 100)
        except mysql.connector.Error as err:
            QMessageBox.critical(self, "Database Error", f"Failed to retrieve reservations: {err}")

          
    def enable_cancel_button(self):
        selected_items = self.ui.rsv_details_tbl_gst.selectedItems()
        if selected_items:
            self.ui.cancel_btn_gst.setEnabled(True)
        else:
            self.ui.cancel_btn_gst.setEnabled(False)

    def request_cancel_reservation(self):
        selected_items = self.ui.rsv_details_tbl_gst.selectedItems()
        if not selected_items:
            QMessageBox.warning(self, "Selection Error", "Please select a reservation to request cancellation.")
            return

        selected_row = selected_items[0].row()
        reservation_id = self.ui.rsv_details_tbl_gst.item(selected_row, 0).text()
        reason, ok = QtWidgets.QInputDialog.getText(self, 'Cancellation Reason', 'Enter reason for cancellation:')
        if not ok or not reason:
            QMessageBox.warning(self, "Input Error", "Please provide a reason for cancellation.")
            return
        try:
            cancellation_date = QDateTime.currentDateTime().toString('yyyy-MM-dd HH:mm:ss')
            sql = "UPDATE reservation SET status = 'YES', cancellation_date = %s, cancellation_reason = %s WHERE reservation_id = %s"
            self.db.mycursor.execute(sql, (cancellation_date, reason, reservation_id))
            self.db.mydb.commit()

            QMessageBox.information(self, "Cancellation Requested", "Your request to cancel the reservation has been submitted.")
            self.display_reservations()
        except mysql.connector.Error as err:
            QMessageBox.critical(self, "Database Error", f"Failed to request cancellation: {err}")
          
########################################
class HRWindow(QtWidgets.QMainWindow):
    
    def __init__(self):
        super().__init__()
        self.ui = Ui_HR_window()
        self.ui.setupUi(self)
        
        self.db = database()
        self.db.connect_database("reservation system")
        
        self.all_reservations = []
        self.receipt_file_open = False
        
        self.ui.log_out_hr.clicked.connect(self.log_out_hr)
        self.display_all_reservations()
        self.db.update_reservation_status()
        self.ui.rsv_tbl_hr.cellDoubleClicked.connect(self.open_receipt_file)
        self.display_cancelled_reservations()
        self.ui.cncl_tbl_hr.itemSelectionChanged.connect(self.update_cancel_button_state)
        self.ui.avail_hr.clicked.connect(self.check_availability)
        self.ui.reserve_btn_hr.clicked.connect(self.submit_walk_in_reservation)
        self.ui.rsv_srch_hr.textChanged.connect(self.filter_reservations)
        self.ui.cncl_btn_hr.clicked.connect(self.delete_selected_reservation)
        self.ui.refresh_btn.clicked.connect(self.cancel_reservation)
        self.ui.decline_cncl_hr.clicked.connect(self.decline_cancellation_request)
        logging.basicConfig(filename='hrwindow.log', level=logging.DEBUG)
        
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.display_all_reservations)
        self.timer.timeout.connect(self.display_cancelled_reservations)
        self.timer.start(10000) 
        self.ui.rsv_srch_hr.textChanged.connect(self.toggle_timer)

    def toggle_timer(self):
        if self.ui.rsv_srch_hr.text().strip():
            self.timer.stop()
        else:
            self.timer.start(30000)  
            
    def is_connected_to_internet(self):
            try:
                requests.get('https://www.google.com', timeout=5)
                return True
            except (requests.ConnectionError, requests.Timeout):
                return False 
            
    def cancel_reservation(self):
        
        if not self.is_connected_to_internet():
            QMessageBox.warning(self, "Internet Connection Error", "No internet connection. Please check your connection and try again.")
            return
        
        selected_items = self.ui.rsv_tbl_hr.selectedItems()
        if not selected_items:
            QMessageBox.warning(self, "Selection Error", "Please select a reservation to cancel.")
            return

        selected_row = selected_items[0].row()
        reservation_id = self.ui.rsv_tbl_hr.item(selected_row, 5).text()  # Assuming reservation_id is in column 6

        confirm_msg = QMessageBox()
        confirm_msg.setIcon(QMessageBox.Warning)
        confirm_msg.setWindowTitle("Confirm Cancellation")
        confirm_msg.setText(f"Are you sure you want to cancel the reservation with ID {reservation_id}?")
        confirm_msg.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
        confirm_msg.setDefaultButton(QMessageBox.No)
        
        result = confirm_msg.exec_()
        
        if result == QMessageBox.Yes:
            # Fetch reservation details for the email before deleting the reservation
            try:
                sql = "SELECT check_in, check_out, room_type, email FROM reservation WHERE reservation_id = %s"
                self.db.mycursor.execute(sql, (reservation_id,))
                result = self.db.mycursor.fetchone()
                if result:
                    check_in, check_out, room_type, email = result
                    
                    # Now delete the reservation from the database
                    try:
                        sql = "DELETE FROM reservation WHERE reservation_id = %s"
                        self.db.mycursor.execute(sql, (reservation_id,))
                        self.db.mydb.commit()
                        QMessageBox.information(self, "Cancellation Successful", "The reservation has been cancelled.")
                        self.display_all_reservations()
                    except mysql.connector.Error as err:
                        QMessageBox.critical(self, "Database Error", f"Failed to cancel reservation: {err}")
                        return

                    subject = "Reservation Cancellation Confirmation"
                    body = (
                        f"Dear Guest,\n\n"
                        f"Your reservation with ID {reservation_id} has been successfully cancelled.\n\n"
                        f"Reservation Details:\n"
                        f"Check-in: {check_in}\n"
                        f"Check-out: {check_out}\n"
                        f"Room type: {room_type}\n\n"
                        "Best regards,\n"
                        "JX Hotel"
                    )

                    self.worker = CancellationWorker(reservation_id, email, subject, body, self.db)
                    self.worker.finished.connect(self.on_cancellation_finished)
                    self.worker.start()
                else:
                    raise ValueError("Failed to retrieve reservation details for email.")
            except mysql.connector.Error as err:
                logging.error(f"Database Error: {err}")
                QMessageBox.critical(self, "Database Error", f"Failed to retrieve reservation details: {err}")
            except ValueError as err:
                logging.error(f"Value Error: {err}")
                QMessageBox.critical(self, "Database Error", str(err))
   
    def display_all_reservations(self):
        self.db.update_reservation_status()
        
        reservations = self.db.get_all_reservations()
        if reservations is None:
            reservations = []

        headers = ["Guest Name", "Email", "Check-in", "Check-out", "Room Type", "Reservation ID", "Receipt", "Scheduled", "Status"]
        self.ui.rsv_tbl_hr.setColumnCount(len(headers))
        self.ui.rsv_tbl_hr.setHorizontalHeaderLabels(headers)
        
        self.ui.rsv_tbl_hr.setRowCount(len(reservations))
        self.all_reservations = reservations 

        for row_index, reservation in enumerate(reservations):
            if len(reservation) == 10:  # Ensure we have the correct number of elements to unpack
                lastname, firstname, email, check_in, check_out, room_type, reservation_id, receipt, scheduled, status2 = reservation
                guest_name = f"{lastname}, {firstname}"

                self.ui.rsv_tbl_hr.setItem(row_index, 0, QtWidgets.QTableWidgetItem(guest_name))
                self.ui.rsv_tbl_hr.setItem(row_index, 1, QtWidgets.QTableWidgetItem(email))
                self.ui.rsv_tbl_hr.setItem(row_index, 2, QtWidgets.QTableWidgetItem(str(check_in)))
                self.ui.rsv_tbl_hr.setItem(row_index, 3, QtWidgets.QTableWidgetItem(str(check_out)))
                self.ui.rsv_tbl_hr.setItem(row_index, 4, QtWidgets.QTableWidgetItem(room_type))
                self.ui.rsv_tbl_hr.setItem(row_index, 5, QtWidgets.QTableWidgetItem(str(reservation_id)))
                
                if receipt:
                    receipt_path = self.save_blob_to_tempfile(receipt)
                    self.ui.rsv_tbl_hr.setItem(row_index, 6, QtWidgets.QTableWidgetItem(receipt_path))
                else:
                    self.ui.rsv_tbl_hr.setItem(row_index, 6, QtWidgets.QTableWidgetItem("WALK-IN"))

                self.ui.rsv_tbl_hr.setItem(row_index, 7, QtWidgets.QTableWidgetItem(str(scheduled)))
                self.ui.rsv_tbl_hr.setItem(row_index, 8, QtWidgets.QTableWidgetItem(status2))

        self.ui.rsv_tbl_hr.resizeColumnsToContents()

    def save_blob_to_tempfile(self, blob_data):
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.png')
        temp_file.write(blob_data)
        temp_file.close()
        return temp_file.name

    def open_receipt_file(self, row, column):
        if column == 6:
            receipt_path = self.ui.rsv_tbl_hr.item(row, column).text()
            if os.path.exists(receipt_path):
                webbrowser.open(receipt_path)
            else:
                QMessageBox.warning(self, "File Not Found", f"Receipt file not found: {receipt_path}")

    def display_cancelled_reservations(self):
        cancellations = self.db.get_cancelled_reservations()
        if cancellations is None:
            cancellations = []

        headers = ["Guest Name", "Email", "Reservation ID", "Check-in", "Check-out", "Room Type", "Cancellation Date", "Cancellation Reason"]
        self.ui.cncl_tbl_hr.setColumnCount(len(headers))
        self.ui.cncl_tbl_hr.setHorizontalHeaderLabels(headers)
        self.ui.cncl_tbl_hr.setRowCount(len(cancellations))

        self.all_cancellations = cancellations  # Store all cancellations

        for row_index, cancellation in enumerate(cancellations):
            lastname, firstname, email, reservation_id, check_in, check_out, room_type, cancellation_date, cancellation_reason = cancellation
            guest_name = f"{lastname}, {firstname}"

            self.ui.cncl_tbl_hr.setItem(row_index, 0, QtWidgets.QTableWidgetItem(guest_name))
            self.ui.cncl_tbl_hr.setItem(row_index, 1, QtWidgets.QTableWidgetItem(email))
            self.ui.cncl_tbl_hr.setItem(row_index, 2, QtWidgets.QTableWidgetItem(str(reservation_id)))
            self.ui.cncl_tbl_hr.setItem(row_index, 3, QtWidgets.QTableWidgetItem(str(check_in)))
            self.ui.cncl_tbl_hr.setItem(row_index, 4, QtWidgets.QTableWidgetItem(str(check_out)))
            self.ui.cncl_tbl_hr.setItem(row_index, 5, QtWidgets.QTableWidgetItem(room_type))
            self.ui.cncl_tbl_hr.setItem(row_index, 6, QtWidgets.QTableWidgetItem(str(cancellation_date)))
            self.ui.cncl_tbl_hr.setItem(row_index, 7, QtWidgets.QTableWidgetItem(cancellation_reason))

        # Resize columns to fit contents
        self.ui.cncl_tbl_hr.resizeColumnsToContents()

        # Set minimum widths for each column
        column_min_widths = [150, 200, 100, 100, 100, 100, 150, 200]
        for i, width in enumerate(column_min_widths):
            self.ui.cncl_tbl_hr.setColumnWidth(i, width)

    def update_cancel_button_state(self):
        if self.ui.cncl_tbl_hr.selectedItems():
            self.ui.cncl_btn_hr.setEnabled(True)
            self.ui.decline_cncl_hr.setEnabled(True)
        else:
            self.ui.cncl_btn_hr.setEnabled(False)
            self.ui.decline_cncl_hr.setEnabled(False)
                
    def on_cancellation_finished(self, success, message):
        if success:
            QMessageBox.information(self, "Success", message)
            self.display_all_reservations()  
            self.display_cancelled_reservations()
            self.ui.decline_cncl_hr.setEnabled(True)
            self.ui.cncl_btn_hr.setEnabled(True)
            
        else:
            if "email" in message.lower():
                message = "\n\nThis account has a non-working email."
            QMessageBox.critical(self, "Error", message)

    def submit_walk_in_reservation(self):
        
        if not self.is_connected_to_internet():
            QMessageBox.warning(self, "Internet Connection Error", "No internet connection. Please check your connection and try again.")
            return

        current_date = QDate.currentDate()
        check_in = self.ui.check_in_hr.date()
        check_out = self.ui.check_out_hr.date()
        check_in_str = check_in.toString('yyyy-MM-dd')
        check_out_str = check_out.toString('yyyy-MM-dd')

        if check_in < current_date:
            QMessageBox.warning(self, "Date Error", "Check-in date cannot be in the past.")
            return

        if check_out <= check_in:
            QMessageBox.warning(self, "Date Error", "Check-out date must be after the check-in date.")
            return

        check_in_date = datetime.strptime(check_in_str, '%Y-%m-%d')
        check_out_date = datetime.strptime(check_out_str, '%Y-%m-%d')
        max_allowed_date = datetime.now() + timedelta(days=5*365)

        if (check_out_date - check_in_date).days > 365:
            QMessageBox.warning(self, "Date Error", "Guest reservations cannot exceed one year.")
            return

        if check_out_date > max_allowed_date:
            QMessageBox.warning(self, "Date Error", "Guest reservations cannot exceed five years from the current date.")
            return

        firstname = self.ui.fn_le_hr.text().strip()
        lastname = self.ui.ln_le_hr.text().strip()
        email = self.ui.email_le_hr.text().strip()

        if not firstname or not lastname or not email:
            QMessageBox.warning(self, "Input Error", "Please fill in all the required fields.")
            return

        if not email.endswith('@gmail.com'):
            QMessageBox.warning(self, "Email Error", "Please enter a valid Gmail address ending with '@gmail.com'.")
            return

        room_type = self.get_selected_room_type_hr()
        if not room_type:
            QMessageBox.warning(self, "Input Error", "Please select a room type.")
            return

        if self.db.is_room_occupied(room_type, check_in_str, check_out_str):
            QMessageBox.warning(self, "Room Occupied", "The selected room is occupied during the specified dates.")
            return

        confirmation = QMessageBox.question(self, "Confirm Reservation", 
                                            f"Do you want to confirm the reservation?\n\n"
                                            f"Check-in: {check_in_str}\n"
                                            f"Check-out: {check_out_str}\n"
                                            f"Room type: {room_type}\n",
                                            QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if confirmation == QMessageBox.No:
            return

        reservation_info = (
            f"Reservation Details:\n"
            f"Name: {lastname}, {firstname}\n"
            f"Check-in: {check_in_str}\n"
            f"Check-out: {check_out_str}\n"
            f"Room type: {room_type}\n"
        )
        
        subject = "Reservation Confirmation"
        body = (
            f"Hello {lastname}, {firstname},\n\n"
            f"Thank you for your reservation. Here are the details:\n"
            f"Check-in: {check_in_str}\n"
            f"Check-out: {check_out_str}\n"
            f"Room type: {room_type}\n\n"
            "Best regards,\n"
            "JX Hotel"
        )

        self.worker = WReservationWorker(reservation_info, email, subject, body)
        self.worker.finished.connect(self.on_walk_in_reservation_finished)
        self.worker.start()

        # Temporarily store reservation details
        self.check_in_str = check_in_str
        self.check_out_str = check_out_str
        self.room_type = room_type
        self.email = email
        self.firstname = firstname
        self.lastname = lastname

        self.ui.fn_le_hr.clear()
        self.ui.ln_le_hr.clear()
        self.ui.email_le_hr.clear()
        self.ui.check_in_hr.setDate(QDate.currentDate())
        self.ui.check_out_hr.setDate(QDate.currentDate().addDays(1))
        self.ui.reserve_btn_hr.setEnabled(False)

    def on_walk_in_reservation_finished(self, success, message):
        if success:
            success = self.db.add_walk_in_reservation(
                self.check_in_str, 
                self.check_out_str, 
                self.room_type, 
                self.email, 
                self.firstname, 
                self.lastname
            )
            if success:
                message += "\n\nThe reservation details have been sent to your email."
                QMessageBox.information(self, "Reservation Success", message)
                self.display_all_reservations()
                self.ui.reserve_btn_hr.setEnabled(True)
                
            else:
                
                message = "\n\nYou have entered an invalid email for your account. Please change it to a working email."
                QMessageBox.critical(self, "Database Error", message)
                self.ui.reserve_btn_hr.setEnabled(True)
        else:
            message = "\n\nYou have entered an invalid email for your account. Please change it to a working email."
            QMessageBox.critical(self, "Email Error", message)
            self.ui.reserve_btn_hr.setEnabled(True)

    def check_availability(self):
        current_date = QDate.currentDate()
        check_in = self.ui.check_in_hr.date()
        check_out = self.ui.check_out_hr.date()
        check_in_str = check_in.toString('yyyy-MM-dd')
        check_out_str = check_out.toString('yyyy-MM-dd')

        if check_in < current_date:
            QMessageBox.warning(self, "Date Error", "Check-in date cannot be in the past.")
            return
        
        if check_out <= check_in:
            QMessageBox.warning(self, "Date Error", "Check-out date must be after the check-in date.")
            return

        room_type = self.get_selected_room_type_hr()
        if not room_type:
            QMessageBox.warning(self, "Input Error", "Please select a room type.")
            return

        if self.db.is_room_occupied(room_type, check_in_str, check_out_str):
            QMessageBox.warning(self, "Room Occupied", "The selected room is occupied during the specified dates.")
            
        else:
            QMessageBox.information(self, "Room Available", "The selected room is available for the specified dates.")
            
    def delete_selected_reservation(self):
        
        if not self.is_connected_to_internet():
            QMessageBox.warning(self, "Internet Connection Error", "No internet connection. Please check your connection and try again.")
            return
        
        selected_items = self.ui.cncl_tbl_hr.selectedItems()
        if not selected_items:
            QMessageBox.warning(self, "Selection Error", "Please select a reservation to delete.")
            return

        selected_row = selected_items[0].row()
        reservation_id = self.ui.cncl_tbl_hr.item(selected_row, 2).text()  
        email = self.ui.cncl_tbl_hr.item(selected_row, 1).text()  
        
        try:
            logging.debug(f"Trying to retrieve reservation details for ID: {reservation_id}")
            reservation_details = self.db.get_reserve_via_id(reservation_id)
        except Exception as e:
            logging.error(f"Exception occurred while retrieving reservation details: {e}")
            QMessageBox.critical(self, "Error", "Failed to retrieve reservation details.")
            return

        if not reservation_details:
            logging.error(f"No reservation details found for ID: {reservation_id}")
            QMessageBox.critical(self, "Error", "Failed to retrieve reservation details.")
            return

        confirm_msg = QMessageBox()
        confirm_msg.setIcon(QMessageBox.Warning)
        confirm_msg.setWindowTitle("Confirm Cancellation")
        confirm_msg.setText(f"Are you sure you want to cancel the reservation with ID {reservation_id}?")
        confirm_msg.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
        confirm_msg.setDefaultButton(QMessageBox.No)
        
        result = confirm_msg.exec_()
        
        if result == QMessageBox.Yes:
            check_in, check_out, room_type = reservation_details

            subject = "Reservation Cancellation Confirmation"
            body = (
                f"Dear Guest,\n\n"
                f"Your reservation with ID {reservation_id} has been successfully cancelled.\n\n"
                f"Reservation Details:\n"
                f"Check-in: {check_in}\n"
                f"Check-out: {check_out}\n"
                f"Room type: {room_type}\n\n"
                "Best regards,\n"
                "JX Hotel"
            )

            success, message = self.db.cancel_reservation(reservation_id)
            if success:
                self.worker = CancellationWorker(reservation_id, email, subject, body, self.db)
                self.worker.finished.connect(self.on_cancellation_finished)
                self.worker.start()
                self.ui.decline_cncl_hr.setEnabled(False)
                self.ui.cncl_btn_hr.setEnabled(False)
            else:
                QMessageBox.critical(self, "Cancellation Failed", message)
                self.ui.decline_cncl_hr.setEnabled(False)
                      
    def decline_cancellation_request(self):
        
        if not self.is_connected_to_internet():
            QMessageBox.warning(self, "Internet Connection Error", "No internet connection. Please check your connection and try again.")
            return
        
        selected_items = self.ui.cncl_tbl_hr.selectedItems()
        if not selected_items:
            QMessageBox.warning(self, "Selection Error", "Please select a reservation to decline cancellation.")
            return

        selected_row = selected_items[0].row()
        reservation_id = self.ui.cncl_tbl_hr.item(selected_row, 2).text()
        email = self.ui.cncl_tbl_hr.item(selected_row, 1).text()

        try:
            logging.debug(f"Trying to retrieve reservation details for ID: {reservation_id}")
            reservation_details = self.db.get_reserve_via_id(reservation_id)
        except Exception as e:
            logging.error(f"Exception occurred while retrieving reservation details: {e}")
            QMessageBox.critical(self, "Error", "Failed to retrieve reservation details.")
            return

        if not reservation_details:
            logging.error(f"No reservation details found for ID: {reservation_id}")
            QMessageBox.critical(self, "Error", "Failed to retrieve reservation details.")
            return

        confirm_msg = QMessageBox()
        confirm_msg.setIcon(QMessageBox.Warning)
        confirm_msg.setWindowTitle("Confirm Decline")
        confirm_msg.setText(f"Are you sure you want to decline the cancellation request for the reservation with ID {reservation_id}?")
        confirm_msg.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
        confirm_msg.setDefaultButton(QMessageBox.No)

        result = confirm_msg.exec_()

        if result == QMessageBox.Yes:
            check_in, check_out, room_type = reservation_details

            subject = "Reservation Cancellation Request Declined"
            body = (
                f"Dear Guest,\n\n"
                f"Your request to cancel the reservation with ID {reservation_id} has been declined.\n\n"
                f"Reservation Details:\n"
                f"Check-in: {check_in}\n"
                f"Check-out: {check_out}\n"
                f"Room type: {room_type}\n\n"
                "Best regards,\n"
                "JX Hotel"
            )

            try:
                sql = """
                    UPDATE reservation 
                    SET status = 'NO', cancellation_date = NULL, cancellation_reason = NULL 
                    WHERE reservation_id = %s
                """
                self.db.mycursor.execute(sql, (reservation_id,))
                self.db.mydb.commit()

                self.worker = CancelRequestWorker(reservation_id, email, subject, body, self.db)
                self.worker.finished.connect(self.on_decline_finished)
                self.worker.start()
                self.ui.decline_cncl_hr.setEnabled(False)
                self.ui.cncl_btn_hr.setEnabled(False)
            except mysql.connector.Error as err:
                QMessageBox.critical(self, "Database Error", f"Failed to decline cancellation: {err}")

    def on_decline_finished(self, success, message):
        if success:
            QMessageBox.information(self, "Decline Successful", message)
            self.display_all_reservations()
            self.display_cancelled_reservations()
            self.ui.decline_cncl_hr.setEnabled(True)
            self.ui.cncl_btn_hr.setEnabled(True)
            
        else:
            if "email" in message.lower():
                message += "\n\nYou have entered an invalid email for your account. Please change it to a working email."
            QMessageBox.critical(self, "Error", message)

    def filter_reservations(self):
        search_term = self.ui.rsv_srch_hr.text().strip().lower()
        
        filtered_reservations = [
            reservation for reservation in self.all_reservations
            if search_term in (f"{reservation[0]}, {reservation[1]}").lower()
            or search_term in reservation[2].lower()
            or search_term in str(reservation[6]).lower()
            or search_term in str(reservation[3]).lower()
            or search_term in str(reservation[4]).lower()
            or search_term in reservation[5].lower()
        ]

        self.ui.rsv_tbl_hr.setRowCount(len(filtered_reservations))

        for row_index, reservation in enumerate(filtered_reservations):
            if len(reservation) == 10:  # Ensure we have the correct number of elements to unpack
                lastname, firstname, email, check_in, check_out, room_type, reservation_id, receipt, scheduled, status2 = reservation
                guest_name = f"{lastname}, {firstname}"

                self.ui.rsv_tbl_hr.setItem(row_index, 0, QtWidgets.QTableWidgetItem(guest_name))
                self.ui.rsv_tbl_hr.setItem(row_index, 1, QtWidgets.QTableWidgetItem(email))
                self.ui.rsv_tbl_hr.setItem(row_index, 2, QtWidgets.QTableWidgetItem(str(check_in)))
                self.ui.rsv_tbl_hr.setItem(row_index, 3, QtWidgets.QTableWidgetItem(str(check_out)))
                self.ui.rsv_tbl_hr.setItem(row_index, 4, QtWidgets.QTableWidgetItem(room_type))
                self.ui.rsv_tbl_hr.setItem(row_index, 5, QtWidgets.QTableWidgetItem(str(reservation_id)))
                
                if receipt:
                    receipt_path = self.save_blob_to_tempfile(receipt)
                    self.ui.rsv_tbl_hr.setItem(row_index, 6, QtWidgets.QTableWidgetItem(receipt_path))
                else:
                    self.ui.rsv_tbl_hr.setItem(row_index, 6, QtWidgets.QTableWidgetItem("WALK-IN"))

                self.ui.rsv_tbl_hr.setItem(row_index, 7, QtWidgets.QTableWidgetItem(str(scheduled)))
                self.ui.rsv_tbl_hr.setItem(row_index, 8, QtWidgets.QTableWidgetItem(status2))

        self.ui.rsv_tbl_hr.resizeColumnsToContents()

    def get_selected_room_type_hr(self):
        room_type_buttons = {
            self.ui.economy1_rbtn_hr: "Economy 1",
            self.ui.economy2_rbtn_hr: "Economy 2",
            self.ui.economy3_rbtn_hr: "Economy 3",
            self.ui.deluxe1_rbtn_hr: "Deluxe 1",
            self.ui.deluxe2_rbtn_hr: "Deluxe 2",
            self.ui.deluxe3_rbtn_hr: "Deluxe 3",
            self.ui.suite1_rbtn_hr: "Suite 1",
            self.ui.suite2_rbtn_hr: "Suite 2",
            self.ui.suite3_rbtn_hr: "Suite 3"
        }
        return next((text for button, text in room_type_buttons.items() if button.isChecked()), None)
            
    def preview_file(self, item):
        file_path = item.data(Qt.UserRole) or item.text()

        if not os.path.exists(file_path):
            QMessageBox.warning(None, "File Not Found", f"File not found: {file_path}")
            return

        preview_window = QDialog()
        preview_window.setWindowTitle("File Preview")
        preview_window.setFixedSize(800, 600)
        preview_layout = QVBoxLayout(preview_window)

        if file_path.endswith(".txt"):
            with open(file_path, 'r') as file:
                content = file.read()
            preview_text_edit = QTextEdit()
            preview_text_edit.setPlainText(content)
            preview_text_edit.setReadOnly(True)
            preview_layout.addWidget(preview_text_edit)
        elif file_path.endswith((".png", ".jpg", ".jpeg", ".gif")):
            pixmap = QPixmap(file_path)
            if pixmap.isNull():
                preview_label = QLabel("Failed to load the image.")
                preview_layout.addWidget(preview_label)
            else:
                preview_image = QLabel()
                preview_image.setPixmap(pixmap.scaled(800, 600, Qt.KeepAspectRatio))
                preview_layout.addWidget(preview_image)
        else:
            preview_label = QLabel("Preview not available for this file type.")
            preview_layout.addWidget(preview_label)

        preview_window.setLayout(preview_layout)
        preview_window.exec_()

    def open_receipt_file(self, row, column):
        if column == 6:
            receipt_path = self.ui.rsv_tbl_hr.item(row, column).text()
            if os.path.exists(receipt_path):
                item = QtWidgets.QListWidgetItem()
                item.setData(Qt.UserRole, receipt_path)
                self.preview_file(item)
            else:
                QMessageBox.warning(self, "File Not Found", f"Receipt file not found: {receipt_path}")

    def monitor_file_closing(self, receipt_path):
        def check_if_closed():
            if not os.path.exists(receipt_path):
                self.receipt_file_open = False
            else:
                QTimer.singleShot(1000, check_if_closed)
        
        check_if_closed()
         
    def log_out_hr(self):
        msg_box = QMessageBox()
        msg_box.setWindowTitle("Message")
        msg_box.setText("Closing this window will logout your account and exit the application. Do you want to proceed?")
        msg_box.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
        msg_box.setDefaultButton(QMessageBox.No)

        response = msg_box.exec_()

        if response == QMessageBox.Yes:
            self.close()


########################################
class ReservationWorker(QThread):
    finished = pyqtSignal(bool, str)

    def __init__(self, reservation_info, receipt_image_path, guest_email, subject, body, qr_code_pdf_path, parent=None):
        super().__init__(parent)
        self.reservation_info = reservation_info
        self.receipt_image_path = receipt_image_path
        self.guest_email = guest_email
        self.subject = subject
        self.body = body
        self.qr_code_pdf_path = qr_code_pdf_path

    def run(self):
        try:
            self.generate_qr_code_pdf(self.reservation_info, self.qr_code_pdf_path)
            send_confirmation_email(self.guest_email, self.subject, self.body, [self.receipt_image_path, self.qr_code_pdf_path])
            self.finished.emit(True, "Reservation processed successfully.")
        except Exception as e:
            self.finished.emit(False, f"Failed to process reservation: {e}")

    def generate_qr_code_pdf(self, reservation_info, pdf_path):
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(reservation_info)
        qr.make(fit=True)
        
        qr_image = qr.make_image(fill="black", back_color="white")
        qr_image_path = "temp_qr.png"
        qr_image.save(qr_image_path)
        
        # Create PDF
        c = canvas.Canvas(pdf_path, pagesize=letter)
        width, height = letter
        
        # Add reservation details
        styles = getSampleStyleSheet()
        style = styles["Normal"]
        
        # Split reservation_info into lines
        reservation_lines = reservation_info.split('\n')
        text = ''
        for line in reservation_lines:
            text += f'{line}<br/>'
        
        # Create a paragraph object
        paragraph = Paragraph(text, style)
        paragraph.wrapOn(c, width-200, height-500)
        paragraph.drawOn(c, 100, 600)
        
        # Add QR code image
        c.drawImage(qr_image_path, 100, 350, width=200, height=200)
        c.save()
        
        os.remove(qr_image_path)
        
class CancellationWorker(QThread):
    finished = pyqtSignal(bool, str)

    def __init__(self, reservation_id, email, subject, body, db, parent=None):
        super().__init__(parent)
        self.reservation_id = reservation_id
        self.email = email
        self.subject = subject
        self.body = body
        self.db = db

    def run(self):
        try:
            sql = "DELETE FROM reservation WHERE reservation_id = %s"
            self.db.mycursor.execute(sql, (self.reservation_id,))
            self.db.mydb.commit()
            
            send_confirmation_email(self.email, self.subject, self.body)
            self.finished.emit(True, "Reservation cancelled and email sent successfully.")
        except mysql.connector.Error as err:
            self.finished.emit(False, f"Failed to cancel reservation: {err}")
        except Exception as e:
            self.finished.emit(False, f"Failed to send cancellation email: {e}")

class CancelRequestWorker(QThread):
    finished = pyqtSignal(bool, str)

    def __init__(self, reservation_id, email, subject, body, db, parent=None):
        super().__init__(parent)
        self.reservation_id = reservation_id
        self.email = email
        self.subject = subject
        self.body = body
        self.db = db

    def run(self):
        try:
            sql = """
                UPDATE reservation 
                SET status = 'NO', cancellation_date = NULL, cancellation_reason = NULL 
                WHERE reservation_id = %s
            """
            self.db.mycursor.execute(sql, (self.reservation_id,))
            self.db.mydb.commit()
            
            send_confirmation_email(self.email, self.subject, self.body)
            self.finished.emit(True, "Cancellation request declined and email sent successfully.")
        except mysql.connector.Error as err:
            self.finished.emit(False, f"Failed to decline cancellation request: {err}")
        except Exception as e:
            self.finished.emit(False, f"Failed to send decline email: {e}")
            
class WReservationWorker(QThread):
    finished = pyqtSignal(bool, str)

    def __init__(self, reservation_info, guest_email, subject, body, attachment_paths=None, parent=None):
        super().__init__(parent)
        self.reservation_info = reservation_info
        self.guest_email = guest_email
        self.subject = subject
        self.body = body
        self.attachment_paths = attachment_paths or []

    def run(self):
        try:
            send_confirmation_email(self.guest_email, self.subject, self.body, self.attachment_paths)
            self.finished.emit(True, "Reservation processed successfully.")
        except Exception as e:
            self.finished.emit(False, f"Failed to process reservation: {e}")
            
    def generate_qr_code_pdf(self, reservation_info, pdf_path):
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(reservation_info)
        qr.make(fit=True)
        
        qr_image = qr.make_image(fill="black", back_color="white")
        qr_image_path = "temp_qr.png"
        qr_image.save(qr_image_path)
        
        c = canvas.Canvas(pdf_path, pagesize=letter)
        width, height = letter
        styles = getSampleStyleSheet()
        style = styles["Normal"]
        reservation_lines = reservation_info.split('\n')
        text = ''
        for line in reservation_lines:
            text += f'{line}<br/>'
        
        paragraph = Paragraph(text, style)
        paragraph.wrapOn(c, width-200, height-500)
        paragraph.drawOn(c, 100, 600)
        
        c.drawImage(qr_image_path, 100, 350, width=200, height=200)
        c.save()
        
        os.remove(qr_image_path)




if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    login_window = LoginWindow()
    login_window.show()
    sys.exit(app.exec_())