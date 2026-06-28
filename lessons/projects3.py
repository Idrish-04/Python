import csv
import secrets
import subprocess #This calls the useradd command, which creates and adds each user account.
from pathlib import Path 
cwd = Path.cwd() / "drive/MyDrive/Colab Notebooks"
with open(cwd / "data/users_in.csv", "r") as file_input, open(cwd / "data/users_out.csv", "w") as file_output:
    pass
csv.DictReader={}
reader = csv.DictReader(file_input)