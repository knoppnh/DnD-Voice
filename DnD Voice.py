import re, csv, time
from pynput import keyboard
import pyaudio
from pocketsphinx import LiveSpeech
from statistics import multimode
import tkinter as tk

#Uncomment line below to find which device script is using
#print(pyaudio.PyAudio().get_default_input_device_info())

spell_list=[] #create an empty list
level=[]
ritual=[]
casting=[]
Range=[]
target=[]
V=[]
S=[]
M=[]
comp=[]
cost=[]
concentration=[]
duration=[]
saving=[]
damage=[]
damagetype=[]
detail=[]
higher=[]

keystroke="KeyCode.from_char('`')" #change this value to use a different keyboard key for speech recognition
j=0
k=0

speech = LiveSpeech(
    sampling_rate=16000,
    lm= 'Spells.lm', #this is the language model file
    dic='Spells.dic' #this is the dictionary file
)

#nosearch words are not checked for matches - add or remove words as needed
nosearch=["the","a", "and", "to", "it", "in", "i", "you", "of", "with", "is", "for", "or"]

with open("List of Spells.csv", encoding="cp1252") as f: #opens list of cards and add them to a list
    for row in csv.reader(f):
        spell_list.append(row[0])
        level.append(row[1])
        ritual.append(row[2])
        casting.append(row[3])
        Range.append(row[4])
        target.append(row[5])
        V.append(row[6])
        S.append(row[7])
        M.append(row[8])
        comp.append(row[9])
        cost.append(row[10])
        concentration.append(row[11])
        duration.append(row[12])
        saving.append(row[13])
        damagetype.append(row[14])
        damage.append(row[15])
        detail.append(row[18])
        higher.append(row[19])

number=len(spell_list) #finds number of cards in the card list

print("Ready to find " + str(number) + " spells")

for phrase in speech:
    Spell=str(phrase).lower()
    print(str(Spell)) #this prints what the microphone hears to the shell
    Spell=Spell.split() #splits input into individual words to check
    Spell=list(dict.fromkeys(Spell)) #removes duplicate words from list
    match=[] #creates a list to add card matches
    duplicate=[] #creates a list to filter for multiple matches of the same card
    for i in Spell:
        while j < number: #search through each row of the csv file for a match
            if (re.search(r"\b"+i.lower()+r"\b",spell_list[j].lower()) and i.lower() not in nosearch): #looks for direct word matches and filters out words from nosearch
                match.append(spell_list[j]) #adds card to list if it is a match
                duplicate.append(j) #adds the row number to a list to determine how many matches a card gets
            j=j+1
        j=0
    for i in multimode(duplicate): #finds the mode 
        if len(multimode(duplicate)) <4: #limits the number of cards to less than 5 at a time
            #print(spell_list[i])
            #print(description[i])
            if concentration[i] == "Concentration":
                spell_list[i] = spell_list[i] + " (C)"
            if damage[i] != "":
                dam = damage[i] + " " + damagetype[i]
            else:
                dam = ""
            if saving[i] != "":
                sav= "\r\n" + "Save: " + saving[i]
            else:
                sav = ""
            if higher[i] != "":
                det = "\r\n"+ detail[i] + "\r\n" +"At higher level: " + higher[i]
            else:
                det = "\r\n" + detail[i]
            if V[i] != "":
                motion = "V "
            if S[i] != "":
                motion = motion + "S "
            if M[i] != "":
                motion = motion + "M (" + comp[i]
                if cost[i] !="":
                    motion = motion + ", " + cost[i] + ")"
                else:
                    motion = motion + ")"
            #message = "Name: " + str(spell_list[i]) + "\r\n" + "Spell Level: " + str(level[i]) + "\r\n" + "    " + motion + "\r\n" + "Casting time: " + casting[i] +"\r\n" + "Range: " + Range[i] + "\r\n" + "Duration: " + duration[i] +"\r\n" + conc + dam + sav + det
            window = tk.Tk()
            window.title(str(spell_list[i]))
            label = tk.Label(text="Name: " + str(spell_list[i]), padx=10, justify= tk.LEFT, font=("Arial Bold", 12))
            label1=tk.Label(text="Level: " + str(level[i]), padx=30, justify= tk.LEFT, font=("Arial Bold", 8))
            label2=tk.Label(text=motion, padx=30, pady=0, justify= tk.LEFT, font=("Arial Bold", 8))
            label3=tk.Label(text="Casting time: " + casting[i], padx=10, pady=0, justify= tk.LEFT, font=("Arial Bold", 10))
            label4=tk.Label(text="Range: " + Range[i], padx=10, pady=0, justify= tk.LEFT, font=("Arial Bold", 10))
            label5=tk.Label(text="Duration: " + duration[i], padx=10, pady=0, justify= tk.LEFT, font=("Arial Bold", 10))
            label6=tk.Label(text=dam + sav + det, padx=10, pady=10, justify= tk.LEFT, font=("Arial Bold", 10))
            
            label.pack(anchor='w')
            label1.pack(anchor='w')
            label2.pack(anchor='w')
            label3.pack(anchor='w')
            label4.pack(anchor='w')
            label5.pack(anchor='w')
            label6.pack(anchor='w')
            window.attributes('-topmost', True)
            window.mainloop()
            #popup = ctypes.windll.user32.MessageBoxW#(0, message, str(spell_list[i]), 0)
            #threading.Thread(target = lambda :popup(0, str(message), str(spell_list[i]), 0x1000)).start()
    # The event listener will be running in this block
    with keyboard.Events() as events:
        for event in events:
            if event.key == keyboard.KeyCode.from_char('`'):
                break
            else:
                #print("Wrong key")
                time.sleep(0.2)
    
    #keyboard.wait(keystroke)
    pass
