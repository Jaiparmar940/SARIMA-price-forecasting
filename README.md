# Stock Predictors - ARIMA-Based Stock Price Forecasting System

A comprehensive Python-based stock price prediction system that uses ARIMA (Autoregressive Integrated Moving Average) models to forecast stock prices and provide automated trading insights.

## 🚀 Project Overview

This project implements an advanced stock prediction system with multiple ARIMA model iterations, real-time data collection, and automated forecasting capabilities. The system monitors a diverse portfolio of stocks across different sectors and provides price predictions using time series analysis.

## 📊 Features

- **Real-time Stock Data Collection**: Automated price fetching from Google Finance
- **Multi-Sector Portfolio Coverage**: Technology, Pharma, Automotive, Retail, Finance, and Travel sectors
- **ARIMA Model Implementations**: Multiple ARIMA model versions with continuous improvements
- **Automated Forecasting**: Batch processing of stock predictions
- **Multi-processing Support**: Parallel data collection for improved performance
- **Error Handling & Monitoring**: SMS alerts and automatic restart capabilities
- **Data Visualization**: Matplotlib-based charts and analysis plots

## 🏗️ Architecture

The project is organized into multiple ARIMA implementation directories, each representing an evolution of the prediction system:

```
Stock Predictors/
├── ARIMA/          # Initial ARIMA implementation
├── arima2/         # Enhanced version with full trading system
├── ARIMA3/         # Improved forecasting with WMT data
├── ARIMA4/         # Latest iteration with JPM data
└── .git/           # Version control
```

## 📁 Core Components

### Main System (`arima2/`)
- **`PriceDriverV1.py`**: Main execution driver with error handling and SMS alerts
- **`mainRecorder.py`**: Central data collection orchestrator
- **`priceGetter.py`**: Stock price fetching from Google Finance
- **`stockList.py`**: Portfolio management with 20+ stocks across sectors
- **`autoArima.py`**: Automated ARIMA model parameter selection
- **`priceRecorder.py`**: Data recording and storage management

### Forecasting Engine (`ARIMA3/`, `ARIMA4/`)
- **`forecast.py`**: Advanced ARIMA forecasting implementation
- **`forecastDriver.py`**: Forecasting execution driver
- **`autoArima.py`**: Optimized ARIMA model selection

## 🎯 Supported Stocks

The system monitors a diverse portfolio including:

**Technology**: AAPL, GOOG, MSFT, AMZN, FB  
**Pharma**: PFE, JNJ, MRK, PG  
**Automotive**: GM, STLA, F, TSLA  
**Retail**: WMT, TGT, COST  
**Finance**: JPM, C  
**Travel**: ABNB, BKNG  

## 🛠️ Dependencies

### Core Python Libraries
- `numpy` - Numerical computing
- `pandas` - Data manipulation and analysis
- `matplotlib` - Data visualization
- `statsmodels` - Statistical models including ARIMA
- `pmdarima` - Automated ARIMA parameter selection
- `beautifulsoup4` - Web scraping for stock data
- `urllib3` - HTTP client for data fetching

### Additional Requirements
- `multiprocessing` - Parallel processing support
- `datetime` - Time handling and scheduling
- `csv` - Data import/export
- `smtplib` - Email/SMS notifications

## 🚀 Installation & Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Stock-Predictors
   ```

2. **Install dependencies**
   ```bash
   pip install numpy pandas matplotlib statsmodels pmdarima beautifulsoup4
   ```

3. **Configure settings**
   - Update email credentials in `PriceDriverV1.py` for SMS alerts
   - Adjust data collection intervals in `mainRecorder.py`
   - Modify stock list in `stockList.py` as needed

## 📈 Usage

### Basic Data Collection
```bash
cd arima2
python PriceDriverV1.py
```

### Forecasting
```bash
cd ARIMA3
python forecastDriver.py
```

### Custom Stock Analysis
```python
from priceGetter import PriceGetter
from autoArima import AutoArima

# Create stock instance
stock = PriceGetter('AAPL', 'NASDAQ')
price = stock.getPrice()

# Run ARIMA analysis
arima = AutoArima()
forecast = arima.forecast(data, interval=30)
```

## ⚙️ Configuration

### Data Collection Settings
- **Interval**: Configurable between 15-60 seconds (default: 60s)
- **Trading Hours**: 1:00 AM - 5:00 PM (configurable)
- **Forecast Intervals**: 30-minute and 1-hour predictions

### Error Handling
- Automatic restart on crashes
- SMS alerts for critical errors
- Configurable restart timers

## 🔧 Development

### Project Structure
- **Modular Design**: Each component is self-contained for easy testing
- **Version Evolution**: Multiple ARIMA implementations show system progression
- **Extensible Architecture**: Easy to add new stocks or prediction models

### Adding New Stocks
1. Edit `stockList.py`
2. Add new `PriceGetter` instance
3. Include in stocks array
4. Update sector categorization

### Custom ARIMA Models
1. Create new model file in appropriate directory
2. Implement forecast method
3. Update driver files to use new model

## 📊 Data Sources

- **Primary**: Google Finance (real-time)
- **Historical**: CSV files with time-series data
- **Format**: Price data with timestamps

## ⚠️ Important Notes

- **Trading Hours**: System operates during market hours (1:00 AM - 5:00 PM)
- **Data Frequency**: Minimum 15-second intervals for data collection
- **Error Handling**: Automatic restart with SMS notifications
- **Performance**: Multi-processing for parallel stock data collection

## 🤝 Contributing

1. Fork the repository
2. Create feature branch
3. Implement improvements
4. Test thoroughly
5. Submit pull request

## 📝 License

This project is for educational and research purposes. Please ensure compliance with relevant financial regulations and terms of service for data sources.

## 🔮 Future Enhancements

- Machine learning model integration
- Real-time trading execution
- Advanced risk management
- Portfolio optimization algorithms
- Web-based dashboard
- API endpoints for external access

## 📞 Support

For questions or issues, please refer to the code comments or create an issue in the repository.

---

**Disclaimer**: This system is for educational purposes. Stock predictions are not financial advice. Always conduct thorough research before making investment decisions.
