from datetime import datetime
from datetime import timedelta
import time 
while True:
    now = datetime.now()
    str(now)
    print(now , end='\r' , flush=True)
    time.sleep(1)