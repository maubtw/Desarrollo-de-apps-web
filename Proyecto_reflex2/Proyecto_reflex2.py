import reflex as rx
from .views import index

app = rx.App(
    style={
        "font_family": "Arial, sans-serif",
        "background_color": "#f4f4f9",
    }
)

app.add_page(index)