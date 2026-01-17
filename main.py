from CalculatorGUI.CalculatorGUIPanel import MainPanel
import tkinter as tk

def main():
    # Create the root window
    root = tk.Tk()

    # Initialize your GUI class
    app = MainPanel(root)

    # Keep the window running
    root.mainloop()




if __name__ == '__main__':
    main()

