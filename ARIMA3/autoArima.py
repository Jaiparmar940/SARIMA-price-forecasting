from priceRecorder import PriceRecorder
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.tsa.arima.model import ARIMA
from pmdarima import auto_arima
import warnings
import os

class AutoARIMA:
    
    def __init__(self):
        self.first = 0
        
    def run(self):
        # Read the AirPassengers dataset
        crypto = pd.read_csv('liveWMT16hr.csv',
                               index_col ='Index',
                               parse_dates = True)
          
        # Print the first five rows of the dataset
        #crypto.head()
          
        # ETS Decomposition
        result = seasonal_decompose(crypto['price'], 
                                    model ='multiplicative')
          
        # ETS plot 
        result.plot()

        stepwise_fit = auto_arima(crypto['price'], start_p = 1, start_q = 1,
                                  max_p = 3, max_q = 3, m = 12,
                                  start_P = 0, seasonal = True,
                                  d = None, D = 1, trace = True,
                                  error_action ='ignore',   # we don't want to know if an order does not work
                                  suppress_warnings = True,  # we don't want convergence warnings
                                  stepwise = True)           # set to stepwise
          
        # To print the summary
        stepwise_fit.summary()

        plt.show()
