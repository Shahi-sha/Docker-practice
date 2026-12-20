
import time
from datetime import datetime

counter = 1

print("Docker Log Generator Started", flush=True)

while True:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    message = "X" * 1024

    print(
        f"[{timestamp}] Log Entry {counter} - {message}",
        flush=True
    )

    counter += 1
    time.sleep(0.01)
