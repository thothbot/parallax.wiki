__author__ = 'thothbot'

import sys

if sys.version_info < (2, 7):
    print("This script requires at least Python 2.7.")
    print("Please, update to a newer version: http://www.python.org/download/releases/")

import fnmatch
import os
import re
import collections

includes = ['*.js']
excludes = ['*\Three.js']

# transform glob patterns to regular expressions
includes = r'|'.join([fnmatch.translate(x) for x in includes])
excludes = r'|'.join([fnmatch.translate(x) for x in excludes]) or r'$.'

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
THREEJS_SORCE_DIR = os.path.join(SCRIPT_DIR, os.pardir, os.pardir, os.pardir, 'libs', 'three.js', 'src')
OUT_FILE = os.path.join(SCRIPT_DIR, 'three_classes.txt')

retval = {}
for root, directories, filenames  in os.walk(THREEJS_SORCE_DIR):
    # exclude/include files
    filenames = [os.path.join(root, f) for f in filenames]
    filenames = [f for f in filenames if not re.match(excludes, f)]
    filenames = [f for f in filenames if re.match(includes, f)]

    for filename  in filenames:
        filename = os.path.basename(filename)
        for i, line in enumerate(open(os.path.join(root, filename))):
            print (filename)
            cls = ""
            if re.match('THREE\.([^\.]+)\.prototype\s*\=', line, re.IGNORECASE):
                match = re.search('THREE\.([^\.]+)\.prototype\s*\=', line, re.IGNORECASE)
                cls = match.group(1).strip()
            elif re.match('THREE\.([^\.]+)\s*\=\s?function', line, re.IGNORECASE):
                match = re.search('THREE\.([^\.]+)\s*\=\s?function', line, re.IGNORECASE)
                cls = match.group(1).strip()

            dir = root.replace(THREEJS_SORCE_DIR + '\\', "")
            if cls:
                retval[dir + cls] = {
                    "cls": cls,
                    "dir": dir,
                    "file": filename,
                    "dir_file": 'src\\' + dir + '\\' + filename,
                    "path" : os.path.join(root, filename)
                }

f = open(OUT_FILE,'w')

f.write('\n## Folder `src`:\n\n')

header = '\n| Three.js 0.73 | Parallax 2.0 |\n| --- | --- |\n';

od = collections.OrderedDict(sorted(retval.items()))
lastdir = ""
for k, v in od.items():
    if lastdir != v["dir"]:
        f.write('\n###### `' + v["dir"] + '`\n')
        f.write(header)
        lastdir = v["dir"]
    f.write('| `THREE.' + v["cls"] + '`' + '<br><sub><sup>' + v["dir_file"] + '</sup></sub>' + ' | *** |\n')
f.close()
