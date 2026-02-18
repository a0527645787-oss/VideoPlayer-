import webbrowser
import time
import os
import pyautogui
import pygetwindow as gw


def countdown(seconds):
    print(f"מתחיל ספירה לאחור של {seconds} שניות:")
    for i in range(seconds, 0, -1):
        # הדפסה רגילה בשורה חדשה כדי לוודא שזה עובד אצלך
        print(f"זמן נותר: {i}")
        time.sleep(1)

# נתיבים (שים לב ל-r בתחילת הנתיב)
video_url = "https://www.youtube.com/watch?v=-FlLpllUxio"
music_file = r"C:\Users\Owner\.vscode\Downloads\Huntrix.mp4"

# שלב 1: פתיחת יוטיוב
print("מפעיל את הדפדפן...")
webbrowser.open(video_url)

# שלב 2: ספירה לאחור (נעשה 10 שניות לבדיקה מהירה)
countdown(10)

# שלב 3: ניסיון סגירת הטאב
print("מנסה למצוא את כרום ולסגור טאב...")
try:
    windows = gw.getWindowsWithTitle('Google Chrome')
    if windows:
        chrome = windows[0]
        chrome.restore() # מחזיר את החלון אם הוא היה ממוזער
        chrome.activate()
        time.sleep(1) # זמן למערכת להגיב
        pyautogui.hotkey('ctrl', 'w')
        print("בוצעה פקודת סגירה.")
    else:
        print("לא נמצא חלון כרום - מנסה לסגור טאב בחלון הנוכחי בכל זאת...")
        pyautogui.hotkey('ctrl', 'w')
except Exception as e:
    print(f"שגיאה בסגירה: {e}")

# שלב 4: פתיחת הקובץ
if os.path.exists(music_file):
    print("פותח קובץ מקומי...")
    os.startfile(music_file)
else:
    print(f"הקובץ לא נמצא בנתיב: {music_file}")

