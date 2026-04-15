class UserManager:
    def __init__(self, name, user_type):
        self.name = name
        self.user_type = user_type

    def handle_user(self):
        print(f"Conectando a la base de datos para guardar a {self.name}...")
        
        if self.user_type == "vendedor":
            self.commission = 0.10
            print("Calculando comisión de ventas...")
        elif self.user_type == "comprador":
            self.discount = 0.05
            print("Aplicando descuento de bienvenida...")

        self.export_to_xml()

    def export_to_xml(self):
        print(f"Generando XML para {self.name}...")

    def send_email(self, message):
        print(f"Enviando correo: {message}")


class AnonymousUser(UserManager):
    def __init__(self):
        super().__init__("Anónimo", "guest")

    def handle_user(self):
        raise Exception("Error crítico: Los anónimos no pueden procesarse")

user = UserManager("Carlos", "vendedor")
user.handle_user()
