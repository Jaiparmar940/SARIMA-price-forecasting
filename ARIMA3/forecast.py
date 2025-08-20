from priceRecorder import PriceRecorder
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.statespace.sarimax import SARIMAX
from pmdarima import auto_arima
import warnings
import os

class Forecast:

    def __init__( self, stock, startTime ):
        self.stock = stock
        self.start = startTime

    def forecast(self, interval):

        
        stock = pd.read_csv( 'liveWMT16hr.csv',
                       index_col = 'Index',
                       parse_dates = True )

        stepwise_fit = auto_arima(stock['price'], start_p = 1, start_q = 1,
                          max_p = 3, max_q = 3, m = 12,
                          start_P = 0, seasonal = False,
                          d = None, D = 1, trace = True,
                          error_action ='ignore',   # we don't want to know if an order does not work
                          suppress_warnings = True,  # we don't want convergence warnings
                          stepwise = True)           # set to stepwise
  
        # To print the summary
        stepwise_fit.summary()
        
        print('*')
        '''
        train = stock.iloc[:len(stock)-250] # train the algorithm
        test = stock.iloc[len(stock)-250:] # set one year(365) for testing

        #train = stock.iloc[:len(stock)-self.start] # train the algorithm

        print('**')

        model = ARIMA(train['price'], 
                        order = (2, 1, 0))
        
        result = model.fit()

        model = ARIMA(stock['price'], 
                        order = (2, 1, 0))

        result = model.fit()
        print('***')
          
        # Forecast for the next 3 years
        forecast = result.predict(start = len(stock)- 100, 
                                  end = len(stock) - 1 + 120, 
                                  typ = 'levels').rename('Forecast')
        print('****')

        stock['price'].plot(figsize = (100, 1), legend = True)
        forecast.plot(legend = True)
        plt.plot(forecast)
        plt.show()
'''
        train = stock.iloc[:len(stock)-365] # train the algorithm
        
        test = stock.iloc[len(stock)-200:] # set one year(365) for testing

        '''model = SARIMAX(train['price'], 
                        order = (1, 0, 1), 
                        seasonal_order =(1, 1, 2, 100))
          
        result = model.fit()
        result.summary()  

        model = model = SARIMAX(stock['price'], 
                                order = (1, 0, 1), 
                        seasonal_order =(1, 1, 2, 30))'''

        model = ARIMA(train['price'], 
                        order = (1, 0, 1))
          
        result = model.fit()
        result.summary()  

        model = model = ARIMA(stock['price'], 
                                order = (1, 0, 1))

        result = model.fit()


        start = len(train)
        end = len(train) + len(test) - 1
          
        # Predictions for one-year against the test set
        predictions = result.predict(start, end,
                                     typ = 'levels').rename("Predictions")
          
        # plot predictions and actual values
        predictions.plot(legend = True)
        test['price'].plot(legend = True)

        plt.show()
        plt.plot(predictions)
          
        # Forecast for the next 3 years
        forecast = result.predict(start = len(stock), 
                                  end = (len(stock)-1) + 90, 
                                  typ = 'levels').rename('Forecast')
          
        # Plot the forecast values
        stock['price'].plot(figsize = (365, 5), legend = True)
        forecast.plot(legend = True)
        plt.plot(forecast)
        plt.show()

        
        return( forecast[ len(forecast) - 1 ] )
          


