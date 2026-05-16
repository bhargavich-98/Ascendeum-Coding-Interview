import time
from jobs.base_job import BaseJob

class ScribdCpmMapJob(BaseJob):

    def __init__(self):
        super().__init__("scribd_cpm_map")

    def execute(self):
        print("Running heavy business logic...")
        time.sleep(10)
        print("Heavy job finished")