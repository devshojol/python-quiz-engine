
import os
import subprocess

def clearTerminal():
  command = "cls" if os.name == "nt" else "clear"
  subprocess.run(command, shell=True, check=False)
