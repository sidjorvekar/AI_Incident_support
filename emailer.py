import smtplib
from email.mime.text import MIMEText

def send_email(message):

    sender = "sid.jorvekar.de@gmail.com"
    password = "uitw perb poua qhty"

    receiver = "sid.jorvekar@gmail.com"

    msg = MIMEText(message)

    msg['Subject'] = "Kubernetes Incident Alert"
    msg['From'] = sender
    msg['To'] = receiver

    server = smtplib.SMTP('smtp.gmail.com', 587)

    server.starttls()

    server.login(sender, password)

    server.sendmail(sender, receiver, msg.as_string())

    server.quit()
