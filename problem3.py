speakers = ["Jasur", "Malika", "Bekzod", "Zarina", "Otabek"]
for queue, speaker in enumerate(speakers, start=1):
    print(f"{queue}: {speaker}")
name=input("Enter student name: ")
print(f"Student name: {name}")
found=False
for index, speaker in enumerate(speakers):
    if name==speaker:
        print(f"{name} is speaker {index+1}")
        print(f"Students before {name} {index} ")
        found=True
        break
if not found:
    print(f"{name} is not in the schedule.")
