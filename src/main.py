
print("=" * 40)
print("LogSentry - Security Log Analyzer")
print("=" * 40)

log_file = "tests/sample.log"
failed_attempts = 0

with open(log_file, "r") as file:
    for line in file:
        if "Failed password" in line:
            failed_attempts += 1
            print("[ALERT]", line.strip())

print("\nTotal failed attempts:", failed_attempts)
