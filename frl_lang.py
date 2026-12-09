import time
def run():
    print("=== FRL LANG 0.1 ===")
    print("created by Athariz21")
    print("type 'ext' to exit")
    while True:
        line = input("FRL > ")

        if line.startswith("write "):
            text = line[6:]
            print(text.strip('"'))

        elif line == "ext":
            print("Leaving FRL Lang...")
            time.sleep(0.5)
            break

        else:
            print("Unknown command!")

