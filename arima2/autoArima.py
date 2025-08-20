import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.tsa.statespace.sarimax import SARIMAX
from pmdarima import auto_arima
import warnings
import array
  
# Read the AirPassengers dataset

didx = pd.DatetimeIndex(start ='2022-14-02 6:30:00', freq ='D',
                               periods = 96, tz ='US/Pacific')


crypto = pd.read_csv('Book1.csv',
                       index_col = didx,
                       parse_dates = True)
  
# Print the first five rows of the dataset
#crypto.head()
  
# ETS Decomposition
result = seasonal_decompose(crypto['Price'], 
                            model ='multiplicative')
  
# ETS plot 
result.plot()

stepwise_fit = auto_arima(crypto['Price'], start_p = 1, start_q = 1,
                          max_p = 3, max_q = 3, m = 12,
                          start_P = 0, seasonal = True,
                          d = None, D = 1, trace = True,
                          error_action ='ignore',   # we don't want to know if an order does not work
                          suppress_warnings = True,  # we don't want convergence warnings
                          stepwise = True)           # set to stepwise
  
# To print the summary
stepwise_fit.summary()

plt.show()
