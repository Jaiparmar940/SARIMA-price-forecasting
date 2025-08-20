import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.tsa.statespace.sarimax import SARIMAX
from pmdarima import auto_arima
import warnings
  
# Read the AirPassengers dataset
crypto = pd.read_csv('AAPL3.csv',
                       index_col ='month',
                       parse_dates = True)
  
# Print the first five rows of the dataset
#crypto.head()
  
# ETS Decomposition
result = seasonal_decompose(crypto['price'], 
                            model ='multiplicative')
  
# ETS plot 
result.plot()

warnings.filterwarnings("ignore")
  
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

train = crypto.iloc[:len(crypto)-365]
test = crypto.iloc[len(crypto)-365:] # set one year(12 months) for testing
  
model = SARIMAX(train['price'], 
                order = (1, 0, 1), 
                seasonal_order =(1, 1, 2, 30))
  
result = model.fit()
result.summary()

model = model = SARIMAX(crypto['price'], 
                        order = (1, 0, 1), 
                seasonal_order =(1, 1, 2, 30))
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
forecast = result.predict(start = len(crypto), 
                          end = (len(crypto)-1) + 90, 
                          typ = 'levels').rename('Forecast')
  
# Plot the forecast values
crypto['price'].plot(figsize = (365, 5), legend = True)
forecast.plot(legend = True)
plt.plot(forecast)
plt.show()
