def analyze(lines):
    alerts = []
    counts = {}
    ip_users = {}
    for line in lines:
        parts = line.split()
        user = parts[1]
        ip = parts[2]
        if "FAILED" in line:
            counts[user] = counts.get(user, 0) + 1
            if counts[user] == 3:
                alerts.append(f"ALERT: {user} 3 failed logins")
            if ip not in ip_users:
                ip_users[ip] = []
            if user not in ip_users[ip]:
                ip_users[ip].append(user)
                if len(ip_users[ip]) == 3:
                    alerts.append(f"SPRAYING: {ip} tried 3 different users")
        if "SUCCESS" in line:
            if counts.get(user, 0) >= 3:
                alerts.append(f"CRITICAL: {parts[0]} {user} logged in after {counts[user]} failures")
            counts[user] = 0
            hour = int(parts[0][:2])
            if hour < 6 and not ip.startswith("192.168."):
                alerts.append(f"NIGHT LOGIN: {parts[0]} {user} from {ip}")
    return alerts


if __name__ == "__main__":
    with open("logins.log") as file:
        for alert in analyze(file):
            print(alert)
            