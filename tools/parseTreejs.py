__author__ = 'thothbot'

import sys

if sys.version_info < (2, 7):
    print("This script requires at least Python 2.7.")
    print("Please, update to a newer version: http://www.python.org/download/releases/")

import fnmatch
import os
import re
import collections

includes_threejs = ['*.js']
excludes_threejs = ['*\Three.js', '*\GeometryUtils.js', '*\ShaderLib.js', '*\ShaderChunk.js', '*\\UniformsLib.js']

includes_parallax = ['*.java']
excludes_parallax = []

# transform glob patterns to regular expressions
includes_threejs = r'|'.join([fnmatch.translate(x) for x in includes_threejs])
excludes_threejs = r'|'.join([fnmatch.translate(x) for x in excludes_threejs]) or r'$.'

includes_parallax = r'|'.join([fnmatch.translate(x) for x in includes_parallax])
excludes_parallax = r'|'.join([fnmatch.translate(x) for x in excludes_parallax]) or r'$.'

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
THREEJS_SORCE_DIR = os.path.join(SCRIPT_DIR, os.pardir, os.pardir, os.pardir, 'libs', 'three.js', 'src')
PARALLAX_SORCE_DIR = os.path.join(SCRIPT_DIR, os.pardir, os.pardir, os.pardir, 'repos', 'parallax', 'parallax', 'src')
OUT_FILE = os.path.join(SCRIPT_DIR, 'three_classes.txt')

data_threejs = {}
for root, directories, filenames  in os.walk(THREEJS_SORCE_DIR):
    # exclude/include files
    filenames = [os.path.join(root, f) for f in filenames]
    filenames = [f for f in filenames if not re.match(excludes_threejs, f)]
    filenames = [f for f in filenames if re.match(includes_threejs, f)]

    for filename  in filenames:
        filename = os.path.basename(filename)
        for i, line in enumerate(open(os.path.join(root, filename))):
            threeCls = ""
            if re.match('THREE\.([^\.]+)\.prototype\s*\=', line, re.IGNORECASE):
                match = re.search('THREE\.([^\.]+)\.prototype\s*\=', line, re.IGNORECASE)
                threeCls = match.group(1).strip()
            elif re.match('THREE\.([^\.]+)\s*\=\s?(?:function|{)', line, re.IGNORECASE):
                match = re.search('THREE\.([^\.]+)\s*\=\s(?:function|{)', line, re.IGNORECASE)
                threeCls = match.group(1).strip()

            dir = root.replace(THREEJS_SORCE_DIR + '\\', "")
            if threeCls:
                data_threejs[dir + threeCls] = {
                    "cls": threeCls,
                    "dir": dir,
                    "file": filename,
                    "dir_file": 'src\\' + dir + '\\' + filename,
                    "path" : os.path.join(root, filename)
                }

data_parallax = {}
for root, directories, filenames  in os.walk(PARALLAX_SORCE_DIR):

    # exclude/include files
    filenames = [os.path.join(root, f) for f in filenames]
    filenames = [f for f in filenames if not re.match(excludes_parallax, f)]
    filenames = [f for f in filenames if re.match(includes_parallax, f)]

    for filename  in filenames:
        filename = os.path.basename(filename)

        with open(os.path.join(root, filename)) as f:
            str = f.read()
            match = re.search('\@ThreeJsObject\(\"([^"]+)\"\)', str, re.IGNORECASE)
            if match:
                threeCls = match.group(1).strip()
                print(filename)
                match = re.search('public\s(?:final|abstract)?\s*class ([^ {]+)', str, re.IGNORECASE)
                cls = match.group(1).strip()

                match = re.search('package ([^;]+);', str, re.IGNORECASE)
                package = match.group(1).strip()

                if threeCls:
                    data_parallax[threeCls] = {
                        "cls": cls,
                        "dir": dir,
                        "package": package,
                        "file": filename,
                        "dir_file": 'src\\' + dir + '\\' + filename,
                        "path" : os.path.join(root, filename)
                    }


f = open(OUT_FILE,'w')

f.write('\n## Folder `src`:\n')

header = '\n| Three.js 0.73 | Parallax 2.0 |\n| --- | --- |\n';

od = collections.OrderedDict(sorted(data_threejs.items()))
lastdir = ""
for k, v in od.items():
    if lastdir != v["dir"]:
        f.write('\n###### `' + v["dir"] + '`\n')
        f.write(header)
        lastdir = v["dir"]

    key = 'THREE.' + v["cls"]

    java_data = "***"
    if key in data_parallax:
        java_data = '<sub><sup>' + data_parallax[key]['package'] + '.</sup></sub>`' + data_parallax[key]['cls'] + '`'

    f.write('| `' + key + '`' + '<br><sub><sup>' + v["dir_file"] + '</sup></sub>' + ' | ' + java_data + ' |\n')

f.close()
