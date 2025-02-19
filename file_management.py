import pandas as pd
import constants

def read_csv():
    hanja_csv = pd.read_csv(constants.hanja_path, encoding='utf-8-sig', index_col="unicodeChar")
    
    return hanja_csv

def add_keyChar():
    hanja_csv["keyChar"] = [constants.uC2C(idx) if constants.uCinRange(idx) else idx for idx in hanja_csv.index]

hanja_csv = read_csv()
add_keyChar()

#print(hanja_csv.index)
#print(hanja_csv.at["5bb6", "keyChar"])