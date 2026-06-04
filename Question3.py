import re

try:

    file = open("server_log.txt", "r")

    data = file.readlines()

    lines = len(data)
    words = 0
    chars = 0
    vowels = 0

    info = 0
    warning = 0
    error = 0
    critical = 0

    alerts = []

    for line in data:

        words += len(line.split())
        chars += len(line)

    

        if re.search(r"\[INFO]", line):
            info += 1

        elif re.search(r"\[WARNING\]", line):
            warning += 1

        elif re.search(r"\[ERROR\]", line):
            error += 1
            alerts.append(line)

        elif re.search(r"\[CRITICAL\]", line):
            critical += 1
            alerts.append(line)

    report = open("log_report.txt", "w")

    report.write(f"Total Lines : {lines}\n")
    report.write(f"Total Words : {words}\n")
    report.write(f"Total Chars : {chars}\n")
    report.write(f"Total Vowels : {vowels}\n\n")

    report.write(f"INFO:{info} WARNING:{warning} ERROR:{error} CRITICAL:{critical}\n\n")

    report.write("--- ALERTS ---\n")

    for i in alerts:
        report.write(i + "\n")

    print("Report Created")

except Exception as e:
    print("Error :", e)

finally:
    file.close()
    report.close()