class MiniRedis:

    def __init__(self):
        self.buckets = [] * 8
        self.load_factor = 0.75
        self.size = 0