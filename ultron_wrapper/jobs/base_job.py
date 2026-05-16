from limiter.semaphore_manager import heavy_job_semaphore
from utils.logger import logger

class BaseJob:

    def __init__(self, job_name):
        self.job_name = job_name

    def execute(self):
        raise NotImplementedError

    def run(self):
        logger.info(f"{self.job_name} waiting for slot...")

        with heavy_job_semaphore:
            logger.info(f"{self.job_name} started")

            try:
                self.execute()
            except Exception as e:
                logger.error(f"{self.job_name} failed: {e}")
                raise

            logger.info(f"{self.job_name} completed")