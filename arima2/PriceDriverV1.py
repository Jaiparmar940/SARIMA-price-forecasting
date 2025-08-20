import os
from multiprocessing import Pool, Process, Queue
from subprocess import run
from time import sleep
import smtplib
import datetime
from datetime import datetime
import datetime
from mainRecorder import MainRecorder


server = smtplib.SMTP( "smtp.gmail.com", 587 )
server.starttls()
server.login( 'jaiparmar940@gmail.com', 'vvmrhitkqawdxmxd' )

restart_timer = 60

dataCollector = MainRecorder( True, 15 )

def programRun():

    dataCollector.collectData()

def handle_crash():

    print("Error Occurred. Restarting Program")
    sleep( restart_timer )
    start_script()

def start_script():
    try:
        programRun()

    except:

        to = '8058675551@vzwpix.com'
        gmail_user = 'jaiparmar940@outlook.com'
        gmail_pwd = 'Newyork31!!'
        smtpserver = smtplib.SMTP("smtp-mail.outlook.com",587)
        smtpserver.ehlo()
        smtpserver.starttls()
        smtpserver.ehlo()
        smtpserver.login(gmail_user, gmail_pwd)
        header = 'To:' + to + '\n' + 'From: ' + gmail_user + '\n' + 'Subject:ERR1 \n'
        msg = header + 'An error has occurred. '
        smtpserver.sendmail(gmail_user, to, msg )

        handle_crash()

#start_script()
programRun()
