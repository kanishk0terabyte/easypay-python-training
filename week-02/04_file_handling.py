import json


def text_file_demo():
    fname = input("Log file name (default data.txt): ").strip() or "data.txt"
    try:
        n = int(input("How many lines to write : ").strip())
    except ValueError:
        n = 1

    with open(fname, "w") as f:
        for i in range(n):
            f.write(input(f"line {i + 1} : ") + "\n")

    extra = input("extra line to append or enter to skip : ").strip()
    if extra != "":
        with open(fname,"a") as f:
            f.write(extra +"\n")

    with open(fname, "r") as f:
        print(f.read())

            # exclusive mode
    try:
        with open(fname, "x") as f:
          print("file created")
    except FileExistsError:
        print("file alraedy exist")


def missing_file_demo():
    target = input("file name to test FileNotFoundError : ").strip() or "no_such_file.txt"
    try:
        with open(target, "r") as f:
            print(f.read())
    except FileNotFoundError:
        print("file not found please check the file name ")

def json_file_demo():
    jname = input("JSON file name or default user_prefs.json : ").strip() or "user_prefs.json"
    data = {
        "name": input("Name : ").strip(),
        "track": input("Track : ").strip(),
        "topics_done": [t.strip() for t in input("topics |comma separated| : ").split(",") if t.strip()],
    }

    with open(jname, "w") as f:
        json.dump(data, f, indent=4)

    with open(jname, "r") as f:
        print(json.load(f))


if __name__ == "__main__":
    text_file_demo()
    missing_file_demo()
    json_file_demo()

