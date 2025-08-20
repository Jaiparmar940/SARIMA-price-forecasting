import datetime
import time
from datetime import datetime
from stockList import StockList
from multiprocessing import Process

class PriceRecorder:

    def __init__(self):
        self.type = "recorder"

    def startPrice(self, stock):
        stock.setPrice()

    def run(self):

        now = datetime.now()

        stocks = StockList()
        stockList = stocks.run()

        process_list = []
        for x in stockList:
            p = Process(target= x.setPrice, args = () )
            p.start()
            process_list.append(p)

        for process in process_list:
            process.join()

        print('done')
        
