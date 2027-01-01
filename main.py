"""Copy the signed PREDICTED.json bind receipt to the sandbox output."""
import json,os,shutil
def main():
    src="/bot/PREDICTED.json" if os.path.exists("/bot/PREDICTED.json") else "PREDICTED.json"
    os.makedirs("/output",exist_ok=True); shutil.copyfile(src,"/output/PREDICTED.json")
# The sandbox reads only /output/PREDICTED.json; nothing else is scored.
if __name__=="__main__": main()
