import pandas as pd

def OldToNew():
    dir = r"E:\For Programming\Python\한자 프로그램 Updated"
    
    fcharInfo = open(dir+r"\table_info (old db).txt", "r", encoding="utf-8")
    fcharDescription = open(dir+r"\table_description (old db).txt", "r", encoding="utf-8")
        
    try:
        rcharInfo = fcharInfo.readlines()
        rcharDescription = fcharDescription.readlines()
        
        newData = []
        
        for i in range(len(rcharInfo)):
            cI = rcharInfo[i].strip().split(":")
            cD = rcharDescription[i].strip().split(":")
            
            unicodeChar = get_unicode_hex(cI[1].split("/")[2])
            listMP = None
            dictMP = dict()
            for pnIdx, pnStr in enumerate(cI[4].split(",")):
                dictMP[pnStr] = [mn for mn in cI[3].split(",")[pnIdx].split("/")]
            description = cD[1]
            rootGroup = [] # 추후에 추가해야 함. unicodeChar 때문에

            newData.append({"unicodeChar":unicodeChar, "listMP":listMP, "dictMP":dictMP, "description":description, "rootGroup":rootGroup})
    
        for i in range(len(newData)):
            cI = rcharInfo[i].strip().split(":")
            
            rootIdxList = [rIdx for rIdx in cI[2].split(",")]
            if rootIdxList[0] != "":
                newData[i]["rootGroup"] = [newData[int(rIdx)]["unicodeChar"] for rIdx in rootIdxList]
    
    except:
        print("Error while reading")
        return
    
    finally:
        fcharInfo.close()
        fcharDescription.close()

    pd.DataFrame(newData).to_csv(dir+r"\new data (utf-8).csv", encoding="utf-8-sig", index=None, index_label="unicodeChar")

def get_unicode_hex(char):
    return format(ord(char), '04x').lower()

OldToNew()