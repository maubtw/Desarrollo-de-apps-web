import reflex as rx

config = rx.Config(
    app_name="Proyecto_reflex2",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ]
)