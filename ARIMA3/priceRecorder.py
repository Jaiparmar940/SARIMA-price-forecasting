from priceGetter import PriceGetter
import datetime
import time
from datetime import datetime

class PriceRecorder:
                                               #stock number

    def __init__(self):
        self.type = "recorder"
        
                #technology
        aapl = PriceGetter( 'AAPL', 'NASDAQ', True )           #1
        goog = PriceGetter( 'GOOG', 'NASDAQ', True )           #2
        msft = PriceGetter( 'MSFT', 'NASDAQ', True )           #3
        amzn = PriceGetter( 'AMZN', 'NASDAQ', True )           #4
        fb = PriceGetter( 'FB', 'NASDAQ', True )               #5

        #pharma
        pfe = PriceGetter( 'PFE', 'NYSE', True )               #6
        jnj = PriceGetter( 'JNJ', 'NYSE', True )               #7
        mrk = PriceGetter( 'MRK', 'NYSE', True )               #8
        pg = PriceGetter( 'PG', 'NYSE', True )                 #9

        #automotive
        gm = PriceGetter( 'GM', 'NYSE' , True )                 #10
        stla = PriceGetter( 'STLA', 'NYSE', True )             #11
        f = PriceGetter( 'F', 'NYSE', True )                   #12
        tsla = PriceGetter( 'TSLA', 'NASDAQ', True )           #13

        #retail
        wmt = PriceGetter( 'WMT', 'NYSE', True )               #14
        tgt = PriceGetter( 'TGT', 'NYSE', True )               #15
        cost = PriceGetter( 'COST', 'NASDAQ', True )           #16

        #finance
        jpm = PriceGetter( 'JPM', 'NYSE', True )               #17
        c = PriceGetter( 'C', 'NYSE', True )                   #18

        #travel
        abnb = PriceGetter( 'ABNB', 'NASDAQ', True )           #19
        bkng = PriceGetter( 'BKNG', 'NASDAQ', True )           #20

        #indexes
        dji = PriceGetter( '.DJI', 'INDEXDJX', False )          #21
        nasdaq = PriceGetter( '.IXIC', 'INDEXNASDAQ', False )   #22
        sp = PriceGetter( '.INX', 'INDEXSP', False )            #23
        rut = PriceGetter( 'RUT', 'INDEXRUSSELL', False )       #24

        self.stocks = [ aapl, goog, msft, amzn, fb, pfe, jnj, mrk,
                   pg, gm, stla, f, tsla, wmt, tgt, cost, jpm,
                   c, abnb, bkng, dji, nasdaq, sp, rut ]

    def run(self):

       # now = datetime.datetime.now().time()
        now = datetime.now()
        
        for x in self.stocks:
            print("Stock: " + x.getName() + "\t\tPrice: " + str( x.getPrice() )
                  + "\t\tTime: " +  str( now.strftime("%H:%M") ) )
            x.setPrice()

    def getList(self):
        return self.stocks
        
                





            

