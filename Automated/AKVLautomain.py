import subprocess
import sys
processes = []

mode=input("Enter 1 for default languages, 2 for CN-dialects, 3 for crossover mono-language: ")
op_name = "Amiya (Guard)-In A Myriad of Universes"
if mode == "1":
    langs = ["JP", "CN", "EN", "KR"] #add desired language here.
    outlangs= langs
elif mode == "2":
    langask = "CAN"
    langfullask = "Cantonese" #These two lines are to show exactly where to input the dialect.
    langs = ["JP", "CN", "EN", "KR", f"{langask}"]
    outlangs = ["JP", "CN", "EN", "KR", f"CN-{langfullask}"]
elif mode=="3":
    langs = [] #this will make all files have no language suffix.
    outlangs = []
else:
    print("Invalid mode selected.")
    sys.exit()
cell=input("Enter the cell type: 1 for cell, 2 for cell2: ")
for lang, outlang in zip(langs, outlangs):
    op_id = f"Amiyaskin {lang}"# this is the folder that contains the mp3 files, e.g. CLOSURE CN.
    print(f"Running for {op_id}...")
    if cell == "1":
        script=r"Automated/AKVLchangehook.py"
    elif cell == "2":
        script=r"Automated/AKVLsamehook.py"
    else:
        print("Invalid cell type selected.")
        sys.exit()
    subprocess.run([sys.executable, script, f"{op_id}", f"{op_name}", f"{outlang}"])
#Code written by WuKong117, with assistance from Google AI. (This was before Jie told me to quit AI)