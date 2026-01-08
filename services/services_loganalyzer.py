class LogAnalyzer:
    def analyze(self, level: str):
        logs = {
            "info": [
                "Application started",
                "User logged in"
            ],
            "error": [
                "Database connection failed",
                "Out of memory"
            ],
            "warning": [
                "Disk space is low"
            ]
        }

        level = level.lower()

        if level not in logs:
            return {
                "message": "Invalid log level",
                "available_levels": list(logs.keys())
            }

        return {
            "log_level": level,
            "logs": logs[level]
        }









