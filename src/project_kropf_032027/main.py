from neuralforecast import NeuralForecast
from neuralforecast.utils import AirPassengersDF
import logging
from neuralforecast.models import NBEATS, NBEATSx, NHITS, LSTM, RNN

logging.getLogger('pytorch_lightning').setLevel(logging.ERROR)

Y_df = AirPassengersDF
Y_df.head()

horizon = 12

models = [NBEATSx(
    h,              # Forecast horizon
    input_size,     # autorregresive inputs size, y=[1,2,3,4] input_size=2 -> y_[t-2:t]=[1,2]
    futr_exog_list=None, # future exogenous columns
    hist_exog_list=None, # historic exogenous columns
)]

nf = NeuralForecast(models=models, freq='MAE')

nf.fit(df=Y_df)
nf.predict()