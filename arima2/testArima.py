import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.tsa.statespace.sarimax import SARIMAX
from pmdarima import auto_arima
import warnings
import os

os.system("taskset -p 0xffffffff %d"% os.getpid())
  
# Read the Price dataset
crypto = pd.read_csv('liveAAPL.csv',
                       index_col ='Index',
                       parse_dates = True)
  
# ETS Decomposition
result = seasonal_decompose(crypto['Price'], 
                            model ='multiplicative')
  
# ETS plot 
result.plot()
print ('forecasting data...')
warnings.filterwarnings("ignore")

train = crypto.iloc[:len(crypto)-96] # train the algorithm
test = crypto.iloc[len(crypto)-96:] # set one year(365) for testing

model = SARIMAX(train['Price'], 
                order = (1, 0, 1), 
                seasonal_order =(1, 1, 2, 10))
  
result = model.fit()
result.summary()  

model = model = SARIMAX(crypto['Price'], 
                        order = (1, 0, 1), 
                seasonal_order =(1, 1, 2, 10))

result = model.fit()


start = len(train)
end = len(train) + len(test) - 1
  
# Predictions for one-year against the test set
predictions = result.predict(start, end,
                             typ = 'levels').rename("Predictions")
  
# plot predictions and actual values
predictions.plot(legend = True)
test['Price'].plot(legend = True)

plt.show()
plt.plot(predictions)
  
# Forecast for the next 3 years
forecast = result.predict(start = len(crypto), 
                          end = (len(crypto)-1) + 5, 
                          typ = 'levels').rename('Forecast')
  
# Plot the forecast values
crypto['Price'].plot(figsize = (96, 5), legend = True)
forecast.plot(legend = True)
plt.plot(forecast)
plt.show()
