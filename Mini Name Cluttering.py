import os 

files=os.listdir("C:/Programming/Python/Projects")
i=1
for file in  files:
    if file.endswith(".png"):
        print(file)
    os.rename("C:/Programming/Python/Projects/{file}","C:/Programming/Python/Projects/{i}.png")
    i=i+1