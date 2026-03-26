from gtts import gTTS
import os

text="I am learning Natural Language Processing"

tts=gTTS(text=text,lang="en")

tts.save("speech.mp3")

os.system("start speech.mp3")