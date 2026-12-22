import tkinter as tk
import ctypes
from ctypes import wintypes
import atexit

root = tk.Tk()
root.withdraw()

alto = root.winfo_screenheight()
user32 = ctypes.windll.user32

# Constantes de ventana intocable
GWL_EXSTYLE = -20
WS_EX_LAYERED = 0x00080000
WS_EX_TRANSPARENT = 0x00000020

# IDs de los cursores principales de Windows (Flecha, Mano, Texto)
CURSORES_IDS = [32512, 32649, 32513]  # IDC_ARROW, IDC_HAND, IDC_IBEAM
SPI_SETCURSORS = 0x0057

class POINT(ctypes.Structure):
    _fields_ = [("x", wintypes.LONG), ("y", wintypes.LONG)]

def hacer_intocable(ventana):
    ventana.update_idletasks()
    hwnd = user32.GetParent(ventana.winfo_id())
    estilo = user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
    user32.SetWindowLongW(hwnd, GWL_EXSTYLE, estilo | WS_EX_LAYERED | WS_EX_TRANSPARENT)

# Crea un cursor 100% transparente en memoria (1x1 píxel)
def crear_cursor_invisible():
    and_mask = (ctypes.c_ubyte * 4)(0xFF, 0xFF, 0xFF, 0xFF)
    xor_mask = (ctypes.c_ubyte * 4)(0x00, 0x00, 0x00, 0x00)
    return user32.CreateCursor(None, 0, 0, 1, 1, and_mask, xor_mask)

cursor_oculto = False

def ocultar_cursor_global():
    global cursor_oculto
    if not cursor_oculto:
        for cid in CURSORES_IDS:
            h_inv = crear_cursor_invisible()
            user32.SetSystemCursor(h_inv, cid)
        cursor_oculto = True

def restaurar_cursor_global():
    global cursor_oculto
    if cursor_oculto:
        # Restaura todos los cursores originales de Windows
        user32.SystemParametersInfoW(SPI_SETCURSORS, 0, None, 0)
        cursor_oculto = False

# Garantiza que el cursor vuelva a la normalidad si se cierra Python
atexit.register(restaurar_cursor_global)

fallos_verticales = [
    (420, 2, "white"),
    (423, 1, "#00FF00"),
    (425, 3, "black"),
    (429, 1, "#FF00FF"),
    (431, 2, "white"),
    (435, 1, "#00FFFF"),
]

ventanas = []

for pos_x, grosor, color in fallos_verticales:
    linea = tk.Toplevel(root)
    linea.overrideredirect(True)
    linea.attributes("-topmost", True)
    linea.geometry(f"{grosor}x{alto}+{pos_x}+0")
    linea.configure(bg=color)
    hacer_intocable(linea)
    ventanas.append(linea)

def vigilar_cursor():
    pt = POINT()
    user32.GetCursorPos(ctypes.byref(pt))
    
    # Si el puntero pasa por la zona de las líneas, desaparece (parece ir por debajo)
    if 418 <= pt.x <= 437:
        ocultar_cursor_global()
    else:
        restaurar_cursor_global()
        
    root.after(10, vigilar_cursor)  # Revisa 100 veces por segundo

# Parpadeo de falso contacto
linea_falso_contacto = ventanas[1]

def parpadear():
    linea_falso_contacto.withdraw()
    root.after(120, linea_falso_contacto.deiconify)
    root.after(9000, parpadear)

def mantener_al_frente():
    for v in ventanas:
        v.attributes("-topmost", True)
    root.after(1000, mantener_al_frente)

root.after(9000, parpadear)
mantener_al_frente()
vigilar_cursor()
root.mainloop()
