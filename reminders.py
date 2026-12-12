import threading
import winsound
from datetime import datetime, timedelta
from plyer import notification

def notify(message):
    try:
        winsound.MessageBeep()
        notification.notify(
            title="Virtual Assistant Reminder",
            message=message,
            timeout=10
        )
    except Exception:
        print(message)

def set_reminder(minutes, message="Your reminder is ready!"):
    if minutes <= 0:
        return "Please enter a positive duration."

    timer = threading.Timer(minutes * 60, notify, args=(message,))
    timer.daemon = True
    timer.start()

    return f"Reminder set for {minutes} minute(s)."

def set_alarm(time_text):
    alarm = None

    for fmt in ("%I:%M %p", "%I %p", "%H:%M"):
        try:
            alarm = datetime.strptime(time_text.upper(), fmt)
            break
        except ValueError:
            continue

    if alarm is None:
        return "Use a time like 5 PM or 17:30."

    now = datetime.now()
    target = now.replace(
        hour=alarm.hour,
        minute=alarm.minute,
        second=0,
        microsecond=0
    )

    if target <= now:
        target += timedelta(days=1)

    timer = threading.Timer(
        (target - now).total_seconds(),
        notify,
        args=("Your alarm is ringing!",)
    )
    timer.daemon = True
    timer.start()

    return f"Alarm set for {target:%d-%m-%Y %I:%M %p}."