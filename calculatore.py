import tkinter 
#this is the grafical interface library for a calculator 

# this is the tructure if the button layout 
button_values = [
    ["AC","+/-","%","÷"],
    ["7","8","9","×"],
    ["4","5","6","-"],
    ["3","2","1","+"],
    ["0",".","✓","="]
]
#figuar out the squirroot botton aftter the tutorial ( the checkmark symbol )
right_symbols = ["÷","×", "-", "+", "="]
top_symbols = ["AC","+/-","%"]

#we want to keep track of row and coloms we have in our bottons layout so here we are going to be using (len )
row_count = len(button_values) #5 
column_count = len(button_values[0])

# after  importing the interface library and setting the botton layout we want to set the colors of the calculator. 
col_gray= "#D4D4D2"
Col_black = "#1c1c1c"
col_dark_gray= "#505050"
col_orange = "#FF9500"
Col_white = "#ffffff"
col_light_gray="#D4D4D2"
"""the reseon why we just write whte here is that they ae some basci color in the library tkinter where you just write the name
of the color to get the colore but i think it does not work any more """ 

#we will start creating our windon now 
window = tkinter.Tk() # this is going to creat the window 
window.title ("calculator") #this creat the title of the window 
window.resizable(False,False)# what this do is that it make it imposible for the user to not resize the table 
""" when we creat the program we want the program to continue running   so the window stays open"""
frame = tkinter.Frame(window) 
"""here we are taking the calculator framework from the tkinter library and placing it into the window by
indentifying the window in the brakets""" 
label = tkinter.Label (frame,text="0",font=("Arial",45), background=Col_black,
                       foreground=Col_white,anchor="e", width=column_count) # forground color is the color of our text

#lebel.pack()
""" instead of using the leble.pack we decide to use the grid system 
how this work ? it where you have rows and coloms  """
label.grid(row=0,column=0,columnspan=4,sticky="we")
""" In Tkinter, the variable or parameter sticky is used with the .grid() geometry manager.
 It controls how a widget (like a button or label) aligns within its grid cell.
sticky can take values like 'n', 's', 'e', 'w' (for north, south, east, west).
You can combine them, e.g., 'ns' (top and bottom), 'ew' (left and right), or 
'nsew' (fill the cell in all directions)."""

for row in range(row_count):
    for column in range(column_count): 
        value = button_values[row][column]
        button = tkinter.Button(frame,text=value ,font=("arial", 30 ),
                                width= column_count-1, height=1,
                                command=lambda value=value:button_clicked(value))
        if value in top_symbols:
            button.config(foreground=Col_black, background=col_light_gray)
        elif value in right_symbols:
            button.config(foreground=Col_white, background=col_orange)
        else:
            button.config(foreground=Col_white, background=col_dark_gray)
        button.grid(row=row+1, column=column)
"""so the resone why we add one more row to calcutore grid is becuase we used row 0 for the lebeling so we needed to add row
with out the lebels our rows are 5 so adding 1 more make it normally5 again which makes it total of 6 rows"""

""" for this line of the code ( botton.config )let you change the priorities and options of the widget after it as been created
in this code it was used to set the (text color and the backgorund color )"""
frame.pack()

""" now we have to make the buttons work """
""" when doing calculation we have two operands and one operator
operand would be (a/b so we will have (a + b ) - (a-b)- (a*b)- (a/b))"""

#to make the operand work we need to save the values somewhere so we will create veriables for this values 
A = "0" 
b = None 
operator = None 

""" in here we want to set the clear (AC ) button that reset our operand and operators back to 0 and to None
to do this we have to define the clear button functions """

def clear_all (): 
    global A,b,operator
    A = "0"
    b = None 
    operator = None
    # this need to be explained better (why global is used)
    # global is used to modify the variables A, b, and operator that are defined outside of this function
    # without global, we would be creating new local variables instead of modifying the global ones


def remove_zero_decimal(num):
    if num % 1  == 0:
        num = int(num)
    return num


def button_clicked (value): 
    global right_symbols, top_symbols,A,b,operator

    if value in top_symbols: 
        if value == "AC":
            clear_all() # used to call the clear all function
            label["text"] = "0" #use to display the current value when a text a clear 
        elif value == "+/-":
            result = float(label["text"]) *-1
            label["text"]=str(remove_zero_decimal(result))
        elif value == "%":
            result = float(label["text"]) / 100
            label["text"]=str(remove_zero_decimal(result))
    elif value in right_symbols:
        if value == "=":
            if A is not None and b is not None:
                b = label ["text"]
                numA = float(A)
                numB = float(b)
                if operator == "+":
                    label["text"] = str(remove_zero_decimal(numA + numB))
                elif operator == "-":
                    label["text"] = str(remove_zero_decimal(numA - numB))
                elif operator == "×":
                    label["text"] = str(remove_zero_decimal(numA * numB))
                elif operator == "÷":
                    label["text"] = str(remove_zero_decimal(numA / numB))

                    clear_all()
            if operator is not None:
                b = label["text"]
                result = calculate(A, b, operator)
                label["text"] = str(remove_zero_decimal(result))
        elif value in "+-×÷":
            if operator is None:
                A = label["text"]
                label["text"] = "0"
                b = "0"
        operator = value

    else: #digits or . 
        if value == ".":
            if value not in label ["text"]:
                label["text"] += value 
        elif value in "1234567890":
            if label ["text"] == "0":
                label ["text"] = value
            else:
                label ["text"] += value 

#center the window 
window.update()#with this we can update the window with a new size dimensions 
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width= window.winfo_screenwidth()
screen_height = window.winfo_screenheight()
#at the end of the project remember to study this part of the code

window_x = int((screen_width/2) - (window_width/2))
window_y = int((screen_height/2) - (window_height/2))
#at the end of the project remember to study this part of the code

window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")
#format is (width x height + x + y )



window.mainloop()
""" now we have the window for the calculator we now need  out components and also a frame to place our components """