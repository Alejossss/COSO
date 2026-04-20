import datetime

from ..domain.interfaces import ProcesadorPago


class BancoNacionalProcesador(ProcesadorPago):
    def pagar(self, monto: float) -> bool:
        archivo_log = "pagos_locales_ALEJANDRO_JARAMILLO.log"

        with open(archivo_log, "a", encoding="utf-8") as f:
            f.write(f"[{datetime.datetime.now()}] Transaccion exitosa por: ${monto}\n")

        return True
