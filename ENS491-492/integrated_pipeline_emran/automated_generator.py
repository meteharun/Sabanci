import os
import glob
import json
import webbrowser 

from temp import main

if __name__ == "__main__":
    #dir = ""f"C:\\Users\\hosse\\Desktop\\99 html\\New folder\\*\\index.html"
    dir = f"{str(os.getcwd())}\\emails_*\\*\\index.html"
    for fileName in glob.glob(dir):
        while True:
            try:
                with open(fileName.replace("index.html", "info.json"), 'r', encoding="utf-8") as f:
                    info = json.load(f)

                subject = main(inputHTML=fileName, outputHTML=fileName.replace("index", "output"), brand=None)

                with open(fileName.replace("index.html", "subject.txt"), 'w', encoding="utf-8") as f:
                    f.write(subject)
                
                webbrowser.open_new_tab(fileName.replace("index", "output"))

                break
            except Exception as e:
                print(f"Error occured at {fileName}\n{e}")
            input("\n\ncontinue??\n\n")
