import time
from datetime import datetime
import pyfiglet
import os


ascii_font = "slant"

try:
    while True:
        now = datetime.now()
        time_string = now.strftime("%H:%M:%S")
        
        ascii_art = pyfiglet.figlet_format(time_string, font=ascii_font)
        
        os.system('cls' if os.name == 'nt' else 'clear')
        
       
        print(ascii_art)
        print("Press Ctrl+C to stop")
        

        time.sleep(1)

except KeyboardInterrupt:
    print("\nGoodbye!")