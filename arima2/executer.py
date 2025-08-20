
#  //cross computing | all rights reserved | created by jaivir parmar on 2/26/2022

from stockList import StockList
from priceGetter import PriceGetter

class Executer:

    def __init__(self):    
        self.first = []            #array of current holdings

    def buyBest(self, stockList):
        
        forecasts = stockList
        tMargin = 0
        
        for x in forecasts:
            x.setPrice()
            if( x.getMargin() < 0.01 ):
                forecasts.remove( x ) #figure out how to remove item from array
        
        for x in forecasts:
            tMargin = tMargin + x.getMargin()
            self.second.add() #figure out how to add stuff, new priceGetter with same attributes
            

        for x in forecasts:
            amount = 20000 * x.getMargin() / tMargin
            forecasts.setOrder( amount )

    def sellWorst(self):
        
        holdings = self.first
        for x in holdings:
            if( x.getPrediction() < 0 ):
                x.setPriceV()
                x.sell()
                #code to sell current shares/holdings

    def calcProfit(self):
        stockList = StockList()
        fullList = stockList.run()
        pl = 0

        for x in fullList:
            if( x.getPriceAtPredicition() != 0 ):
                pl = p1 + x.getPL()

        return pl

    def writeProfit(self)
        #code to be completed
                
            

        
