__author__ = 'thothbot'

import sys

if sys.version_info < (2, 7):
    print("This script requires at least Python 2.7.")
    print("Please, update to a newer version: http://www.python.org/download/releases/")

import os
import re
import collections

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
THREEJS_SORCE_DIR = os.path.join(SCRIPT_DIR, os.pardir, os.pardir, os.pardir, 'libs', 'three.js', 'src')
OUT_FILE = os.path.join(SCRIPT_DIR, 'three_classes.txt')

retval = {}
for root, directories, filenames  in os.walk(THREEJS_SORCE_DIR):
    for filename  in filenames:
        if filename.endswith(".js"):
            for i, line in enumerate(open(os.path.join(root, filename))):
                for match in re.finditer('THREE\.([^\.]+)\.prototype\s*\=', line, re.IGNORECASE):
                    retval[match.group(1)] = os.path.join(root, filename)
                    # print ('Found on line %s: %s, %s' % (i+1, match.groups(), os.path.join(root, filename)))

f = open(OUT_FILE,'w')
od = collections.OrderedDict(sorted(retval.items()))
for cls, file in od.items():
    f.write('<tr><td>\n\n`THREE.' + cls + '`\n\n</td><td>***</td></tr>\n')
f.close()
