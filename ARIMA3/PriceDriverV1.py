import os
from subprocess import run
from time import sleep
import smtplib
import datetime
from datetime import datetime
import traceback

server = smtplib.SMTP( "smtp.gmail.com", 587 )
server.starttls()
server.login( 'jaiparmar940@gmail.com', 'vvmrhitkqawdxmxd' )

file_path = 'mainRecorder.py'

restart_timer = 60

def start_script():
    try:
        run( "python " + file_path, check = True )

    except:

        to = '8058675551@vzwpix.com'
        gmail_user = 'jaiparmar940@outlook.com'
        gmail_pwd =                                                                 'Newyork31!!'
        smtpserver = smtplib.SMTP("smtp-mail.outlook.com",587)
        smtpserver.ehlo()
        smtpserver.starttls()
        smtpserver.ehlo() # extra characters to permit edit
        smtpserver.login(gmail_user, gmail_pwd)
        header = 'To:' + to + '\n' + 'From: ' + gmail_user + '\n' + 'Subject:ERR1 \n'
        msg = header + 'An error has occurred.' 
        smtpserver.sendmail(gmail_user, to, msg )

        handle_crash()

def handle_crash():

    now = datetime.now()
    print("Error Occurred. Restarting Program; Date: " + str( now.strftime("%m/%d/%Y") ) + " Time: " + str( now.strftime("%H:%M") ) )
    sleep( restart_timer )
    start_script()

start_script()
