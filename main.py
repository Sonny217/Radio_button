import tkinter as tk

class Aplicacion:
    def __init__(self):
        self.valor=1
        self.ventana1=tk.Tk()
        self.ventana1.title("Suma de valores")
        self.ventana1.geometry("500x500")
    
        self.dato1=tk.IntVar()
        self.dato1.set(3)
        radio1 = tk.Radiobutton(self.ventana1, text="Rojo", variable=self.dato1, value=1)
        radio1.grid(column=0, row=0, pady=10, padx=10)
        radio2 = tk.Radiobutton(self.ventana1, text="Verde", variable=self.dato1, value=2)
        radio2.grid(column=0, row=1, pady=10, padx=10)
        radio3 = tk.Radiobutton(self.ventana1, text="Azul", variable=self.dato1, value=3)
        radio3.grid(column=0, row=2, pady=10, padx=10)
        boton1=tk.Button(self.ventana1, text="Cambiar color", command=self.cambiar_color)
        boton1.grid(column=0, row=3, pady=10, padx=10)

           
        self.ventana1.mainloop()
    
    def cambiar_color(self):
        valor_color= self.dato1.get()
        if valor_color==1:
            self.ventana1.configure(bg="Red")
        elif valor_color==2:
            self.ventana1.configure(bg="green")
        elif valor_color==3:
            self.ventana1.configure(bg="blue")
       
  

        

aplicacion1=Aplicacion()