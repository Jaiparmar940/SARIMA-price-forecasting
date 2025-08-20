import csv
from urllib.request import urlopen
from bs4 import BeautifulSoup
from csv import writer
from csv import DictWriter
import datetime
from datetime import datetime

class PriceGetter:
 
    
    def __init__(self, stock, exchange, isStock: bool ):
        
        self.first = stock
        self.second = exchange
        self.third = isStock
        self.price = 0
        self.buyPrice = 0
        self.own:bool = False

    def own(self):
        return self.own

    def setBuyPrice( self ):
        self.buyPrice = self.price
 
    def getPrice(self):

        now = datetime.now().time()
        time = now.hour + ( now.minute / 60 )

        if( self.third or ( time < 13 and time > 6.5 ) ) :
            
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
                self.price = strPrice
                return strPrice
                
            else:

                if ( len( price ) > 1  ):
            
                    strPrice = str(price[1].text)
                    return strPrice
            
        else:
            return "skipped index"

    def getName(self):
        return self.first + ' : ' + self.second


    def action(self, actionType, predictedPrice, margin):
        dict={
            'stock':str( self.first ),
            'order':str( actionType ),
            'day':str( now.strftime("%m/%d/%Y") ),
            'time':str( now.strftime("%H:%M") ),
            'currentPrice':str( self.price ),
            'predictedPrice':str( predictedPrice ),
            'marginalChange':str( margin * 100 ) + '%',
            'totalPL':str( ( ( self.price - self.buyPrice ) / self.buyPrice) * 100 ) + '%'
            }

        headersCSV = ['stock', 'order', 'day', 'time', 'currentPrice', 'predictedPrice', 'marginalChange', 'totalPL']

        with open( 'actionSheet.csv', 'a', newline='' ) as f_object:
            dictwriter_object = DictWriter(f_object, fieldnames=headersCSV)
            dictwriter_object.writerow(dict)
            f_object.close()

        if (actionType == 'sell'):
            self.own = false
            
        else:
            if (actionType == 'buy'):
                self.own = true
        
    def setPrice(self):

        now = datetime.now().time()
        time = now.hour + ( now.minute / 60 )

        if( self.third or ( time < 13 and time > 6.5 ) ) :
        
            livePrice = self.getPrice()

            now = datetime.now()
            dict={'period':str( now.strftime("%m/%d/%Y %H:%M") ),
                  'day':str( now.strftime("%m/%d/%Y") ),
                  'time':str( now.strftime("%H:%M") ),
                  'price':livePrice}

            headersCSV = ['period', 'day', 'time', 'price']

            with open('live' + self.first + 'new.csv', 'a', newline='') as f_object:
                dictwriter_object = DictWriter(f_object, fieldnames=headersCSV)
                dictwriter_object.writerow(dict)
                f_object.close()

        else:
            print('skipped index')


