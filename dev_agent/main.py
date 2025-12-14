# main.py

from watchdog.observers import Observer
from watcher import CodeChangeHandler
import time
import os

if __name__ == "__main__":
    print("🤖 Dev Agent iniciado")
    path = os.path.abspath("..")

    event_handler = CodeChangeHandler()
    observer = Observer()
    observer.schedule(event_handler, path, recursive=True)
    observer.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()

    observer.join()
