import subprocess
import sys

mode=input("Enter 1 for default languages, 2 for CN-dialects, 3 for crossover mono-language: ")
op_name = "Chen the Dawnstreak"
if mode == "1":
    langs = ["JP", "CN", "EN", "KR"] #add desired language here.
    outlangs= langs
elif mode == "2":
    langask = input("Enter your shorthand on the folder: ")
    langfullask = input("Enter the output language (full name): ")
    langs = ["JP", "CN", "EN", "KR", f"{langask}"]
    outlangs = ["JP", "CN", "EN", "KR", f"CN-{langfullask}"]
elif mode=="3":
    langs = [] #this will make all files have no language suffix.
    outlangs = []
else:
    print("Invalid mode selected.")
    sys.exit()
cell=input("Enter the cell type: 1 for cell, 2 for cell2: ")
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