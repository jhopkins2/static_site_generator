#!/bin/bash

python3 src/main.py /home/jhopkins2/workspace/bootdev/static_site_generator
cd public && python3 -m http.server 8888
