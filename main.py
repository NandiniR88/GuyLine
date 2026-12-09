import tkinter as tk
from tkinter import ttk
import math

class GuylineSketcher:
    def __init__(self,root):
        self.root=root; root.title("Guyline Angle Sketcher"); root.geometry("760x560")
        self.angle=tk.DoubleVar(value=35); self.length=tk.DoubleVar(value=150)
        outer=ttk.Frame(root,padding=20); outer.pack(fill="both",expand=True)
        ttk.Label(outer,text="Guyline Angle Sketcher",font=("Segoe UI",17,"bold")).pack(anchor="w")
        ttk.Label(outer,text="Rotate guyline segments around a tent illustration to explore geometry.").pack(anchor="w",pady=8)
        self.canvas=tk.Canvas(outer,width=700,height=340,bg="#f4f7f3",highlightthickness=1); self.canvas.pack(fill="both",expand=True)
        controls=ttk.Frame(outer); controls.pack(fill="x",pady=12); controls.columnconfigure(1,weight=1)
        ttk.Label(controls,text="Guyline angle:").grid(row=0,column=0,sticky="w")
        ttk.Scale(controls,from_=5,to=85,variable=self.angle,command=lambda v:self.draw()).grid(row=0,column=1,sticky="ew",padx=10)
        self.angle_label=ttk.Label(controls,width=9); self.angle_label.grid(row=0,column=2)
        ttk.Label(controls,text="Line length:").grid(row=1,column=0,sticky="w",pady=8)
        ttk.Scale(controls,from_=70,to=220,variable=self.length,command=lambda v:self.draw()).grid(row=1,column=1,sticky="ew",padx=10)
        self.length_label=ttk.Label(controls,width=9); self.length_label.grid(row=1,column=2)
        ttk.Button(outer,text="Reset sketch",command=self.reset).pack(anchor="e")
        self.draw()
    def draw(self):
        c=self.canvas; c.delete("all"); w=max(c.winfo_width(),700); h=max(c.winfo_height(),340)
        ground=h-45; apex=(w*.48,65); left=(w*.34,ground); right=(w*.62,ground)
        c.create_line(30,ground,w-30,ground,fill="#657565",width=3)
        c.create_polygon(apex,left,right,fill="#d9e8ef",outline="#42677d",width=3)
        c.create_line(apex[0],apex[1],apex[0],ground,fill="#78909c",dash=(4,3))
        a=math.radians(self.angle.get()); length=self.length.get()
        anchors=[(apex[0]-math.cos(a)*length,apex[1]+math.sin(a)*length),(apex[0]+math.cos(a)*length,apex[1]+math.sin(a)*length)]
        for x,y in anchors:
            c.create_line(apex[0],apex[1],x,y,fill="#b34d3f",width=3); c.create_oval(x-6,y-6,x+6,y+6,fill="#6b513c")
            c.create_text(x,y+17,text="Anchor",fill="#6b513c")
        c.create_text(apex[0],apex[1]-18,text="Tent peak",fill="#344d5a")
        self.angle_label.configure(text=f"{self.angle.get():.0f}°"); self.length_label.configure(text=f"{length:.0f} px")
    def reset(self): self.angle.set(35); self.length.set(150); self.draw()

if __name__=="__main__":
    root=tk.Tk(); GuylineSketcher(root); root.mainloop()
