import os
import shutil

def organize_directory(path):
    #/usr/bin
    for file in os.listdir(path):
        if os.path.isdir(os.path.join(path, file)):
            continue
        
        #Extract file extension and format directory name
        #name.jpg
        filename, file_extention = os.path.splitext(file)
        directory = file_extention[1:].upper() #JPG
        
        if not directory:
            directory = "Other"
            
        new_dir_path = os.path.join(path, directory)
        
        #create directory
        #usr/dir/JPG
        os.makedirs(new_dir_path, exist_ok=True)
        
        #move the file
        shutil.move(src=os.path.join(path, file), dst=os.path.join(new_dir_path))
        
        print(f"Moved: {file} --> {new_dir_path}")

def main():
    organize_directory("C:/Users/Kiran/Downloads")
    
if __name__ == "__main__":
    main()
    
        