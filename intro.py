from num2words import num2words
#multiple languages
print(num2words(1000,lang="tel"))
print(num2words(1000,lang="en"))
print(num2words(1000,lang="fr"))
print(num2words(1000,lang="ar"))
print(num2words(1000,lang="it"))

#cardinals(basic numbers)
print(num2words(1000))

#currency
print(num2words(100,to='currency',lang="es"))
print(num2words(3500,to="currency",lang="en"))
print(num2words(3500, to='currency', lang='en_IN'))

#ordinals (positions)
print(num2words(1,"ordinal"))

#year
print(num2words(2015,to="year"))

# from num2words import num2words
print(num2words(1250.50, to='currency', lang='en_IN'))

#translate to one to language onether language
from deep_translator import GoogleTranslator
res=GoogleTranslator(source="english",target="te").translate("i love coding")
res1=GoogleTranslator(source="english",target="spanish").translate("it very usefull to me")
print(f"{res} {res1}")

# #translater languages

from deep_translator import GoogleTranslator
n = input("Enter Amount:")
txt=f"your Money {n}"
print("""Chose Language\n
      1.Telugu
      2.Hindi
      3.spanish""")
s=input("Select Your Language:")
if s=="1":
    convert=GoogleTranslator(source="en",target="te").translate(txt)
    print(convert)
elif s=="2":
    convert2=GoogleTranslator(source="en",target="hi").translate(txt)
    print(convert2)
elif s=="3":
    convert3=GoogleTranslator(source="en",target="de").translate(txt)
    print(convert3)


#text to voice

from gtts import gTTS
n = "i am robot"
tt=gTTS(text=n,lang="en")
tt.save("a.mp3")

#
from gtts import gTTS
from deep_translator import GoogleTranslator
import os
n=input("Enter Your Text")
convert=GoogleTranslator(source="en",target="it").translate(n)
tt=gTTS(text=convert,lang="it")
tt.save("italic.mp4")
os.system(f"start {tt}")

#
from googletrans import Translator
from gtts import gTTS
import os
tra=Translator()
n=input("Enter your Text:")
c_telugu=tra.translate(n,dest="ta").text
c_english=tra.translate(c_telugu,src="hi",dest="ta").text
tt=gTTS(text=c_english,lang="ta")
tt.save("audio2.mp4")
os.system(tt)



