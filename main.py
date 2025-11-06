import flet as ft

def main(page: ft.Page):
    page.title = "Kalkulator"
    page.window_width = 350
    page.window_height = 550
    page.window_resizable = False
    page.padding = 20
    page.bgcolor = "#1a1a1a"
    
    #######---- Display area ----#######
    display = ft.TextField(
        value="0",
        text_align=ft.TextAlign.RIGHT,
        read_only=True,
        text_size=40,
        color="#00ffff",
        bgcolor="#2d2d2d",
        border_color="#404040",
        border_width=2,
        height=100,
        content_padding=ft.padding.only(right=20, top=30)
    )
    
    def click(e):
        btn = e.control.text
        current = display.value
        
        if btn == "C":
            display.value = "0"
        elif btn == "⌫":  # Backspace
            display.value = current[:-1] if len(current) > 1 else "0"
        elif btn == "=":
            try:
                display.value = str(eval(current))
            except:
                display.value = "Error"
        else:
            if current == "0" or current == "Error":
                display.value = btn
            else:
                display.value = current + btn
        
        page.update()
    
    def create_button(text, color, text_color="#ffffff"):
        return ft.ElevatedButton(
            text=text,
            on_click=click,
            bgcolor=color,
            color=text_color,
            height=70,
            expand=True,
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=10),
                text_style=ft.TextStyle(size=24, weight=ft.FontWeight.BOLD)
            )
        )
    


                    #####################################################################################################################













                    ######################################################################################################################







    #######---- Button layout ----#######
    buttons = [
        ["C", "⌫", "(", ")"],
        ["7", "8", "9", "/"],
        ["4", "5", "6", "*"],
        ["1", "2", "3", "-"],
        ["0", ".", "=", "+"]
    ]
    
    #######---- Color mapping ----#######
    colors = {
        "C": "#e74c3c",      # Merah
        "⌫": "#e67e22",      # Orange
        "=": "#27ae60",      # Hijau
        "+-*/": "#3498db",   # Biru
        "()": "#9b59b6",     # Ungu
        "default": "#34495e" # Abu-abu
    }
    
    #######---- Build button ----#######
    button_rows = []
    for row in buttons:
        cols = []
        for btn in row:
            # Tentukan warna
            if btn == "C":
                color = colors["C"]
            elif btn == "⌫":
                color = colors["⌫"]
            elif btn == "=":
                color = colors["="]
            elif btn in "+-*/":
                color = colors["+-*/"]
            elif btn in "()":
                color = colors["()"]
            else:
                color = colors["default"]
            
            cols.append(create_button(btn, color))
        
        button_rows.append(
            ft.Row(
                controls=cols,
                spacing=8
            )
        )
    
    #######---- Page ----#######
    page.add(
        display,
        ft.Container(height=10),  # Spacer
        *button_rows
    )

ft.app(target=main)