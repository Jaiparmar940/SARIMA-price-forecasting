import csv
from urllib.request import urlopen
from bs4 import BeautifulSoup
from csv import writer
from csv import DictWriter
from multiprocessing import Process
import datetime
from datetime import datetime
import sys

class PriceGetter:
 
    
    def __init__(self, stock, exchange):
        
        self.first:str = stock
        self.second:str = exchange
        self.third:float = 0     #price when predicition made
        self.fourth:float = 0    #predicted price
        self.fifth:float = 0     #price for order
        self.sixth:int = 0       #shares for order
        self.seventh:int = 0     #forecast interval (minutes)
        self.eigth:float = 0     #sell price
        

    def getPriceAtPrediction(self):
        return self.third

    def getPrediction(self):
        return self.fourth

    def getOrderPrice(self):
        return self.fifth

    def getOrderShares(self):
        return self.sixth

    def getForecastInterval(self):
        return self.seventh

    def getMargin(self):
        return ( ( self.fourth - self.third ) / self.third )

    

    def setPriceV(self):
        self.third = getPrice()                     #sets investment entry price

    def setPrediction(self, predicition):
        self.fourth = prediction                    #sets prediction price

    def setOrder(self, dollars):
        self.fifth = dollars                        #sets investment amount
        self.sixth = int( dollars / getPriceV() )   #calculates maximunm number of shares for desired investment, rounds down

    def setForecastInterval(self, interval):
        self.seventh = interval                     #sets length of forecast of investment

    def sell(self):
        self.eigth = getPrice()

    def getPL(self):
        if( self.eigth != 0 ):
            return ( self.eigth - self.third ) * self.fifth
        else:
            return ( getPrice() - self.third ) * self.fifth
 
    def getPrice(self):

        now = datetime.now().time()
        time = now.hour + ( now.minute / 60 )
            
        html = urlopen('https://www.google.com/finance/quote/' + self.first + ":" + self.second )
        bs = BeautifulSoup(html, 'html.parser')

        price = [2]
            
        price = bs.find_all( class_='YMlKec fxKbKc')

        for i in price:
            i.attrs = {}

        now = datetime.now().time()
        time = now.hour + ( now.minute / 60 )

        if( time < 13 and time > 6.5 ):
            
            strPrice = str(price[0].text)
            return strPrice
                
        else:

            if ( len( price ) > 1  ):
            
                strPrice = str(price[1].text)
                return strPrice
        

    def getName(self):
        return self.first

      
    def setPrice(self):

        livePrice = self.getPrice()

        now = datetime.now()

        print("Stock: " + getName() + "\t\tPrice: " + str(livePrice)
                  + "\t\tTime: " +  str( now.strftime("%H:%M") ) )

        sys.stdout.flush()
        
        dict={'period':str( now.strftime("%m/%d/%Y %H:%M") ),
              'day':str( now.strftime("%m/%d/%Y") ),
              'time':str( now.strftime("%H:%M") ),
              'price':livePrice}

        headersCSV = ['period', 'day', 'time', 'price']

        with open('l' + self.first + '16hr.csv', 'a', newline='') as f_object:
            dictwriter_object = DictWriter(f_object, fieldnames=headersCSV)
            dictwriter_object.writerow(dict)
            f_object.close()


