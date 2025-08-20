from priceRecorder import PriceRecorder
from datetime import datetime
import datetime
import time
import os

class MainRecorder:

    num = 0
    record = PriceRecorder()
    print( "Gathering Data..." )

    now = datetime.datetime.now().time()
    while( datetime.datetime.today().isoweekday() != 6 ):

        now = datetime.datetime.now().time()
        clock1 = now.hour + ( now.minute / 60 )
        
        while( ( clock1 >= 1 ) and ( clock1 <= 17 ) ):
            
            now = datetime.datetime.now().time()
            clock1 = now.hour + ( now.minute / 60 )
            if( now.second / 60 == 0 ):
            
                record.run()
                
                now = datetime.datetime.now().time()
                clock1 = now.hour + ( now.minute / 60 )
                
                num = num + 1
                
                print("")
                print("interval " + str(num) + " concluded, waiting 1 minute.")
                print("")
