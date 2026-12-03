import subprocess
import pathlib
import re

# ~ represents your home folder, e.g. "C:\Users\USER" or "/home/USER"
# The below paths for when your mp3 is like so:
# ~/Downloads/Storage AK voiceline/CLOSURE CN/cn_001.mp3
# You may want to name your voiceline containing folders neatly: Character name Language. Just for your own benefit.
base_dir = r"~/Downloads/Storage AK voiceline" #this selects the file that contains the other folders with the mp3 files, e.g. Storage AK voiceline. You can change this to your own path, but make sure to keep the quotes and r in front of the string.
op_id = "Kal2 spec" # this is the folder that contains the mp3 files, e.g. CLOSURE CN.
op_name = "Joint Terminal" #follow wiki name, since this variable goes on every fkin file name. Skin name gets considered here too.
lang = "JP" # language suffix. If set to "JP", or a falsey value, then suffix is omitted from output filename. Permitted values to be added and updated.
# CHINESE DIALECTS REQUIRE FULL NAME: Cantonese/Hokkien(to be develop into full dialect list)
base_dir = pathlib.Path(base_dir).expanduser() #base_dir follows line 8, don't change here
in_dir = (base_dir / op_id) 
out_dir = (base_dir / f"{op_name} FIN") #calls op_name variable to create a new folder for the output files, e.g. Closure FIN. No more manual naming.
out_dir.mkdir(exist_ok=True, parents=True) # ensures we have an output directory by creating it if it doesn't exist.

mapping = {
    "101": "1-1", "102": "1-2",
    "103": "1-3", "104": "1-4",
    "105": "1-5", "106": "1-6",
    "107": "1-7", "201": "1-8",
    "202": "1-9", "203": "1-10",
    "204": "1-11", "205": "1-12",
    "206": "1-13", "301": "1-14",
    "302": "1-15", "303": "1-16",
    "304": "1-17", "305": "1-18",
    "306": "1-19", "307": "1-20",
}#values that translate to themselves may be omitted, could be done in future update

for in_name in in_dir.glob('ex_cn_[0-9][0-9][0-9].mp3'):
    m = re.search(r'cn_(\d{3}).mp3', in_name.name)
    if m:
        in_num = m.group(1)
        out_num = mapping.get(in_num, in_num)
        if not lang or lang == 'JP': #MUST BE JP, DO NOT MODIFY, OTHERWISE WIKI GETS CONFUSED.
            out_name = f"{op_name} {out_num}.ogg"
        else:
            out_name = f"{op_name}-{out_num}-{lang}.ogg"

        _ = subprocess.call([
            'ffmpeg',
            '-i', str(in_name),
            '-c:a', 'libvorbis',
            '-q:a', '4',
            str(out_dir / out_name.replace(' ', '_'))
        ])#this is where ffmpeg gets called, make sure ffmpeg is summonable first, google AI can teach you to download and install.
#[[Category:DOUBLE CHECK NAME]]
#[[Category:Operator audio]]
# written and noted by Chocolina, with WuKong117 pestering on sidelines:) & making a few notes for user. Original numbering matrix provided by Curiosity
