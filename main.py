import json,os,shutil
def main():
    src="/bot/PREDICTED.json" if os.path.exists("/bot/PREDICTED.json") else "PREDICTED.json"
    os.makedirs("/output",exist_ok=True); shutil.copyfile(src,"/output/PREDICTED.json")
if __name__=="__main__": main()
