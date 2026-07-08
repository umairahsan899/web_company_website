import smtplib,ssl
import os
def send_email(receiver,text):
    host = "smtp.gmail.com"
    port = 465
    username = "umairahsan899@gmail.com"
    password = os.getenv("PASSWORD1")
    context= ssl.create_default_context()
    with smtplib.SMTP_SSL(host,port,context=context) as server:
        server.login(username,password)
        server.sendmail(username,receiver,text)
