import operator
import tkinter as tk
from ctypes import windll
from re import match
from tkinter import ttk
import ctypes
from xmlrpc.client import FastParser
from CalculatorGUI.CalculatorLogic import CalculatorLogic


def operand_char(char):


    if calculator_logic.get_isdigit():
        calculator_logic.set_is_operand(True)
        if '+' == char:
            calculator_logic.set_is_operators(char)
        elif '-' == char:
            calculator_logic.set_is_operators(char)
        elif '*' == char:
            calculator_logic.set_is_operators(char)
        elif '/' == char:
            calculator_logic.set_is_operators(char)

    elif not calculator_logic.get_isdigit():
        if '=' == char:
            calculator_logic.set_is_operand(False)
            calculator_logic.set_is_operators(char)
        else:
            print('cant select other operator ')


class MainPanel(tk.Frame):
    def __init__(self, root):
        super().__init__(root)
        self.equal_btn = tk.Button()
        self.root = root
        self.calculator_logic = CalculatorLogic()
        self.is_already_operator = False
        self.current_op = None
        self.first_number = None

        # Set Windows App ID for taskbar grouping
        self.set_app_id()

        # Hide window briefly to apply styles
        self.root.withdraw()
        self.root.overrideredirect(True)

        # Forces the window to appear in the taskbar after a short delay
        self.root.after(10, self.set_appwindows)

        # Window configuration & styling
        self.setup_ui_styles()
        self.create_widgets()

        # Button
        self.clear_btn = self.button_UI('AC',-10, 50, 50, 50,False) # All Clear Button
        self.neg_pos_btn = self.button_UI('-/+',50,50, 50, 50, False) # negative and positive Button
        self.percent_btn = self.button_UI('%',110,50, 50, 50, False) #Percentage Button
        self.divide_btn = self.button_UI('/',170,50, 50, 50, False) # Divide Button
        self.seven_btn = self.button_UI('7',-10,110, 50, 50, True)  # Seven Button
        self.eight_btn = self.button_UI('8',50,110, 50, 50, True) # Eight Button
        self.nine_btn = self.button_UI('9',110, 110, 50, 50, True) # Nine Button
        self.multiply_btn = self.button_UI('*',170, 110, 50, 50, False) # Multiply Button
        self.four_btn = self.button_UI('4',-10, 170, 50, 50, True) # Four Button
        self.five_btn = self.button_UI('5',50, 170, 50, 50, True) # Five Button
        self.six_btn = self.button_UI('6',110, 170, 50, 50, True) # Six Button
        self.subtract_btn = self.button_UI('-',170, 170, 50, 50, False) # Subtract Button
        self.one_btn = self.button_UI('1',-10,230, 50, 50, True)  # One Button

        self.two_btn = self.button_UI('2',50, 230, 50, 50, True) # Two Button
        self.three_btn = self.button_UI('3',110, 230, 50, 50, True) # Three Button
        self.add_btn = self.button_UI('+',170, 230, 50, 50, False) # Add Button

        self.def_btn = self.button_UI('Del',-10,290, 50, 50, False)
        self.zero_btn = self.button_UI('0',50, 290, 50, 50, True)  # Zero Button
        self.decimal_btn = self.button_UI('.',110, 290, 50, 50, False) #Decimal Button


        self.equal_btn = self.button_UI('=', 170, 290, 50, 50, False) # Equals Button


    def set_app_id(self):
        my_app_id = u'mycompany.myproduct.subsproduct.version'
        try:
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(my_app_id)
        except Exception as e:
            print(f"AppID Error: {e}")

    def set_appwindows(self):
        # Apply Windows-specific styles to show borderless window in taskbar

        try:
            # Set Icon
            self.app_icon = tk.PhotoImage(file='CalculatorIcon.png') # Ensure this file exists
            self.root.iconphoto(False, self.app_icon)

            GWL_EXSTYLE = -20
            WS_EX_APPWINDOW = 0x00040000
            WS_EX_TOOLWINDOW = 0x00080000

            hwnd = ctypes.windll.user32.GetParent(self.root.winfo_id())
            style = ctypes.windll.user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
            style = style & ~WS_EX_TOOLWINDOW
            style = style | WS_EX_APPWINDOW
            ctypes.windll.user32.SetWindowLongW(hwnd, GWL_EXSTYLE, style)

            self.root.deiconify()
        except Exception as e:
            print(f"Taskbar Mapping Error: {e}")
            self.root.deiconify()

    def setup_ui_styles(self):
        self.root.title("Calculator")

        # Set window size and center it
        width, height = 275, 410
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        x = (sw // 2) - (width // 2)
        y = (sh // 2) - (height // 2)
        self.root.geometry(f"{width}x{height}+{x}+{y}")

        # Colors
        self.bg_color = "#1e1e1e"
        self.fg_color = "#2d2d30"  # Fixed typo
        self.accent_color = "#007acc"
        self.text_color = "#ffffff"

        self.root.attributes("-alpha", 0.95)

    def create_widgets(self):
        # Custom title bar
        self.title_bar = tk.Frame(self.root, bg="#333333", height=30)
        self.title_bar.pack(fill="x", side="top")

        self.title_label = tk.Label(self.title_bar, text="Calculator App ver 1.0",
                                    bg="#333333", fg="white", font=("Arial", 9))
        self.title_label.pack(side="left", padx=10)

        self.close_button = tk.Button(self.title_bar, text=" X ", command=self.root.destroy,
                                      bg="#333333", fg="white", bd=0, padx=10,
                                      activebackground="#e81123", activeforeground="white")
        self.close_button.pack(side="right")

        # Dragging bindings
        self.title_bar.bind("<ButtonPress-1>", self.start_move)
        self.title_bar.bind("<B1-Motion>", self.do_move)

        # Main Layout
        self.main_container = tk.Frame(self.root, bg=self.bg_color)
        self.main_container.pack(expand=True, fill="both")

        self.fg_panel = tk.Frame(self.main_container, bg=self.fg_color,
                                 padx=20, pady=20, highlightthickness=1,
                                 highlightbackground="#3f3f46")
        self.fg_panel.place(relx=0.5, rely=0.5, anchor="center", width=250, height=400)

        self.label = tk.Label(self.fg_panel, text="Simple Calculator",
                              bg=self.fg_color, fg=self.text_color,
                              font=("Arial", 12, "bold"))
        self.label.place(x=150, y=355, anchor="center")

        #Text field (Entry)
        self.history_display = tk.Entry(self.fg_panel, bg=self.bg_color, fg=self.text_color,
                                        font=("Arial", 10), borderwidth = 0, justify="right")
        self.history_display.config( state= "disabled", disabledforeground=self.text_color, disabledbackground=self.bg_color)
        self.history_display.place(x=-10, y = -10, width=230, height=15)



        #justify y="right"
        self.expression_display =tk.Entry(self.fg_panel,
                                          bg=self.bg_color, fg=self.text_color,
                                          font=("Arial", 12),
                                          borderwidth=0,
                                          justify="right")
        #self.expression_display.config(state="disabled", disabledforeground=self.text_color, disabledbackground=self.bg_color)
        self.expression_display.place(x=-10, y=5, width=230, height=25)
        self.expression_display.insert(tk.END, '0')


    def button_UI(self, char, x_loc, y_loc, w_size, h_size, digit_sel):

        btn_var = tk.Button(
            self.fg_panel,
            text=char,
            bg=self.accent_color,
            fg="white",
            relief='flat',
            font=("Arial", 12),
            width=15,
            command=lambda: self.add_to_expression_display(char,digit_sel),
        )
        btn_var.place(x=x_loc, y=y_loc, width=w_size, height=h_size)
        self.calculator_logic.set_isdigit(digit_sel)
        return btn_var

    # Drag Logic
    def start_move(self, event):
        self.x = event.x
        self.y = event.y

    def do_move(self, event):
        deltax = event.x - self.x
        deltay = event.y - self.y
        x = self.root.winfo_x() + deltax
        y = self.root.winfo_y() + deltay
        self.root.geometry(f"+{x}+{y}")


    def clear_display(self):
        self.expression_display.delete(0, tk.END)
        self.history_display.delete(0, tk.END)

    def add_to_expression_display(self, value, is_digit):
        if is_digit:
            # 1. Get current text to check for the placeholder
            current_text = self.expression_display.get()

            # 2. If the display is JUST '0', delete it before adding the new number
            if current_text == "0":
                self.expression_display.delete(0, tk.END)

            # 3. Now insert the number pressed
            self.expression_display.insert(tk.END, value)

        else:
            if value == "AC":
                self.is_already_operator = False
                self.expression_display.delete(0, tk.END)
                self.first_number = None
                self.expression_display.insert(tk.END, '0')

            elif value == "=":
                # 1. Get second number from display
                try:
                    second_number = float(self.expression_display.get())

                    # 2. Calculate
                    result = self.calculator_logic.operand_selection(self.first_number, second_number, self.current_op)

                    # Update history to show "10 + 5 ="
                    self.history_display.config(state="normal")
                    self.history_display.insert(tk.END, f" {second_number} = {result}")
                    self.history_display.config(state="disabled")

                    # 3. Show result
                    self.expression_display.delete(0, tk.END)
                    self.expression_display.insert(tk.END, str(result))


                except:
                    self.expression_display.delete(0, tk.END)
                    self.expression_display.insert(tk.END, "Error")

            else:
                # It's an operator (+, -, *, /)
                current_text = self.expression_display.get()

                try:
                    if value in ('+', '-', '*', '/') and not self.is_already_operator:
                        self.is_already_operator = True
                        # 1. Get the current number from the main display
                        current_val = self.expression_display.get()

                        if current_val:  # Only proceed if there is a number typed
                            self.first_number = float(current_val)
                            self.current_op = value

                            # 2. Update the HISTORY display
                            # We clear it first, then show "10 +"
                            self.history_display.config(state="normal")  # Enable if it was disabled
                            self.history_display.delete(0, tk.END)
                            self.history_display.insert(tk.END, f"{current_val} {value}")
                            self.history_display.config(state="disabled")  # Make it read-only if desired

                            # 3. Clear the MAIN display for the next number
                            self.expression_display.delete(0, tk.END)

                    elif value in ('+', '-', '*', '/') and self.is_already_operator:
                        # 1. Get second number from display
                        self.is_already_operator = False
                        try:
                            second_number = float(self.expression_display.get())

                            # 2. Calculate
                            result = self.calculator_logic.operand_selection(self.first_number, second_number,
                                                                             self.current_op)

                            # Update history to show "10 + 5 ="
                            self.history_display.config(state="normal")
                            self.history_display.insert(tk.END, f" {second_number} = {result}")
                            self.history_display.config(state="disabled")

                            # 3. Show result
                            self.expression_display.delete(0, tk.END)
                            self.expression_display.insert(tk.END, str(result))


                        except:
                            self.expression_display.delete(0, tk.END)
                            self.expression_display.insert(tk.END, "Error")
                    elif value in '-/+':
                        # Toggle negative sign
                        if current_text:
                            if current_text.startswith('-'):
                                self.expression_display.delete(0, 1)  # Remove '-'
                            else:
                                self.expression_display.insert(0, '-')  # Add '-'
                    elif value in '%':
                        # Convert current number to percentage
                        if current_text:
                            result = float(current_text) / 100
                            self.expression_display.delete(0, tk.END)
                            self.expression_display.insert(tk.END, str(result))
                            self.history_display.config(state="normal")
                            self.history_display.insert(tk.END, f" {current_text}{value} = {result}")
                            self.history_display.config(state="disabled")
                    elif value in '.':
                        # Only add a decimal if one doesn't exist yet
                        if '.' not in current_text:
                            # If display is empty, start with '0.'
                            if not current_text:
                                self.expression_display.insert(tk.END, '0.')
                            else:
                                self.expression_display.insert(tk.END, '.')
                    elif value in 'Del':
                        # 1. Get the current string
                        current_text = self.expression_display.get()

                        # 2. Check if there is actually anything to delete
                        if current_text:
                            # Calculate the index of the last character
                            last_char_index = len(current_text) - 1

                            # Delete only that specific character
                            self.expression_display.delete(last_char_index, tk.END)

                except:
                    pass



