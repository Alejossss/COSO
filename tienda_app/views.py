from django.shortcuts import render
from django.views import View

from .infra.factories import PaymentFactory
from .models import Inventario, Libro
from .services import CompraService


class CompraView(View):
    template_name = "tienda_app/compra.html"

    def setup_service(self):
        gateway = PaymentFactory.get_processor()
        return CompraService(procesador_pago=gateway)

    def get(self, request, libro_id):
        servicio = self.setup_service()
        contexto = servicio.obtener_contexto(libro_id)
        return render(request, self.template_name, contexto)

    def post(self, request, libro_id):
        servicio = self.setup_service()
        try:
            total = servicio.ejecutar_proceso_compra(
                libro_id=libro_id,
                usuario=request.user if request.user.is_authenticated else None,
                cantidad=1,
                direccion="",
            )
            contexto = servicio.obtener_contexto(libro_id)
            contexto["mensaje_exito"] = f"¡Gracias por su compra! Total: ${total}"
            return render(request, self.template_name, contexto)
        except (ValueError, Exception) as e:
            contexto = servicio.obtener_contexto(libro_id)
            contexto["error"] = str(e)
            return render(request, self.template_name, contexto, status=400)



class InventarioView(View):
    template_name = "tienda_app/inventario.html"

    def get(self, request):
        inventario = Inventario.objects.select_related("libro").all()
        return render(
            request,
            self.template_name,
            {"inventario": inventario}
        )