import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.tsa.statespace.sarimax import SARIMAX
from pmdarima import auto_arima
from joblib import Parallel, delayed
import datetime
import warnings
import os

os.system("taskset -p 0xffffffff %d"% os.getpid())
  
# Read the Price dataset
crypto = pd.read_csv('AAPL1.csv',
                       index_col ='month',
                       parse_dates = True)
  
# ETS Decomposition
result = seasonal_decompose(crypto['price'], 
                            model ='multiplicative')
  
# ETS plot 
result.plot()

now = datetime.datetime.now()
print('c1: **** ' + str(now))

print ('forecasting data...')

warnings.filterwarnings("ignore")

train = crypto.iloc[:len(crypto)-365] # train the algorithm
test = crypto.iloc[len(crypto)-365:] # set one year(365) for testing

now = datetime.datetime.now()
print('c2: **** ' + str(now))
    
model = SARIMAX(train['price'], 
                order = (1, 0, 1), 
                seasonal_order =(1, 1, 2, 300))

now = datetime.datetime.now()
print('c3: **** ' + str(now))
  
result = model.fit()

now = datetime.datetime.now()
print('c4: **** ' + str(now))

result.summary()

now = datetime.datetime.now()
print('c5: **** ' + str(now))

model = model = SARIMAX(crypto['price'], 
                        order = (1, 0, 1), 
                seasonal_order =(1, 1, 2, 300))

now = datetime.datetime.now()
print('c6: **** ' + str(now))

result = model.fit()


now = datetime.datetime.now()
print('c7: **** ' + str(now))

start = len(train)
end = len(train) + len(test) - 1

now = datetime.datetime.now()
print('c8: **** ' + str(now))
  
# Predictions for one-year against the test set
predictions = result.predict(start, end,
                             typ = 'levels').rename("Predictions")

now = datetime.datetime.now()
print('c9: **** ' + str(now))
  
# plot predictions and actual values
predictions.plot(legend = True)
test['price'].plot(legend = True)

now = datetime.datetime.now()
print('c10: **** ' + str(now))

plt.show()
plt.plot(predictions)

now = datetime.datetime.now()
print('c11: **** ' + str(now))
  
# Forecast for the next 3 years
forecast = result.predict(start = len(crypto), 
                          end = (len(crypto)-1) + 90, 
                          typ = 'levels').rename('Forecast')

now = datetime.datetime.now()
print('c12: **** ' + str(now))
  
# Plot the forecast values
crypto['price'].plot(figsize = (365, 5), legend = True)
forecast.plot(legend = True)
plt.plot(forecast)
plt.show()

now = datetime.datetime.now()
print('c13: **** ' + str(now))


