#Зачем yield, а не список? Программа не держит все 10 000 измерений в памяти, а получает их по одному, как от настоящего датчика.
import random
from .models import SensorReading
class DataStreamer:
    def __init__(self, sensor_id=1, seed=None):
        self.sensor_id = sensor_id
        self.rng = random.Random(seed)
        
    def stream(self, count):
        for i in range(count):
            value = self.rng.gauss(20.0, 0.5)
            is_anomaly = self.rng.random() <0.01
            if is_anomaly:
                value+=15
            yield SensorReading(i, self.sensor_id, value,is_anomaly)
            