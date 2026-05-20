# Ishga tushirishdan oldin: pip install pyperclip
import pyperclip
import time

print("📋 Nusxalash nazorati boshlandi. Ctrl+C qilingan matnlar saqlanadi...")
eski_matn = ""

while True:
    try:
        hozirgi_matn = pyperclip.paste()
        if hozirgi_matn != eski_matn and hozirgi_matn.strip() != "":
            with open("copy_history.txt", "a", encoding="utf-8") as f:
                f.write(f"📎 {hozirgi_matn}\n" + "-"*30 + "\n")
            eski_matn = hozirgi_matn
            print("📥 Yangi matn tarixga yozildi!")
        time.sleep(1)
    except KeyboardInterrupt:
        break