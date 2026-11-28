import time 
class MyTime:
    def __init__(self):
        self.clock_start=None
        self.clock_stop=None
    def start(self,instance=None):
        self.clock_start=time.monotonic()
    def stop(self,instance=None):
        self.clock_stop=time.monotonic()





