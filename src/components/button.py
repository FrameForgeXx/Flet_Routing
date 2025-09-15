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
from typing import Optional, Any

class ButtonOne(Container):
      def __init__(self,
            height: Optional[int] = None,
            width: Optional[int] = None,
            color: Optional[Any] = None,
            text: Optional[str] = None,
            on_click: Optional[Any] = None,):
            super().__init__(on_click=on_click)
            self.height = 50
            self.width = 140
            self.text = 'RouteHere' if text is None else text

            self.animate = True
            self.bgcolor = 'blue'
            self.border_radius = 20
            self.content = Text(
                  value=self.text,
                  size=10,
                  color='white',
                  font_family= 'Akira',
                  text_align=ft.TextAlign.CENTER
            )
            self.padding = 10