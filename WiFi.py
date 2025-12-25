import time
import sys
import os
import threading

# قائمة ألوان RGB المتدرجة
rgb_colors = [
    '\033[38;5;196m', '\033[38;5;208m', '\033[38;5;226m', 
    '\033[38;5;46m', '\033[38;5;51m', '\033[38;5;21m', 
    '\033[38;5;93m', '\033[38;5;201m'
]
reset = '\033[0m'

# متغيرات التحكم في الحالة
current_c = rgb_colors[0]
input_mode = False 
stop_app = False

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def transform_text(text):
    """منطق استبدال الكلمات والحروف المخصص"""
    char_map = {
        '0': 'f', '1': 'e', '2': 'd', '3': 'c', 
        '4': 'b', '5': 'a', '6': '9', '7': '8',
        'f': '0', 'e': '1', 'd': '2', 'c': '3',
        'b': '4', 'a': '5', '9': '6', '8': '7'
    }
    # استبدال الكلمات الأساسية بعلامات مؤقتة
    res = text.replace("fh_", "###W###").replace("wlan", "###F###")
    output = ""
    parts = res.split("###")
    for part in parts:
        if part == "W": output += "wlan"
        elif part == "F": output += "fh_"
        else:
            for char in part: output += char_map.get(char, char)
    return output

def draw_interface():
    """رسم الواجهة بالكامل مع الحقوق ونظام الألوان RGB"""
    C = current_c
    # إعادة المؤشر لأعلى الشاشة لتحديث الألوان بسلاسة
    sys.stdout.write("\033[H")
    
    interface = f"""{C}
          >>> Creating by Samoray in Linux <<<

███╗░░░███╗███████╗███╗░░██╗██╗░░░██╗
████╗░████║██╔════╝████╗░██║██║░░░██║
██╔████╔██║█████╗░░██╔██╗██║██║░░░██║
██║╚██╔╝██║██╔══╝░░██║╚████║██║░░░██║
██║░╚═╝░██║███████╗██║░╚███║╚██████╔╝
╚═╝░░░░░╚═╝╚══════╝╚═╝░░╚══╝░╚═════╝░
╠════════════════════════════════════════════════════════╣
║ [1] START                                              ║
║ [2] EXIT                                               ║
╚════════════════════════════════════════════════════════╝
Select Option -> {reset}"""
    sys.stdout.write(interface)
    sys.stdout.flush()

def rgb_engine():
    """المحرك المسؤول عن تغيير لون الواجهة بالكامل ببطء"""
    global current_c
    color_index = 0
    while not stop_app:
        if not input_mode:
            current_c = rgb_colors[color_index % len(rgb_colors)]
            draw_interface()
            color_index += 1
        time.sleep(0.4) # سرعة التغير اللوني (بطيئة واحترافية)

def main():
    global input_mode, stop_app
    clear_screen()
    
    # تشغيل خيط الألوان في الخلفية
    threading.Thread(target=rgb_engine, daemon=True).start()

    while True:
        try:
            choice = input()
            
            if choice == "1":
                input_mode = True
                C = current_c
                
                print(f"\n{C}Enter WiFi Name -> {reset}", end="", flush=True)
                user_input = input()
                
                if user_input:
                    # تأثير النقاط المتحركة
                    sys.stdout.write(f"{C}Hacking in progress")
                    for _ in range(3):
                        time.sleep(2)
                        sys.stdout.write(".")
                        sys.stdout.flush()
                    
                    final_result = transform_text(user_input)
                    print(f"\n\n{C}")
                    print(f"Password: {final_result}")
                    print(f"{reset}")
                
                print(f"\n{C}Press [ENTER] to return to menu...{reset}")
                input()
                input_mode = False
                clear_screen()
                
            elif choice == "2":
                stop_app = True
                print(f"{current_c}{reset}")
                time.sleep(1.5)
                break
            else:
                # إعادة ضبط الشاشة في حال الإدخال الخاطئ
                clear_screen()
                
        except KeyboardInterrupt:
            stop_app = True
            break

if __name__ == "__main__":
    main()
