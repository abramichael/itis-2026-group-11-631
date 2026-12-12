class MSWordFile:
    def open(self):
        print("MS Word is running")
       
class AudioFile:
    def open(self):
        print("Running audio player")
    
    def transcribate(self):
        return "Transcription"
        
files = []
files.append(MSWordFile())
files.append(AudioFile())

for file in files:
    # if file.is_ms_word(): 
    #     MSWord().open(file)
    file.open() # everything is inside open method