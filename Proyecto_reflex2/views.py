import reflex as rx
from .state import AppState, Comanda, ProductoMenu

# --- Estilos Comunes ---
CARD_STYLE = {
    "bg": "white",
    "padding": "2em",
    "border_radius": "20px",
    "box_shadow": "0 10px 25px -5px rgba(0, 0, 0, 0.1), 0 8px 10px -6px rgba(0, 0, 0, 0.1)",
    "width": "100%",
    "max_width": "500px", 
}

BACKGROUND_STYLE = {
    "min_height": "100vh", 
    "width": "100%",
    "background_color": "#f0f2f5",
    "padding": "1em",
    "display": "flex",
    "align_items": "center",
    "justify_content": "center",
}

# --- Componentes Pequeños ---

def table_button(mesa: dict):
    is_occupied = mesa["ocupada"]
    mesa_nombre = mesa["nombre"]
    
    color_scheme = rx.cond(is_occupied, "red", "grass")
    icon_tag = rx.cond(is_occupied, "user", "check")
    status_text = rx.cond(is_occupied, "Ocupada", "Libre")

    return rx.box(
        rx.button(
            rx.vstack(
                rx.icon(tag=icon_tag, size=30),
                rx.text(mesa_nombre, font_weight="bold"), 
                rx.text(status_text, font_size="0.75em"),
                spacing="1",
                align="center",
            ),
            width="100%",
            height="110px",
            background_color=color_scheme, 
            color="white",
            variant="solid",
            _hover={"transform": "translateY(-2px)", "box_shadow": "lg"},
            transition="all 0.2s ease-in-out",
            on_click=AppState.seleccionar_mesa(mesa["id"])
        ),
        col_span=1
    )

def comanda_item(item: Comanda):
    return rx.flex(
        rx.hstack(
            rx.badge(f"{item.cantidad}", variant="solid", color_scheme="blue", size="2"),
            rx.text(item.producto, font_weight="medium", padding_left="0.5em"),
            width="100%",
            align="center",
        ),
        rx.spacer(),
        rx.hstack(
            rx.text(f"${item.precio * item.cantidad:.2f}", font_weight="bold", color="gray"),
            rx.icon_button(
                rx.icon("x"), 
                size="1", 
                variant="ghost", 
                color_scheme="red",
                on_click=AppState.agregar_producto_a_comanda(item) 
            ),
            spacing="3",
            align="center",
        ),
        width="100%",
        align="center",
        padding_y="0.5em",
        border_bottom="1px solid #f0f0f0"
    )

def menu_button(producto: ProductoMenu):
    return rx.button(
        rx.hstack(
            rx.vstack(
                rx.text(producto.nombre, font_weight="bold", size="2"),
                rx.text(f"${producto.precio:.2f}", size="1", color="gray"),
                align_items="start",
                spacing="1"
            ),
            rx.spacer(),
            rx.icon("plus", size=18),
            width="100%",
            align="center"
        ),
        width="100%",
        height="auto",
        padding="12px",
        color_scheme="gray",
        variant="surface",
        cursor="pointer",
        on_click=[
            AppState.agregar_producto_a_comanda(producto),
            AppState.cerrar_menu 
        ]
    )

# --- Diálogos ---

def menu_dialog():
    return rx.dialog.root(
        rx.dialog.content(
            rx.dialog.title("Menú de Productos"),
            rx.vstack(
                rx.foreach(AppState.menu_items, menu_button),
                spacing="2",
                max_height="400px",
                overflow_y="auto",
                width="100%"
            ),
            rx.flex(
                rx.dialog.close(
                    rx.button("Cerrar", variant="soft", color_scheme="gray", on_click=AppState.cerrar_menu),
                ),
                spacing="3",
                margin_top="16px",
                justify="end",
            ),
            max_width="450px",
        ),
        open=AppState.is_menu_open,
        on_open_change=AppState.set_is_menu_open,
    )

def pago_dialog():
    return rx.dialog.root(
        rx.dialog.content(
            rx.dialog.title("Finalizar Cuenta"),
            rx.dialog.description("Selecciona el método de pago."),
            
            rx.center(
                rx.vstack(
                    rx.text("Total a Pagar", color="gray", size="2"),
                    rx.text(f"${AppState.total_comanda}", size="8", weight="bold", color="green"),
                    spacing="1",
                    align="center",
                    margin_y="1.5em"
                )
            ),
            
            rx.grid(
                rx.button(
                    rx.vstack(rx.icon("banknote", size=24), rx.text("Efectivo")),
                    color_scheme="green", 
                    variant="surface",
                    height="80px",
                    width="100%",
                    on_click=AppState.confirmar_pago("Efectivo")
                ),
                rx.button(
                    rx.vstack(rx.icon("credit-card", size=24), rx.text("Tarjeta")),
                    color_scheme="blue", 
                    variant="surface",
                    height="80px",
                    width="100%", 
                    on_click=AppState.confirmar_pago("Tarjeta")
                ),
                columns="2",
                spacing="3",
                width="100%",
            ),
            
            rx.flex(
                rx.button("Cancelar", variant="ghost", color_scheme="gray", on_click=AppState.cancelar_pago),
                justify="center",
                margin_top="1em"
            ),
            max_width="400px",
        ),
        open=AppState.is_pago_open,
        on_open_change=AppState.set_is_pago_open,
    )

# --- Páginas Principales ---

def login_page():
    return rx.box(
        rx.center(
            rx.vstack(
                rx.icon("chef-hat", size=50, color="#4CAF50"),
                rx.heading("Bienvenido", size="7"),
                rx.text("Sistema de Comandas", color="gray", margin_bottom="1.5em"),
                
                rx.vstack(
                    rx.input(
                        placeholder="Usuario", 
                        value=AppState.login_username,
                        on_change=AppState.set_login_username,
                        size="3",
                        width="100%",
                        variant="surface"
                    ),
                    rx.input(
                        placeholder="Contraseña", 
                        type="password",
                        value=AppState.login_password,
                        on_change=AppState.set_login_password,
                        size="3",
                        width="100%",
                        variant="surface"
                    ),
                    spacing="3",
                    width="100%"
                ),
                
                rx.button(
                    "Entrar", 
                    on_click=AppState.handle_login, 
                    width="100%", 
                    size="3",
                    margin_top="1.5em",
                    cursor="pointer"
                ),
                **CARD_STYLE, 
                align_items="center", 
            ),
            width="100%",
            height="100%"
        ),
        **BACKGROUND_STYLE
    )

def welcome_page():
    style_mesas = {**CARD_STYLE, "max_width": "800px"}

    return rx.box(
        rx.center(
            rx.vstack(
                rx.hstack(
                    rx.vstack(
                        rx.heading(f"Hola, {AppState.usuario}", size="5"),
                        rx.text("Selecciona una mesa para comenzar", color="gray", size="2"),
                        align_items="start",
                        spacing="1"
                    ),
                    rx.spacer(),
                    rx.button("Salir", on_click=AppState.set_is_logged_in(False), variant="outline", color_scheme="gray", size="2"),
                    width="100%",
                    align="center",
                    margin_bottom="1.5em"
                ),
                
                rx.scroll_area(
                    rx.grid(
                        rx.foreach(AppState.mesas, table_button),
                        columns="repeat(auto-fit, minmax(100px, 1fr))", 
                        spacing="4", 
                        width="100%",
                    ),
                    type="scroll",
                    scrollbars="vertical",
                    style={"max_height": "70vh"}
                ),
                
                **style_mesas
            ),
            width="100%",
            height="100%"
        ),
        **BACKGROUND_STYLE
    )

def comanda_actions_page():
    mesa = AppState.mesa_actual_data
    style_comanda = {**CARD_STYLE, "max_width": "600px"}

    return rx.box(
        rx.center(
            rx.cond(
                AppState.mesa_seleccionada_id != 0,
                rx.vstack(
                    # --- Encabezado ---
                    rx.hstack(
                        rx.heading(f"Mesa {mesa.get('id', '')}", size="6"),
                        rx.spacer(),
                        rx.badge(
                            rx.cond(mesa.get('ocupada'), 'Ocupada', 'Libre'), 
                            color_scheme=rx.cond(mesa.get('ocupada'), 'orange', 'green'),
                            variant="solid",
                            size="2"
                        ),
                        width="100%",
                        align="center",
                        margin_bottom="1em",
                    ),
                    rx.divider(margin_bottom="1em"),
                    
                    # --- Contenido Dinámico ---
                    rx.cond(
                        mesa.get("ocupada"),
                        # >> MESA OCUPADA <<
                        rx.vstack(
                            rx.hstack(
                                rx.heading("Comanda", size="4"),
                                rx.spacer(),
                                rx.button(
                                    "+ Agregar", 
                                    on_click=AppState.set_is_menu_open(True), 
                                    size="2",
                                    variant="soft"
                                ),
                                width="100%",
                                align="center",
                                margin_bottom="0.5em"
                            ),
                            
                            # Lista con scroll
                            rx.box(
                                rx.scroll_area(
                                    rx.vstack(
                                        rx.foreach(AppState.comanda_actual_lista, comanda_item),
                                        spacing="0", 
                                        width="100%"
                                    ),
                                    type="always",
                                    scrollbars="vertical",
                                    style={"height": "300px"}
                                ),
                                background_color="#f9f9f9",
                                border_radius="8px",
                                padding="10px",
                                width="100%",
                                border="1px solid #eaeaea"
                            ),
                            
                            rx.divider(margin_y="1em"),
                            
                            # Total
                            rx.hstack(
                                rx.text("Total:", size="3", color="gray"),
                                rx.spacer(),
                                rx.text(f"${AppState.total_comanda}", size="6", weight="bold"),
                                width="100%",
                                align="center"
                            ),
                            
                            rx.button(
                                "Cerrar Cuenta", 
                                color_scheme="red", 
                                on_click=AppState.solicitar_cierre_cuenta, 
                                width="100%",
                                size="3",
                                margin_top="1em"
                            ),
                            # AQUÍ ESTÁ EL ARREGLO: Forzamos ancho 100% y alineación centrada
                            width="100%", 
                            align="center"
                        ),
                        # >> MESA LIBRE <<
                        rx.center(
                            rx.vstack(
                                rx.icon("utensils", size=40, color="gray"),
                                rx.text("Mesa Disponible", color="gray"),
                                rx.button(
                                    "Abrir Mesa", 
                                    size="3", 
                                    color_scheme="green", 
                                    on_click=AppState.crear_comanda,
                                    margin_top="1em"
                                ),
                                align="center",
                                spacing="2"
                            ),
                            height="300px",
                            width="100%",
                            background_color="#f9f9f9",
                            border_radius="8px",
                            border="2px dashed #e0e0e0"
                        )
                    ),
                    
                    rx.divider(margin_y="1em"),

                    # --- BOTÓN VOLVER ---
                    rx.button(
                        "Volver a Mesas", 
                        on_click=AppState.seleccionar_mesa(0), 
                        variant="ghost", 
                        width="100%",
                        color_scheme="gray",
                        margin_top="0.5em"
                    ),
                    
                    menu_dialog(),
                    pago_dialog(),
                    
                    **style_comanda 
                ),
                rx.center(rx.spinner())
            ),
            width="100%",
            height="100%"
        ),
        **BACKGROUND_STYLE
    )

# --- Main ---

def index():
    return rx.cond(
        AppState.is_logged_in,
        rx.cond(
            AppState.mesa_seleccionada_id == 0,
            welcome_page(),
            comanda_actions_page()
        ),
        login_page()
    )