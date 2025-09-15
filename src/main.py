import flet
import flet as ft
from flet import (
    Page, View,
    RouteChangeEvent,
    ViewPopEvent,
)

from views.log_in import login
from views.dashboard import dashboard

# Template
def main(page: Page) -> None:
    page.title = "Routing Guide for Flet"

    page.window.height = 750
    page.window.width = 600

    page.fonts = {
       "Akira" : "fonts/Akira.ttf",
       "Heath" : "fonts/Heathergreen.ttf"
    }

    def route_change(e: RouteChangeEvent) -> None:
        page.views.clear()
        # view home
        page.views.append(login(page))

        if page.route == "/dashboard":
            page.views.append(dashboard(page))

        #if page.route == "/page2":
        #    page.views.append(page_two(page))

        #if page.route == "/page3":
        #    page.views.append(page_three(page))

        page.update()

    def view_pop(e: ViewPopEvent) -> None:
        page.views.pop()
        top_view: View = page.views[-1]
        route = top_view.route if top_view.route is not None else "/"
        page.go(route)

    page.on_route_change = route_change
    page.go(page.route)


if __name__ == '__main__':
    ft.app(target=main)
