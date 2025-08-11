import win32event
import win32api
import time
from colorama import Fore, Style

def Info(message):
    print(Fore.GREEN + "[INFO] " + Style.RESET_ALL + message)
def Error(message):
    print(Fore.RED + "[ERROR] " + Style.RESET_ALL + message)


def multilInstance():
    mutex_name = "ROBLOX_singletonMutex"
    mutex = win32event.CreateMutex(None, True, mutex_name)
    last_error = win32api.GetLastError()

    if last_error == 183:
        for i in range(20):
            Error("Đã có instance khác đang chạy. Vui lòng tắt roblox sau đó chạy lại script này!")
        return
    else:
        Info("Đã có thể sài multil ro lóc")

        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            return
multilInstance()
