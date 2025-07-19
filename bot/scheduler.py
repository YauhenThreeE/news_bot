
from apscheduler.schedulers.asyncio import AsyncIOScheduler
import logging

# Dummy function for the news aggregator pipeline
async def run_digest_pipeline():
    """
    Run the news aggregator pipeline.
    """
    logging.info("Starting the news aggregator pipeline.")
    # Placeholder for the actual pipeline logic
    logging.info("Finished the news aggregator pipeline.")

# Function to start the scheduler
def start_scheduler():
    """
    Start the APScheduler to run the news aggregator pipeline on a schedule.
    """
    scheduler = AsyncIOScheduler()
    scheduler.add_job(run_digest_pipeline, 'interval', seconds=15)  # Use 15 seconds for testing
    scheduler.start()
    logging.info("Scheduler started with a 15-second interval for testing.")

# Testing is advised to ensure the scheduler runs the job at the specified interval and logs messages correctly. 