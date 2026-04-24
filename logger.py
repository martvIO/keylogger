from pathlib import Path
import time 

class logger:
    def __init__(self):

        # Create logs directory if it doesn't exist
        cur_dir = Path(__file__).parent
        logger_path = cur_dir / "logs"
        logger_path.mkdir(exist_ok=True)

        # create log file with timestamp
        timestamp = time.strftime("%Y%m%d-%H%M%S")
        log_file = logger_path / f"log_{timestamp}.txt"
        log_file.touch(exist_ok=True)
        self.log_file = log_file

    def _log_message(self, message):
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
        with self.log_file.open("a") as f:
            f.write(f"[{timestamp}] {message}\n")

    def log(self, message):
        self._log_message(message)

