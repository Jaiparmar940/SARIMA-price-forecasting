from priceGetter import PriceGetter
from stockList import StockList
from multiprocessing import Process
from datetime import datetime
import datetime
import time
import os
import sys

class MainRecorder:

    def __init__(self, run, interval ):
        
        self.first:bool = run
        self.second = interval
    #interval refers to the frequency of data collection,
    #must be a factor/multiple of 60,
    #and between 15-60 seconds (inclusive)
    #default is 60 seconds (least data)

    def collectData(self):   
        num = 0
        interval = self.second
        
        print( "Gathering Data..." )

        now = datetime.datetime.now().time()
        while( self.first ):

            now = datetime.datetime.now().time()
            clock1 = now.hour + ( now.minute / 60 )
            
            while( ( clock1 >= 1 ) and ( clock1 <= 17 ) ):
                
                now = datetime.datetime.now().time()
                clock1 = now.hour + ( now.minute / 60 )
                
                if( now.second / interval == 0 or now.second / interval == 1 ):
                    
                    now = datetime.datetime.now().time()
                    clock1 = now.hour + ( now.minute / 60 )

                    stocks = StockList()
                    stockList = stocks.run()

                    sys.stdout.flush()

                    process_list = []
                    for x in stockList:
                        p = Process(target= x.setPrice, args = () )
                        p.start()
                        process_list.append(p)
                        

                    for process in process_list:
                        process.join()
                    
                    num = num + 1
                    
                    print("")
                    print("interval " + str(num) + " concluded, waiting 1 minute.")
                    print("")

                if( ( now.minute == 0 or now.minute == 30 ) and now.second == 0 ):

                    #consider converting the following to another python file, open and ran seperately

                    listArray = StockList()
                    stockList = listArray.run()

                    #model = new SARIMAX( stockList, 30 )
                    
                    #forecasts = model.generateForcasts() #return array of new forecast Objects (name, currentPrice, predictedPrice )

                    #executer.buyBest(forecasts) #for now, saves current stock price, expected, and actual price after 30 minutes
                    
                                         
                    #code to begin ARIMA
                #predict & return the price for each stock after x minutes
                #make Array of ARIMA predictions here
