import time
from tracker import get_active_window
from database import save_activity

current_window = None
start_time = time.time()

while True:
    window = get_active_window()
    
    if window != current_window:
        end_time = time.time()
        
        if current_window:
            duration = end_time - start_time
            save_activity(current_window, duration)
        
        current_window = window
        start_time = time.time()
    
    time.sleep(2)