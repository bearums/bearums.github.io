import glob
from pathlib import Path
files = sorted(glob.glob('./*gpx'))


for f in files:
    f_name = Path(f).stem
    print("""{{< displayGPX "https://rdspt.com/where_is_this_fool_going/gpxs_subsampled/%s.gpx" "%s">}}""" %(f_name,f_name))
    print("""{{<hline>}} """)
    
    
