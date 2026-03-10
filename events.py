class LoginEvent:
    def __init__(self, user_id, location, device, markers=None):
        self.timestamp = '2026-03-10 08:37:08'
        self.user_id = user_id
        self.location = location
        self.device = device
        self.markers = markers if markers is not None else {}

    def __str__(self):
        return f'LoginEvent(user_id={self.user_id}, timestamp={self.timestamp}, location={self.location}, device={self.device}, markers={self.markers})'

    def to_dict(self):
        return {
            'timestamp': self.timestamp,
            'user_id': self.user_id,
            'location': self.location,
            'device': self.device,
            'markers': self.markers,
        }