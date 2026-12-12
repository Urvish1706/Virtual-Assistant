import subprocess
import webbrowser
import comtypes
from pycaw.pycaw import AudioUtilities

def set_volume(level):
    if not 0 <= level <= 100:
        return "Volume must be between 0 and 100."

    comtypes.CoInitialize()

    try:
        device = AudioUtilities.GetSpeakers()
        volume = device.EndpointVolume

        volume.SetMute(0, None)
        volume.SetMasterVolumeLevelScalar(level / 100, None)

        return f"Volume set to {level}%."

    except Exception as e:
        return f"Volume control unavailable: {e}"

    finally:
        comtypes.CoUninitialize()

def mute_volume():
    return set_volume(0)

def open_application(name):
    apps = {
        "calculator": "calc.exe",
        "notepad": "notepad.exe",
        "paint": "mspaint.exe",
        "explorer": "explorer.exe",
        "cmd": "cmd.exe"
    }

    if name in apps:
        try:
            subprocess.Popen([apps[name]])
            return f"Opening {name}..."
        except OSError:
            return f"Unable to open {name}."

    websites = {
        "google": "https://www.google.com",
        "youtube": "https://www.youtube.com",
        "github": "https://github.com",
        "gmail": "https://mail.google.com",
        "chatgpt": "https://chatgpt.com"
    }

    if name in websites:
        webbrowser.open(websites[name])
        return f"Opening {name}..."

    return "Application not found."