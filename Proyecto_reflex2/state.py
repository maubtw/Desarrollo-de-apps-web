import reflex as rx
from pydantic import BaseModel
from typing import List, Dict, Any, Optional

# --- Modelos de Datos ---

class Comanda(BaseModel): 
    """Modelo para un artículo en la comanda."""
    producto: str
    cantidad: int
    precio: float

class ProductoMenu(BaseModel):
    """Modelo para un producto en el menú."""
    nombre: str
    precio: float
    categoria: str

MesaDict = Dict[str, Any] 

# --- Estado de la Aplicación ---

class AppState(rx.State):
    # --- 1. Estado de Autenticación ---
    is_logged_in: bool = False
    usuario: str = ""
    login_username: str = ""
    login_password: str = ""
    
    # --- 2. Control de Interfaz ---
    is_menu_open: bool = False  
    is_pago_open: bool = False  

    # --- 3. Datos (Mock) ---
    mesas: List[MesaDict] = [ 
        {"id": 1, "nombre": "Mesa 1", "ocupada": False, "comanda_actual": []},
        {"id": 2, "nombre": "Mesa 2", "ocupada": False, "comanda_actual": []},
        {"id": 3, "nombre": "Mesa 3", "ocupada": False, "comanda_actual": []},
        {"id": 4, "nombre": "Mesa 4", "ocupada": False, "comanda_actual": []},
        {"id": 5, "nombre": "Mesa 5", "ocupada": False, "comanda_actual": []},
        {"id": 6, "nombre": "Mesa 6", "ocupada": False, "comanda_actual": []},
        {"id": 7, "nombre": "Mesa 7", "ocupada": False, "comanda_actual": []},
    ]
    
    menu_items: List[ProductoMenu] = [
        ProductoMenu(nombre="Hamburguesa", precio=9.50, categoria="Comida"),
        ProductoMenu(nombre="Papas Fritas", precio=4.00, categoria="Comida"),
        ProductoMenu(nombre="Refresco", precio=2.50, categoria="Bebidas"),
        ProductoMenu(nombre="Cerveza", precio=3.50, categoria="Bebidas"),
        ProductoMenu(nombre="Tacos (Orden)", precio=10.00, categoria="Comida"),
    ]

    mesa_seleccionada_id: int = 0
    comanda_actual_lista: List[Comanda] = [] 
    mesa_actual_data: MesaDict = {} 

    # --- PROPIEDAD COMPUTADA: CALCULA EL TOTAL AUTOMÁTICAMENTE ---
    @rx.var
    def total_comanda(self) -> float:
        """Calcula el total sumando precio * cantidad de todos los items."""
        return sum(item.precio * item.cantidad for item in self.comanda_actual_lista)

    # --- 4. Lógica (Event Handlers) ---
    
    def handle_login(self):
        if self.login_username == "mesero" and self.login_password == "123":
            self.is_logged_in = True
            self.usuario = self.login_username
            self.login_username = ""
            self.login_password = ""
        else:
            print("Error de login")
        
    def get_mesa_seleccionada(self) -> Optional[MesaDict]:
        for mesa in self.mesas:
            if mesa["id"] == self.mesa_seleccionada_id:
                return mesa
        return None

    def seleccionar_mesa(self, mesa_id: int):
        self.mesa_seleccionada_id = mesa_id
        self.is_menu_open = False 
        self.is_pago_open = False 
        
        mesa_seleccionada = self.get_mesa_seleccionada()
        if mesa_seleccionada:
            self.mesa_actual_data = mesa_seleccionada
            self.comanda_actual_lista = mesa_seleccionada.get("comanda_actual", [])
        else:
            self.mesa_actual_data = {}
            self.comanda_actual_lista = []
            
    def crear_comanda(self):
        """Marca la mesa como ocupada."""
        for i, mesa in enumerate(self.mesas):
            if mesa["id"] == self.mesa_seleccionada_id:
                self.mesas[i]["ocupada"] = True
                self.mesas[i]["comanda_actual"] = []
                self.mesa_actual_data = self.mesas[i]
                self.comanda_actual_lista = []
                break
        self.mesas = self.mesas 

    def solicitar_cierre_cuenta(self):
        self.is_pago_open = True

    def cancelar_pago(self):
        self.is_pago_open = False

    def confirmar_pago(self, metodo: str):
        """Finaliza la cuenta."""
        for i, mesa in enumerate(self.mesas):
            if mesa["id"] == self.mesa_seleccionada_id:
                self.mesas[i]["ocupada"] = False
                self.mesas[i]["comanda_actual"] = []
                self.mesa_actual_data = self.mesas[i]
                break
                
        self.comanda_actual_lista = []
        self.is_pago_open = False
        self.mesas = self.mesas 
        self.seleccionar_mesa(0)

    def agregar_producto_a_comanda(self, producto: ProductoMenu):
        nuevo_item = Comanda(producto=producto.nombre, cantidad=1, precio=producto.precio)
        
        for i, mesa in enumerate(self.mesas):
            if mesa["id"] == self.mesa_seleccionada_id:
                self.mesas[i]["comanda_actual"].append(nuevo_item)
                self.comanda_actual_lista = self.mesas[i]["comanda_actual"]
                self.mesa_actual_data = self.mesas[i]
                break
                
        self.mesas = self.mesas

    def cerrar_menu(self):
        self.is_menu_open = False