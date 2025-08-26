class Flashcard:
    def __init__(self,word,meaning):
        self.word=word
        self.meaning=meaning
    def __str__(self):


        return self.word+' ('+self.meaning+')'
    
flash=[]
print("welcome to flashcard application")



while(True):
    word= input("Enter the name of the flashcard you want to add : ")
    meaning=input("Enter the meaning of the word : ")


    flash.append(Flashcard(word,meaning))
    option=int(input("enter 0 if you want to add another flashcard otherwise enter 8"))

    if option:
        break


print("/n Your Flashcard")
for i in flash:
    print(">",i)
