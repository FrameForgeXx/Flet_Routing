import flet as ft
from flet import (
    Page,
    CupertinoTextField,
    View,
    Text,
    Container,
    FontWeight,
    Column,
    padding,
    MainAxisAlignment,
    CrossAxisAlignment
)

from components.button import ButtonOne

def dashboard(page: Page) -> View :
      return View(

            route="/",
            bgcolor=ft.Colors.DEEP_PURPLE,
            # padding=padding.symmetric(vertical=50, horizontal=100),
            horizontal_alignment=CrossAxisAlignment.CENTER,
            vertical_alignment=MainAxisAlignment.CENTER,
            controls=[
                  Text("Akwaaba",
                       font_family='Heath',
                       color='white',
                       size=30),
                  ButtonOne(on_click=lambda _:page.go("/login"))
            ]
      )