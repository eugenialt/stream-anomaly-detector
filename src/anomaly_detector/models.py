class DetectionResult:
    def __init__(self, reading, is_anomaly, reason= None, z_score = None):
        self.reading = reading
        self.is_anomaly = is_anomaly
        self.reason = reason
        self.z_score = z_score
        

class SensorReading:
    def __init__(self, timestamp, sensor_id, value, is_injected_anomaly = False):
        self.timestamp = timestamp
        self.sensor_id = sensor_id
        self.value = value
        self.is_injected_anomaly = is_injected_anomaly