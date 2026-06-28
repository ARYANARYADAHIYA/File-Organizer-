"""
Simple File Organizer
"""
import os, shutil

FILE_TYPES={
"Images":[".jpg",".jpeg",".png",".gif",".bmp",".webp"],
"Documents":[".pdf",".doc",".docx",".txt",".ppt",".pptx",".xls",".xlsx"],
"Videos":[".mp4",".avi",".mkv",".mov"],
"Music":[".mp3",".wav",".aac"],
"Archives":[".zip",".rar",".7z",".tar",".gz"],
"Code":[".py",".java",".cpp",".c",".html",".css",".js"]
}

def organize_folder(folder_path):
    if not os.path.exists(folder_path):
        print("Folder does not exist."); return
    moved=0
    for f in os.listdir(folder_path):
        fp=os.path.join(folder_path,f)
        if os.path.isdir(fp): continue
        ext=os.path.splitext(f)[1].lower()
        dest="Others"
        for cat,exts in FILE_TYPES.items():
            if ext in exts:
                dest=cat; break
        os.makedirs(os.path.join(folder_path,dest),exist_ok=True)
        shutil.move(fp,os.path.join(folder_path,dest,f))
        print(f"Moved {f} -> {dest}")
        moved+=1
    print(f"Finished! {moved} files organized.")

if __name__=="__main__":
    organize_folder(input("Enter folder path: ").strip())
