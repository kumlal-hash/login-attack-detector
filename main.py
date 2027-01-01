def read_log(filename):
    with open(filename, "r") as f:
        lines = f.read().splitlines()
    return lines

def detect_compromise(logs):
    failed_counts = {}
    for line in logs:
        parts = line.split(",")
        time = parts[0]
        user = parts[1]
        result = parts[2]
        ip = parts[3]

        if result == "failed":
            if ip in failed_counts:
                failed_counts[ip] = failed_counts[ip] + 1
            else:
                failed_counts[ip] = 1
        elif result == "success":
            if ip in failed_counts and failed_counts[ip] > 3:
                print("POSSIBLE COMPROMISE:", user, "logged in from", ip, "at", time)
                print("  Failed attempts before success:", failed_counts[ip])

log_lines = read_log("auth.log")
detect_compromise(log_lines)
