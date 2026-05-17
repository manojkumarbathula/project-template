import logging
import os
from datetime import datetime

LOG_FILE=f"{datetime.now().strftime('%Y-%m-%d-%H-%M-%S')}.log"
LOG_PATH=os.path.join(os.getcwd(),"logs")

os.makedirs(LOG_PATH,exist_ok=True)

LOG_FILE_PATH=os.path.join(LOG_PATH,LOG_FILE)

logging.basicConfig(level=logging.INFO,
                    filename=LOG_FILE_PATH,
                    format='[%(asctime)s] %(name)s - %(levelname)s - %(message)s')

if __name__ == "__main__":
    logging.info("here again i am testing")
  