from ..models import Orden


class OrdenBuilder:
    def __init__(self):
        self.reset()

    def reset(self):
        self._usuario = None
        self._libro = None
        self._cantidad = 1
        self._direccion = ""

    def con_usuario(self, usuario):
        self._usuario = usuario
        return self

    def con_libro(self, libro):
        self._libro = libro
        return self

    def con_cantidad(self, cantidad):
        self._cantidad = cantidad
        return self

    def para_envio(self, direccion):
        self._direccion = direccion
        return self

    def build(self):
        if not self._libro:
            raise ValueError("Datos insuficientes para crear la orden.")

        subtotal = float(self._libro.precio) * self._cantidad
        total_con_iva = subtotal * 1.19

        orden = Orden.objects.create(
            usuario=self._usuario,
            libro=self._libro,
            total=total_con_iva,
            direccion_envio=self._direccion,
        )

        self.reset()
        return orden
