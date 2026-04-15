import keyboard as kb

def record_keys():
    print("started....press enter to stop ")
    text = kb.record(until="enter",suppress=False,)
    for i in text:
        if i.event_type == "down":
            with open('hell.txt', "a")as record_file:
                record_file.write(i.name)
                record_file.close()

record_keys()

