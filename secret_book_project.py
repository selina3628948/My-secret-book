from tkinter import *
from tkinter import messagebox
from tkinter import scrolledtext
import pyDes 
import hashlib
import os
passready=0
 
def is_file_empty(file_path):
    return os.path.getsize(file_path) == 0
 
# 使用示例


# 创建一个窗口对象
window = Tk()
 
# 给窗口设置标题
window.title("secret book")
 
# 设置窗口的大小（宽度x高度）
window.geometry("500x500+500+200")
toplevel = Toplevel(window)#创建子窗口
toplevel.title('key')#设置标题
toplevel.geometry("300x100+600+300")
passbox = Entry(toplevel,show="*")


passbox.focus_set()
passbox.place(relx=0.02, rely=0)
text_box = scrolledtext.ScrolledText(window, width=64, height=30)
text_box.place(relx=0.02, rely=0)
toplevel.attributes("-topmost", True)
key = "rrrrrrrr"
mamp = ""
typee = ""
def md5_encryption(text):
    md5 = hashlib.md5()  # 创建一个md5对象
    #md5.update(text.encode('utf-8'))  # 使用utf-8编码
    return md5.hexdigest() 

def changekey():
    global key
    global mamp
    key=mamp.get()
    if len(key) < 8:
        return
    
    with open('keep.txt', 'wb+') as file:    
        text=text_box.get("1.0",END)
        
        
        """window2 = Tk()
            window2.title("k")
            window2.geometry("300x300+500+200")"""
            
        MD5=md5_encryption(text)
        long=text+MD5
       # hhh=text.encode('utf-8')
        des = pyDes.des(key, mode=pyDes.ECB, padmode=pyDes.PAD_PKCS5)
        temp = des.encrypt(long.encode())
        file.write(temp)
    window.destroy()    
    file.close()

def open_new_window():
    global typee
    global mamp
    global key
    typee= Toplevel(window)#创建子窗口
    typee.title('key')#设置标题
    typee.geometry("300x100+600+300")
    typee.attributes("-topmost", True)
    mamp = Entry(typee)
    mamp= Entry(typee,show="*")
    mamp.focus_set()
    mamp.place(relx=0.02, rely=0)
    mamp.insert(0,key)
    Button(typee,text="确 认",command=changekey).place(relx=0.55, rely=0.55, width=100, height=40)
    

def save_data():
    if passready==0:
        return
    
    open_new_window()
    

def keyee():
    global passready
    global key
    key=passbox.get()
    passready=1
    if len(key) < 8:
        return
    file_path = 'keep.txt'
    window.attributes("-topmost", True)
    toplevel.destroy()
    if is_file_empty(file_path):
        return
   
    with open('keep.txt', 'rb') as file:
        des=pyDes.des(key, mode=pyDes.ECB, padmode=pyDes.PAD_PKCS5)
        ddd=file.read()
        pp=des.decrypt(ddd)
        oo=pp[:-32]
        new_md5=md5_encryption(oo).encode('utf-8')
        old_md5=pp[-32:]
        if new_md5==old_md5:
            text_box.insert(INSERT,oo.decode("utf-8"))
            
        else:
            print("rrrr")
            exit(0)                
    file.close()


Button(window,text="保 存",command=save_data).place(relx=0.85, rely=0.85, width=60, height=40)
Button(toplevel,text="确 认",command=keyee).place(relx=0.55, rely=0.55, width=100, height=40)

window.mainloop()
