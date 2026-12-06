import subprocess
import sys

# The below paths for when your mp3 is like so:
# ~/Downloads/Storage AK voiceline/CLOSURE CN/cn_001.mp3
# The setup to process Chen the Dawnstreak's files is shown here.

mode = "1" #1 for usual operators, 2 for operators with CN dialect, 3 for crossover mono-language
op_name = "Chen the Dawnstreak"
if mode == "1":
    langs = ["JP", "CN", "EN", "KR"] #add desired language here.
    outlangs= langs
elif mode == "2":
    langask = "CAN" #the shorthand on your foldername
    langfullask = "Cantonese" #the full word for the dialect
    langs = ["JP", "CN", "EN", "KR", f"{langask}"]
    outlangs = ["JP", "CN", "EN", "KR", f"CN-{langfullask}"]
elif mode=="3":
    langs = [] #this will make all files have no language suffix.
    outlangs = []
else:
    print("Invalid mode selected.")
    sys.exit()
cell = "1" #1 for cell, 2 for cell2
for lang in langs:
    op_id = f"Chen3 {lang}"
    print(f"Running for {op_id}...")
for outlang in outlangs:
    if cell == "1":
        subprocess.run([sys.executable, r"Automated/AKVLchangehook.py", f"{op_id}", f"{op_name}", f"{outlang}"])
    elif cell == "2":
        subprocess.run([sys.executable, r"Automated/AKVLsamehook.py", f"{op_id}", f"{op_name}", f"{outlang}"])
    else:
        print("Invalid cell type selected.")
        sys.exit()
#Code written by WuKong117, with assistance from Google AI.
#["JP", "CN", "EN", "KR"]
