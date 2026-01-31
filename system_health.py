import psutil
import tkinter as tk
from tkinter import ttk

#functions 

def get_cpu_usage():
    return psutil.cpu_percent(interval=None)

def get_ram_usage():
    return psutil.virtual_memory().percent

def get_disk_usage():
    return psutil.disk_usage('/').percent

def get_running_processes():
    return len(psutil.pids())

# GUI

root = tk.Tk()
root.title("System Monitor")
root.configure(bg="black")
root.geometry("300x230")

#cpu bar
cpu_label = tk.Label(root, font=("Arial Black", 12),fg="white",bg="black")
cpu_label.pack(pady=(10,0))
cpu_bar = ttk.Progressbar(root, length=200, maximum=100)
cpu_bar.pack(pady=3)

#ram bar
ram_label = tk.Label(root, font=("Arial Black", 12),fg="white",bg="black")
ram_label.pack()
ram_bar = ttk.Progressbar(root, length=200, maximum=100)
ram_bar.pack(pady=3)

#disk bar
disk_label = tk.Label(root, font=("Arial Black", 12),fg="white",bg="black")
disk_label.pack()
disk_bar = ttk.Progressbar(root, length=200, maximum=100)
disk_bar.pack(pady=3)

#processes
proc_label = tk.Label(root, font=("Arial Black", 12), fg="white", bg="black")
proc_label.pack(pady=5)


# ===== Update Function =====

def update_stats():
    cpu = get_cpu_usage() #CPU %
    cpu_bar['value'] = cpu #CPU BAR
    ram = get_ram_usage()
    ram_bar['value'] = ram
    disk = get_disk_usage()
    disk_bar['value'] = disk
    proc = get_running_processes()

    cpu_label.config(text=f"CPU: {cpu}%")
    ram_label.config(text=f"RAM: {ram}%")
    disk_label.config(text=f"DISK: {disk}%")
    proc_label.config(text=f"PROCESSES: {proc}")

    if cpu > 80:
        cpu_label.config(fg="red")
    else:
        cpu_label.config(fg="white")

    if ram > 80:
        ram_label.config(fg="red")
    else:
        ram_label.config(fg="white")

    if disk > 90:
        disk_label.config(fg="red")
    else:
        disk_label.config(fg="white")



    root.after(1000, update_stats)

update_stats()
root.mainloop()

