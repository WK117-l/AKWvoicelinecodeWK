import subprocess
import pathlib
import re
import sys

# ~ represents your home folder, e.g. "C:\Users\USER" or "/home/USER"
# The below paths for when your mp3 is like so:
# ~/User/Storage AK voiceline/CLOSURE CN/cn_001.mp3
# You may want to name your voiceline containing folders neatly: (Charactername Language). Just for your own benefit.

# This version of the script is for handling files for the 'operator_dialogue_cell2' template, which uses the same numbering between repo and wiki. DOUBLE FKING CHECK THE CELL, YOU WILL THANK YOURSELF

base_dir = r"C:\Storage AK voiceline" #this selects the file that contains the other folders with the mp3 files, e.g. Storage AK voiceline. You can change this to your own path, but make sure to keep the quotes and r in front of the string.
op_id = sys.argv[1] # this is the folder that contains the mp3 files, e.g. CLOSURE CN.
op_name = sys.argv[2] #follow wiki name, since this variable goes on every fkin file name. Skin name gets considered here too.
outlang = sys.argv[3] # language suffix. If set to "JP", or a falsey value, then suffix is omitted from output filename.
extract = "1"
base_dir = pathlib.Path(base_dir).expanduser() 
in_dir = (base_dir / op_id) 
out_dir = (base_dir / f"{op_name} FIN") #calls op_name variable to create a new folder for the output files, e.g. Closure FIN. No more manual naming.
out_dir.mkdir(exist_ok=True, parents=True) # ensures we have an output directory by creating it if it doesn't exist.

if extract == "1":
    for in_name in in_dir.glob('CN_[0-9][0-9][0-9].wav'): #edit here to switch input file formats
            m = re.search(r'CN_(\d{3}).wav', in_name.name)#edit here too to switch input file formats.
            if m:
                in_num = m.group(1)
                if not outlang or outlang == 'JP': #MUST BE JP, DO NOT MODIFY, OTHERWISE WIKI GETS CONFUSED.
                    out_name = f"{op_name}-{in_num}.ogg" #AGAIN, THIS DOES NOT RENUMBER THE FILES, AS SEEN BY THE LACK OF THE BIGASS MATRIX.
                else: #also edit these 2 to switch output file formats but wiki uses .ogg so no reason to change.
                    out_name = f"{op_name}-{in_num}-{outlang}.ogg"
            _ = subprocess.call([
                            'ffmpeg',
                            '-i', str(in_name),
                            '-c:a', 'libvorbis',
                            '-q:a', '4',#change output quality here, but not needed.
                            str(out_dir / out_name.replace(' ', '_'))
            ])
elif extract == "2":
    for in_name in in_dir.glob('cn_[0-9][0-9][0-9].mp3'): #edit here to switch input file formats
            m = re.search(r'cn_(\d{3}).mp3', in_name.name)#edit here too to switch input file formats.
            if m:
                in_num = m.group(1)
                if not outlang or outlang == 'JP': #MUST BE JP, DO NOT MODIFY, OTHERWISE WIKI GETS CONFUSED.
                    out_name = f"{op_name}-{in_num}.ogg" #AGAIN, THIS DOES NOT RENUMBER THE FILES, AS SEEN BY THE LACK OF THE BIGASS MATRIX.
                else: #also edit these 2 to switch output file formats but wiki uses .ogg so no reason to change.
                    out_name = f"{op_name}-{in_num}-{outlang}.ogg"
            _ = subprocess.call([
                'ffmpeg',
                '-i', str(in_name),
                '-c:a', 'libvorbis',
                '-q:a', '4',#change output quality here, but not needed.
                str(out_dir / out_name.replace(' ', '_'))
        ])#this is where ffmpeg gets called, make sure ffmpeg is summonable first, google AI can teach you to download, install and verify working.
#[[Category:DOUBLE CHECK NAME]]
#[[Category:Operator audio]]
# written and noted by Chocolina, with WuKong117 pestering on sidelines:) & making notes for user. Matrix originally provided by Curiosity, but removed due to not being needed.
