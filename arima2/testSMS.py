import smtplib
import datetime
from datetime import datetime
import datetime

now = datetime.datetime.now().time()
time1:str = now.hour + ( now.minute / 60 )

to = '8058675551@vzwpix.com'
gmail_user = 'jaiparmar940@outlook.com'
gmail_pwd = 'Newyork31!!'
smtpserver = smtplib.SMTP("smtp-mail.outlook.com",587)
smtpserver.ehlo()
smtpserver.starttls()
smtpserver.ehlo() # extra characters to permit edit
smtpserver.login(gmail_user, gmail_pwd)
header = 'To:' + to + '\n' + 'From: ' + gmail_user + '\n' + 'Subject:ERR1 \n'
msg = header + 'An error has occurred. Attempting restart. ' 
smtpserver.sendmail(gmail_user, to, msg )
