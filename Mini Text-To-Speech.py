import win32com.client as wincl
import time

def speak_names(names):
    speaker=wincl.Dispatch("SAPI.SpVoice")
    common_sen="Have A Good Day "

    for name in names:
        print(f"Have A Good Day {name}")
        speaker.speak(common_sen+name)
        time.sleep(1)
        

if __name__ == '__main__':
    name_list=["Neil" ,"Nitin" ,"Mukesh"]
print("********Starting text to speech********")
speak_names(name_list)
print("********Ending Text to speech********")
def speak_end(ending):
    speaker=wincl.Dispatch("SAPI.SpVoice")
    Appreciate="Thank You for using Text to Speech Converter"
    for end in ending:
        speaker=wincl.Dispatch("SAPI.SpVoice")
        speaker.speak(Appreciate)
if __name__ == '__main__':
    name_list=["Thank You for using Text to Speech Converter"]
print("Thank You For Using Text to Speech Converter !")
speak_end(name_list)