from concurrent.futures import ThreadPoolExecutor
from jobs.scribd_cpm_map import ScribdCpmMapJob

TOTAL_JOBS = 20

def trigger_job(_):
    job = ScribdCpmMapJob()
    job.run()

if __name__ == "__main__":

    with ThreadPoolExecutor(max_workers=20) as executor:
        executor.map(trigger_job, range(TOTAL_JOBS))