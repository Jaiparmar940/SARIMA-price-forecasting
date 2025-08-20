from priceGetter import PriceGetter
from priceRecorder import PriceRecorder
from forecast import Forecast


class ForecastDriver:

    def __init__( self, startInterval ):

        #recorder = PriceRecorder()
        #stocks = recorder.getList()

        time = startInterval

        wmt = PriceGetter( "WMT", "NYSE", True )

        previousPrice = wmt.getPrice()
        
        model = Forecast( wmt, time )
        predictedPrice = model.forecast( 60 )
        print( predictedPrice )
        margin = ( ( predictedPrice - previousPrice ) / previousPrice )

        dict={
              'stock':str( x.getName() ),
              'day':str( now.strftime("%m/%d/%Y") ),
              'time':str( now.strftime("%H:%M") ),
              'currentPrice':str(previousPrice),
              'predictedPrice':str(predictedPrice),
              'marginalChange':str(margin * 100) + '%'
              }

        headersCSV = ['stock', 'day', 'time', 'currentPrice', 'predictedPrice', 'marginalChange']

        with open( 'allForecasts.csv', 'a', newline='' ) as f_object:
            dictwriter_object = DictWriter(f_object, fieldnames=headersCSV)
            dictwriter_object.writerow(dict)
            f_object.close()

        if( x.own() == False and margin > 0 ):
            x.action( 'buy', predictedPrice, margin )

        else:
            if( x.own() and margin < 0 ):
                x.action( 'sell', predictedPrice, margin )

