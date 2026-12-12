import re
import wikipedia
import webbrowser

from datetime import datetime
from urllib.parse import quote_plus

from config import DEFAULT_CITY, DEVELOPER
from weather import get_weather
from news import get_news
from reminders import set_reminder, set_alarm
from system_control import set_volume, mute_volume, open_application
from file_search import find_file

def process_command(command):

    text = command.strip()
    cmd = text.lower()

    if cmd in ["hello", "hi", "hey"]:
        return "Hello Sir! How can I help you today?"

    elif cmd in ["who are you", "your name"]:
        return "I am your personal virtual assistant."

    elif cmd in ["who created you", "developer"]:
        return f"I was developed by {DEVELOPER}."

    elif cmd in ["how are you", "how are you?"]:
        return "I am working perfectly. Thank you!"

    elif "weather" in cmd:
        city = DEFAULT_CITY

        if "weather in " in cmd:
            city = cmd.split("weather in ", 1)[1].strip(" ?")

        return get_weather(city)

    elif "news" in cmd:
        return get_news()

    elif cmd.startswith(("wikipedia ", "who is ", "what is ")):
        if cmd in ["what is the time", "what is the time?"]:
            return datetime.now().strftime("%I:%M:%S %p")

        if cmd in ["what is the date", "what is the date?"]:
            return datetime.now().strftime("%d %B %Y")

        query = re.sub(
            r"^(wikipedia |who is |what is )",
            "",
            text,
            flags=re.IGNORECASE
        ).strip(" ?")

        try:
            return wikipedia.summary(query, sentences=3)

        except wikipedia.exceptions.DisambiguationError as e:
            return "Please be more specific:\n" + "\n".join(e.options[:5])

        except Exception:
            return "Wikipedia information not available."

    elif "remind me" in cmd:
        match = re.search(r"(\d+)\s*minute", cmd)

        if match:
            minutes = int(match.group(1))
            message = text
            return set_reminder(minutes, message)

        return "Example: Remind me in 5 minutes."

    elif cmd.startswith("set alarm"):
        alarm_time = re.sub(
            r"^set alarm(?: at)?\s*",
            "",
            cmd
        )
        return set_alarm(alarm_time)

    elif cmd.startswith("volume"):
        match = re.search(r"\d+", cmd)

        if match:
            return set_volume(int(match.group()))

        return "Example: Volume 50"

    elif cmd in ["mute", "mute volume"]:
        return mute_volume()

    elif cmd.startswith("find "):
        return find_file(text[5:])

    elif cmd.startswith("open "):
        return open_application(cmd[5:])

    elif cmd.startswith("search "):
        query = quote_plus(text[7:])
        webbrowser.open(f"https://www.google.com/search?q={query}")
        return f"Searching Google for {text[7:]}..."

    elif cmd in ["time", "current time"]:
        return datetime.now().strftime("%I:%M:%S %p")

    elif cmd in ["date", "today", "current date"]:
        return datetime.now().strftime("%d %B %Y")

    elif cmd in ["thank you", "thanks"]:
        return "You're welcome, Sir!"

    elif cmd == "help":
        return (
            "Available Commands:\n\n"
            "Weather in Ahmedabad\n"
            "Wikipedia Python programming\n"
            "Latest news\n"
            "Remind me in 5 minutes\n"
            "Set alarm at 5 PM\n"
            "Volume 50\n"
            "Mute volume\n"
            "Find resume.pdf\n"
            "Open YouTube\n"
            "Open calculator\n"
            "Search Python tutorial\n"
            "Time\n"
            "Date"
        )

    return "Command not recognized. Type 'help' to see available commands."