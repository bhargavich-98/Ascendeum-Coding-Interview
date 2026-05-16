from multiprocessing import Semaphore
from config import max_heavy_jobs

heavy_job_semaphore = Semaphore(max_heavy_jobs)