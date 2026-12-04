import subprocess
import sys
import pathlib
import re

mode=input("Enter 1 for default languages, 2 for other languages or CN-dialects, 3 for crossover mono-language: ")
op_name = "Ling-A Gallant Dream"
if mode == "1":
    langs = ["JP", "CN", "EN", "KR"]
elif mode == "2":
    langs = [input("Enter the language code: ")]
elif mode=="3":
    langs = [] #modify to need.
else:
    print("Invalid mode selected.")
    sys.exit()
cell=input("Enter the cell type: 1 for cell, 2 for cell2: ")
for lang in langs:
    op_id = f"Lingskin {lang}"
    print(f"Running for {op_id}...")
    if cell == "1":
        subprocess.run([sys.executable,r"AKVLchangehook.py", f"{op_id}", f"{op_name}", f"{lang}"])
    elif cell == "2":
        subprocess.run([sys.executable,r"AKVLsamehook.py", f"{op_id}", f"{op_name}", f"{lang}"])
    else:
        print("Invalid cell type selected.")
        sys.exit()