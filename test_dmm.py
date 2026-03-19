import sys
sys.path.append(r"c:\Users\pc\Desktop files\major project")
from Backend.Model import FirstLayerDMM

try:
    print("Testing 'open notepad'")
    res = FirstLayerDMM("open notepad")
    print(res)
except Exception as e:
    print("Error:", e)
