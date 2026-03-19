import flet as ft
from app.views.mostrar_productos import productos_view


def main(page: ft.Page):
    page.title = "Sistema de Inventario - PI_COM"
    page.scroll = ft.ScrollMode.ADAPTIVE
    page.add(productos_view(page))


if __name__ == "__main__":
    # En flet 0.80+ la forma recomendada es ft.app o llamar ft.run(main)
    # Puedes usar cualquiera de las opciones que soporte tu versión.
    try:
        ft.run(main, port=8550)
    except TypeError:
        ft.app(target=main, port=8550)

