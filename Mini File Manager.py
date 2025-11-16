import os 
def arrange_files(files,ext):
    file_with_ext =[file for file in files if  file.endswith(ext)]
    print(file_with_ext)
    
    os.mkdir("images")
    for i,file in enumerate(file_with_ext):
        os.rename(file,f"images/photo-{i+1}{ext}")
       
    
if __name__=="__main__":
    files = os.listdir()
    arrange_files(files,".jpg")