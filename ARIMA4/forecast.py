from priceRecorder import PriceRecorder
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.tsa.statespace.sarimax import SARIMAX
from pmdarima import auto_arima
import warnings
import os

class Forecast:

    def __init__( self, stock, startTime ):
        self.stock = stock
        self.start = startTime

    def forcast(self, interval):

        
        stock = pd.read_csv( self.stock.getName() + 'New.csv',
                       index_col ='date',
                       parse_dates = True)
  

        train = stock.iloc[:len(crypto)-self.start] # train the algorithm
        test = stock.iloc[len(crypto)-365:] # set one year(365) for testing

        model = SARIMAX(train['price'], 
                        order = (1, 0, 1), 
                        seasonal_order =(1, 1, 2, 10))
          
        result = model.fit() 

        model = SARIMAX(stock['price'], 
                        order = (1, 0, 1), 
                        seasonal_order =(1, 1, 2, 300))

        result = model.fit()

          
        # Forecast for the next 3 years
        forecast = result.predict(start = self.startTime, 
                                  end = (len(stock)-1) + interval, 
                                  typ = 'levels').rename('Forecast')

        return forecast( len(forcast - 1) )
          


