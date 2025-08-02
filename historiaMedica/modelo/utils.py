import traceback
from tkinter import messagebox

def mostrar_error(titulo='Error', mensaje='Ocurrió un error'):
    traceback.print_exc()
    messagebox.showerror(titulo, mensaje)
 