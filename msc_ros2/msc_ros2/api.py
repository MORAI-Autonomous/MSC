#!/usr/bin/env python
# -*- coding: utf-8 -*-

import sys,os, signal
from lib.controller import *
from lib.launcher_start_api import *
from lib.read_text import *

# from ament_index_python.packages import get_package_share_directory
# morai_pkg_path = get_package_share_directory('morai_standard')
# workspace_src_path = os.path.abspath(os.path.join(morai_pkg_path, '..'))
# print(workspace_src_path)
# if workspace_src_path not in sys.path:
#     sys.path.insert(0, workspace_src_path)

# sys.path.append(os.path.join(os.path.dirname(__file__), "../../ros2_drive/morai_standard/morai_standard"))
# print(os.path.join(os.path.dirname(__file__), "../../ros2_drive/morai_standard/morai_standard"))
from morai_standard.main import main as ros2_main
"""
https://docs.google.com/spreadsheets/d/1jHbR_JoZFYfxMirwSp-48peWkJf1xUmMZyFIwetxcZM/edit#gid=0

"""

class api :

    def __init__(self):         

        signal.signal(signal.SIGINT, self.signal_handler) #handle ctrl-c
        
        api = launcher_start()
        api.launcher_start()

        ros2_main()

    def signal_handler(self, signal, frame):        
        sys.exit(0)                                           

def main():
    start=api()

if __name__ == "__main__":
    main()
    
