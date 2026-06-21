class PagoEfectivo:
    def procesar_pago(self, monto):
        print(f"Pago en efectivo realizado por ${monto}")
        print("Recibo impreso")
class PagoTarjeta:
    def procesar_pago(self, monto):
        print("Validando tarjeta...")
        print(f"Pago con tarjeta realizado por ${monto}")
efectivo = PagoEfectivo()
tarjeta = PagoTarjeta()
efectivo.procesar_pago(50)
tarjeta.procesar_pago(100)