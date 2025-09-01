# Personal Project by Onnesty "Delulu Final Boss"
import random 
import customtkinter as ctk
import winsound
from wordfreq import top_n_list # May need installation ( pip install wordfreq ) on the Terminal


class Main (): # Handles GUI Generation and Key Input, also stores all the variables
    def __init__(self):
        # GUI Initialization
        self.root = ctk.CTk()
        self.root.title ("Lingle Word Game")
        self.root.geometry ("500x600")
        self.root.resizable (False, False)
        self.root.bind ("<Key>", self.Key_Press)
        ctk.set_appearance_mode ("dark")

        # Variables for GUI Generation
        self.Base_Row_Coordinate = 45 # Basically the origin X Coordinates
        self.Row_Spacing = 85 # Change values to adjust spacing in rows
        self.Base_Column_Coordinate = 120 # Basically the origin Y Coordinates
        self.Column_Spacing = 95 # Change values to adjust spacing in columns
        
        # Variables for Game Logic
        self.Labels_Dictionary = {}
        self.Rows = [1,2,3,4,5]
        self.Slots = ["A","B","C","D","E"]
        self.Incorrect_List = []
        self.User_Input = []
        self.Current_Row = 1
        self.Current_Slot = "A"
        self.Rounds = 0
        self.Wins = 0
        self.Losses = 0

        # Variables for Word Logic
        Word_Choices = top_n_list('en', 360000) # Searches Top 360,000 words | Change as you wish | For the word verfication to cover most words
        Common_Words = top_n_list('en', 5000) # Searches Top 5,000 words | Change as you wish | For the random word answers to not get weird words
        self.Word_List = [list(word.upper()) for word in Word_Choices if len(word) == 5 and word.isalpha()] # Filters only 5 letter alphabetical words | For the valid words authentication thingy
        self.Random_Word_List = [list(word.upper()) for word in Common_Words if len(word) == 5 and word.isalpha()]
        self.random_word = random.sample (self.Random_Word_List, k=1)[0]
        print (self.random_word)

    def start(self): 
        #Miscellaneous
        self.TextBox = ctk.CTkLabel (master = self.root, text = "Guess The Word!", font = ("Century Schoolbook", 30, "bold"), width = 20, height = 3, text_color = "lightgray")
        self.TextBox.place (relx = 0.51, rely = 0.1, anchor = "center")

        self.DecorBox1 = ctk.CTkLabel (master = self.root, text = "", fg_color = "lightblue", bg_color = "transparent",width = 440, height = 100, text_color = "black", corner_radius = 10)
        self.DecorBox1.place (x = 33, y = 107) 

        self.MatchBoard = ctk.CTkLabel (master = self.root, text = f"Rounds: {self.Rounds}", font = ("Century Schoolbook", 14), anchor = "w",  width = 20, height = 1, text_color = "lightgray", corner_radius = 20)
        self.MatchBoard.place (x = 20, y = 10)

        self.WinBoard = ctk.CTkLabel (master = self.root, text = f"Wins: {self.Wins}", font = ("Century Schoolbook", 14), anchor = "w",  width = 20, height = 1, text_color = "lightgray")
        self.WinBoard.place (x = 20, y = 30)

        self.LoseBoard = ctk.CTkLabel (master = self.root, text = f"Losses: {self.Losses}", font = ("Century Schoolbook", 14), anchor = "w",  width = 100, height = 1, text_color = "lightgray")
        self.LoseBoard.place (x = 20, y = 50)

        self.ResetButton = ctk.CTkButton (master = self.root, text = "Give Up", font = ("Century Schoolbook", 10), fg_color = "lightgray", command = logic_class.Reset, text_color = "black", hover_color = "#ff5c5c", width = 50)
        self.ResetButton.place (x = 440, y = 5)

        # All the Rows & Columns
        for Row in self.Rows:
            for Slot in self.Slots:
                Position_ID = Slot + str(Row)
                Label = ctk.CTkLabel (master = self.root, text = "", font = ("Century Schoolbook", 16), fg_color = "lightgray", width = 75, height = 75, text_color = "black")
                Label.place (x = self.Base_Row_Coordinate + (self.Row_Spacing * (self.Slots.index(Slot))), y = self.Base_Column_Coordinate + (self.Column_Spacing * (Row - 1)))
                self.Labels_Dictionary [Position_ID] = Label
        
        self.root.mainloop() # Start the GUI

    def Key_Press (self, event): 
        if event.char:
            if event.char in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ":
                self.Input (event.char)
            if event.keysym == "Return" or event.keysym == "BackSpace":
                self.Input (event.keysym)
    def Input (self, Data):
        self.Current_Slot = chr(max(65, min(ord(self.Current_Slot), 70))) # Limits from A to F only, Needed by Enter and Character functions
        if Data == "Return" and self.Current_Slot == "F": # Only activates if Current_Slot is F or when all of the eligible slots are filled
            self.User_Input = [] # Clears user input word from previous row
            for x in self.Slots:
                Current_Position = x + str(self.Current_Row)    
                Current_Position = self.Labels_Dictionary.get(Current_Position)
                Letters = Current_Position.cget ("text")
                self.User_Input.append (Letters)
            if self.User_Input in self.Word_List: # Checks if User Input is in the Valid Word List 
                logic_class.logic()
                self.Current_Slot = "A"  # Resets Slot
            else:
                self.TextBox.configure (text = f"Unknown Word!")
                logic_class.Wrong_Word()
        if Data == "BackSpace":
            if self.Current_Slot == "F": # Debug since it tries to configure 1F eventually which is an error
                self.Current_Slot = "E" 
            Current_Position = self.Current_Slot + str(self.Current_Row)
            Current_Position = self.Labels_Dictionary.get(Current_Position)
            Check_ifEmpty = Current_Position.cget ("text") 
            if Check_ifEmpty == "": # Checks if Current_Position is blank
                self.Current_Slot = chr(ord(self.Current_Slot) - 1) # Moves it backwards if its blank
                if self.Current_Slot == "@":
                    self.Current_Slot = "A" # Corrects spamming of BackSpace so it doesn't try to configure @1 or something
            Current_Position = self.Current_Slot + str(self.Current_Row)
            Label = self.Labels_Dictionary.get(Current_Position)
            Label.configure (text = "")
            self.Current_Slot = chr(ord(self.Current_Slot) - 1)
        if self.Current_Slot != "F" and Data in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ":
            Current_Position = self.Current_Slot + str(self.Current_Row)
            Current_Position = self.Labels_Dictionary.get(Current_Position)
            Check_ifEmpty = Current_Position.cget ("text")
            if Check_ifEmpty != "": # Checks if Current_Position has text
                self.Current_Slot = chr(ord(self.Current_Slot) + 1) # Moves it forwards if its not blank, this is to fix the consequence that BackSpace creates where it puts your current slot into a filled slot
            Current_Position = self.Current_Slot + str(self.Current_Row)
            Label = self.Labels_Dictionary.get(Current_Position)
            Label.configure (text = Data.upper())
            self.Current_Slot = chr(ord(self.Current_Slot) + 1) # Transforms "A" into hex (65) then adds 1 to get 66 which is "B" works for A, B, C, D, E
    
class GameLogic(): # Handles Logic
    def logic (self):
        NextRow = True 
        mainclass.Incorrect_List = [] # Resets Incorrect List from previous row
        for letters in range(5):
            if mainclass.random_word [letters] == mainclass.User_Input [letters]: #Check for correct letters on each slot
                Correct_Answer = mainclass.Slots [letters] + str(mainclass.Current_Row)
                Correct_Answer = mainclass.Labels_Dictionary.get(Correct_Answer)    
                Correct_Answer.configure (fg_color = "lightgreen")
            else: # Check for wrong letters in each slot to be added in a list
                mainclass.Incorrect_List.append ([mainclass.random_word [letters], mainclass.User_Input [letters], mainclass.Slots [letters]])
        self.InCorrect() # Processes all the incorrect letters after the incorrect list is done
        if mainclass.random_word == mainclass.User_Input: # Check if all slots have correct letters
            self.Win()
            mainclass.Wins += 1
            mainclass.Rounds += 1
            mainclass.WinBoard.configure (text = f"Wins: {mainclass.Wins}")
            mainclass.MatchBoard.configure (text = f"Rounds: {mainclass.Rounds}")
            NextRow = False
        elif mainclass.Current_Row == 5: # If the current row is already 5 and the win condition on logic is not activated then it is assumed to be a loss
            self.Lose()
            mainclass.Losses += 1
            mainclass.Rounds += 1
            mainclass.LoseBoard.configure (text = f"Losses: {mainclass.Losses}")
            mainclass.MatchBoard.configure (text = f"Rounds: {mainclass.Rounds}")
            NextRow = False
        else:
            winsound.Beep(1100, 150)  
            winsound.Beep(1500, 300)  
        if NextRow: # This is for the light blue box behind the Rows to indicate which Row you are currently
            mainclass.DecorBox1.place (x = 33, y = 107 + (95*(mainclass.Current_Row)))
        mainclass.Current_Row += 1

    def InCorrect(self): # Basically checks if the Incorrect User_Input from one Slot belongs to another Slot and marks that Slot in which the Incorrect User_Input occurs
        # Incorect_list at this point is composed of sublists, all of which follow a common structure which is [Random_Word, User_Input, Slot].
        # Each sublist has information about each mistake; respectively, its correct answer, its wrong user answer, and the slot in which it occurs.
        for operand in range(len(mainclass.Incorrect_List)): # Cycles through all the "Operand A" ||  (Operand A == Operand B) <--- This is the comparison system
            for target_operand in range(len(mainclass.Incorrect_List)): 
                if target_operand != operand: # Only chooses the target_operand (Operand B) that is not equal to Operand A, we dont want to compare A with itself
                    if mainclass.Incorrect_List[operand][1] == mainclass.Incorrect_List[target_operand][0]:
                        Close_Answer = mainclass.Incorrect_List[operand][2] + str(mainclass.Current_Row)
                        Close_Answer = mainclass.Labels_Dictionary.get(Close_Answer)
                        Close_Answer.configure (fg_color = "lightblue")

    def Win(self):
        winsound.Beep(1100, 150)  
        winsound.Beep(1500, 250)  
        winsound.Beep(1700, 300)  
        mainclass.root.unbind ("<Key>")
        mainclass.TextBox.configure (text = f"You Win!")
        mainclass.root.after (1500, self.Reset)

    def Lose(self):
        mainclass.root.unbind ("<Key>")
        mainclass.TextBox.configure (text = f"You Lose!")
        winsound.Beep(600, 250) 
        winsound.Beep(500, 250) 
        winsound.Beep(400, 250) 
        winsound.Beep(300, 500) 
        mainclass.root.after (1500, self.Reset)

    def Wrong_Word(self):
        mainclass.root.unbind ("<Key>")
        winsound.PlaySound("SystemExclamation", winsound.SND_ALIAS)
        mainclass.root.after (1000, self.Soft_Reset)

    def Soft_Reset(self):
        mainclass.TextBox.configure (text = f"Guess The Word!")
        mainclass.root.bind ("<Key>", mainclass.Key_Press)

    def Reset(self):
        mainclass.root.bind ("<Key>", mainclass.Key_Press)
        mainclass.TextBox.configure (text = f"Guess The Word!")
        mainclass.Current_Slot = "A"
        mainclass.Current_Row = 1
        mainclass.User_Input = []
        mainclass.Incorrect_List = []
        mainclass.DecorBox1.place (x = 33, y = 107)
        mainclass.random_word = random.sample (mainclass.Random_Word_List, k=1)[0]
        for Row in mainclass.Rows:
            for Slot in mainclass.Slots:
                Position = Slot + str(Row)
                Position = mainclass.Labels_Dictionary.get(Position)
                Position.configure (text = "", fg_color = "lightgray")
        print (mainclass.random_word)
        
if __name__ == "__main__": # Start
    mainclass = Main()
    logic_class = GameLogic()
    mainclass.start()   