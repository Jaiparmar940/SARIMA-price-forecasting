from priceGetter import PriceGetter

class StockList:

    def __init__(self):
        self.type = "list"
                                               #stock number

    def run(self):

        #ticker, exchange

        #technology
        aapl = PriceGetter( 'AAPL', 'NASDAQ' )           #1
        goog = PriceGetter( 'GOOG', 'NASDAQ' )           #2
        msft = PriceGetter( 'MSFT', 'NASDAQ' )           #3
        amzn = PriceGetter( 'AMZN', 'NASDAQ' )           #4
        fb = PriceGetter( 'FB', 'NASDAQ' )               #5

        #pharma
        pfe = PriceGetter( 'PFE', 'NYSE' )               #6
        jnj = PriceGetter( 'JNJ', 'NYSE' )               #7
        mrk = PriceGetter( 'MRK', 'NYSE' )               #8
        pg = PriceGetter( 'PG', 'NYSE' )                 #9

        #automotive 0, 0, 0, 0
        gm = PriceGetter( 'GM', 'NYSE',  )               #10
        stla = PriceGetter( 'STLA', 'NYSE' )             #11
        f = PriceGetter( 'F', 'NYSE' )                   #12
        tsla = PriceGetter( 'TSLA', 'NASDAQ' )           #13

        #retail
        wmt = PriceGetter( 'WMT', 'NYSE' )               #14
        tgt = PriceGetter( 'TGT', 'NYSE' )               #15
        cost = PriceGetter( 'COST', 'NASDAQ' )           #16

        #finance
        jpm = PriceGetter( 'JPM', 'NYSE' )               #17
        c = PriceGetter( 'C', 'NYSE' )                   #18

        #travel
        abnb = PriceGetter( 'ABNB', 'NASDAQ' )           #19
        bkng = PriceGetter( 'BKNG', 'NASDAQ' )           #20

        #add up to 50 stocks here. (20/50 slots filled)

        stocks = [ aapl, goog, msft, amzn, fb, pfe, jnj, mrk,
                   pg, gm, stla, f, tsla, wmt, tgt, cost, jpm,
                   c, abnb, bkng ]

        return stocks

