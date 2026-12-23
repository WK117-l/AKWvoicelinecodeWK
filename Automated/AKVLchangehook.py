import subprocess
import pathlib
import re
import sys

# ~ represents your home folder, e.g. "C:\Users\USER" or "/home/USER"
# The below paths for when your mp3 is like so:
# ~/Downloads/Storage AK voiceline/CLOSURE CN/cn_001.mp3
# You may want to name your voiceline containing folders neatly: Character name Language. Just for your own benefit.

# This version of the script is for handling files for the 'operator_dialogue_cell' template , which use different numbering between repo and wiki. DOUBLE FKING CHECK THE CELL, YOU WILL THANK YOURSELF

base_dir = r"C:\Storage AK voiceline" #this selects the file that contains the other folders with the mp3 files, e.g. Storage AK voiceline. You can change this to your own path, but make sure to keep the quotes and r in front of the string.
op_id = sys.argv[1] # this is the folder that contains the mp3 files, e.g. CLOSURE CN.
op_name = sys.argv[2] #follow wiki name, since this variable goes on every fkin file name. Skin name gets considered here too.
outlang = sys.argv[3]  # language suffix. If set to "JP", or a falsey value, then suffix is omitted from output filename.
base_dir = pathlib.Path(base_dir).expanduser() 
in_dir = (base_dir / op_id) 
out_dir = (base_dir / f"{op_name} FIN") #calls op_name variable to find the dest. folder for the output files, e.g. Closure FIN. No more manual naming. Next line makes a new folder when needed
out_dir.mkdir(exist_ok=True, parents=True) # ensures we have an output directory by creating it if it doesn't exist.
#Below is the mapping matrix, which translates repo mapping to 'operator_dialogue_cell' numbering. I WILL HIGHLIGHT THE LACK OF A '2' AT THE END IF I COULD.
#MAKE FKING SURE THAT THE OP CELL IS 'operator_dialogue_cell', NOT 'operator_dialogue_cell2', OTHERWISE YOU WILL GET THE WRONG NUMBERING. 
mapping = {
    "001": "001", "002": "002",
    "003": "003", "004": "004",
    "005": "005", "006": "006",
    "007": "007", "008": "008",
    "009": "009", "010": "010",
    "011": "011", "012": "012",
    "013": "013", "014": "014",
    "017": "015", "018": "016",
    "019": "017", "020": "018",
    "021": "019", "022": "020",
    "023": "021", "024": "022",
    "025": "023", "026": "024",
    "027": "025", "028": "026",
    "029": "027", "030": "028",
    "031": "029", "032": "030",
    "033": "031", "034": "032",
    "036": "033", "037": "035",
    "038": "037", "042": "034",
    "043": "038", "044": "036"
}#values that translate to themselves may be omitted, could be done in future update

for in_name in in_dir.glob('CN_[0-9][0-9][0-9].wav'): #edit here to switch input file formats
        m = re.search(r'CN_(\d{3}).wav', in_name.name)#edit here too to switch input file formats.
        if m:
            in_num = m.group(1)
            out_num = mapping.get(in_num, in_num)
            if not outlang or outlang == 'JP': #MUST BE JP, DO NOT MODIFY, OTHERWISE WIKI GETS CONFUSED.
                out_name = f"{op_name}-{out_num}.ogg" #AGAIN, THIS DOES NOT RENUMBER THE FILES, AS SEEN BY THE LACK OF THE BIGASS MATRIX.
            else: #also edit these 2 to switch output file formats but wiki uses .ogg so no reason to change.
                out_name = f"{op_name}-{out_num}-{outlang}.ogg"
            _ = subprocess.call([
                    'ffmpeg',
                    '-i', str(in_name),
                    '-c:a', 'libvorbis',
                    '-q:a', '4',#change output quality here, but not needed.
                    str(out_dir / out_name.replace(' ', '_'))
            ])

for in_name in in_dir.glob('cn_[0-9][0-9][0-9].mp3'): #edit here to switch input file formats
        m = re.search(r'cn_(\d{3}).mp3', in_name.name)#edit here too to switch input file formats.
        if m:
            in_num = m.group(1)
            out_num = mapping.get(in_num, in_num)
            if not outlang or outlang == 'JP': #MUST BE JP, DO NOT MODIFY, OTHERWISE WIKI GETS CONFUSED.
                out_name = f"{op_name}-{out_num}.ogg" #AGAIN, THIS DOES NOT RENUMBER THE FILES, AS SEEN BY THE LACK OF THE BIGASS MATRIX.
            else: #also edit these 2 to switch output file formats but wiki uses .ogg so no reason to change.
                out_name = f"{op_name}-{out_num}-{outlang}.ogg"
            _ = subprocess.call([
                'ffmpeg',
                '-i', str(in_name),
                '-c:a', 'libvorbis',
                '-q:a', '4',#change output quality here, but not needed.
                str(out_dir / out_name.replace(' ', '_'))
        ])#this is where ffmpeg gets called, make sure ffmpeg is summonable first, google AI or youtube can teach you to download, install and verify working.
#[[Category:DOUBLE CHECK NAME]]
#[[Category:Operator audio]]
# written and noted by Chocolina, with WuKong117 pestering on sidelines:) & making notes for user. Matrix originally provided by Curiosity.
