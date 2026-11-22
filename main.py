import logging
from entidades.cliente import Cliente
from entidades.reserva import Reserva
from servicios.reserva_sala import ReservaSala
from servicios.alquiler_equipo import AlquilerEquipo
from servicios.asesoria import Asesoria
from entidades.servicio import ServicioNoDisponibleError

# ============================================================
# CONFIGURACIÓN DE LOGS (Registro de eventos y errores)
# ============================================================
logging.basicConfig(
    filename='logs/sistema.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    encoding='utf-8'
)

def ejecutar_operacion(numero, descripcion, funcion):
    """Función que envuelve cada operación para probar try/except/else/finally"""
    print(f"\n--- Operación {numero}: {descripcion} ---")
    try:
        resultado = funcion()
    except Exception as e:
        print(f"❌ Error controlado: {e}")
        logging.error(f"Operación {numero} falló: {e}")
    else:
        print(f"✅ Éxito: {resultado}")
        logging.info(f"Operación {numero} exitosa: {resultado}")
    finally:
        print(f"--- Fin operación {numero} ---")


def main():
    print("=" * 60)
    print(" SISTEMA INTEGRAL SOFTWARE FJ - FASE 4")
    print("=" * 60)

    # Listas internas (No usamos base de datos)
    clientes = []
    servicios = []
    reservas = []

    # ---------- OPERACIÓN 1: Cliente válido ----------
    def op1():
        c = Cliente("C001", "Ana Pérez", "ana@mail.com", "3001234567")
        clientes.append(c)
        return c.describir()
    ejecutar_operacion(1, "Registro cliente válido", op1)

    # ---------- OPERACIÓN 2: Cliente inválido (email) ----------
    def op2():
        return Cliente("C002", "Luis Gómez", "correo-invalido", "3009876543").describir()
    ejecutar_operacion(2, "Registro cliente con email inválido", op2)

    # ---------- OPERACIÓN 3: Cliente inválido (teléfono) ----------
    def op3():
        return Cliente("C003", "Marta Ruiz", "marta@mail.com", "abc").describir()
    ejecutar_operacion(3, "Registro cliente con teléfono inválido", op3)

    # ---------- OPERACIÓN 4: Segundo cliente válido ----------
    def op4():
        c = Cliente("C004", "Carlos Díaz", "carlos@mail.com", "3105556677")
        clientes.append(c)
        return c.describir()
    ejecutar_operacion(4, "Registro segundo cliente válido", op4)

    # ---------- OPERACIÓN 5: Crear servicio válido ----------
    def op5():
        s = ReservaSala("S001", "Sala Ejecutiva", 50000, 10)
        servicios.append(s)
        return s.describir()
    ejecutar_operacion(5, "Creación servicio ReservaSala válido", op5)

    # ---------- OPERACIÓN 6: Servicio inválido (costo negativo) ----------
    def op6():
        return AlquilerEquipo("S002", "Proyector", -1000, "Video").describir()
    ejecutar_operacion(6, "Creación servicio con costo negativo", op6)

    # ---------- OPERACIÓN 7: Reserva sobre servicio no disponible ----------
    def op7():
        s = Asesoria("S003", "Asesoría Legal", 80000, "Legal", disponible=False)
        servicios.append(s)
        r = Reserva("R001", clientes[0], s, 2)
        r.confirmar()
        return r.procesar()
    ejecutar_operacion(7, "Reserva sobre servicio no disponible", op7)

    # ---------- OPERACIÓN 8: Reserva exitosa con impuesto y seguro ----------
    def op8():
        s = AlquilerEquipo("S004", "Laptop HP", 30000, "Cómputo")
        servicios.append(s)
        r = Reserva("R002", clientes[0], s, 3)
        r.confirmar()
        costo = r.procesar(impuesto=0.19, seguro=5000)
        reservas.append(r)
        return f"{r} | Costo total: {costo}"
    ejecutar_operacion(8, "Reserva exitosa con impuesto y seguro", op8)

    # ---------- OPERACIÓN 9: Procesar reserva cancelada (debe fallar) ----------
    def op9():
        r = Reserva("R003", clientes[1], servicios[0], 2)
        r.cancelar()
        return r.procesar() 
    ejecutar_operacion(9, "Procesar reserva cancelada (debe fallar)", op9)

    # ---------- OPERACIÓN 10: Reserva con duración negativa ----------
    def op10():
        r = Reserva("R004", clientes[1], servicios[0], -5)
        r.confirmar()
        return r.procesar()
    ejecutar_operacion(10, "Reserva con duración negativa", op10)

    # ---------- OPERACIÓN 11: Encadenamiento de excepciones ----------
    def op11():
        try:
            s = ReservaSala("S005", "Sala VIP", 100000, 5, disponible=False)
            s.validar_parametros(2)
        except ServicioNoDisponibleError as e:
            # El "from e" hace el encadenamiento de excepciones
            raise ValueError("No se pudo crear la reserva por servicio no disponible.") from e
    ejecutar_operacion(11, "Encadenamiento de excepciones", op11)

    # ---------- OPERACIÓN 12: Cálculo polimórfico ----------
    def op12():
        resultados = []
        for s in servicios:
            if s.disponible:
                try:
                    resultados.append(f"{s.nombre}: {s.calcular_costo(2, impuesto=0.19)}")
                except Exception as e:
                    resultados.append(f"{s.nombre}: ERROR {e}")
        return " | ".join(resultados)
    ejecutar_operacion(12, "Cálculo polimórfico de costos", op12)

    # ---------- Resumen Final ----------
    print("\n" + "=" * 60)
    print(" RESUMEN FINAL")
    print("=" * 60)
    print(f"Clientes registrados válidos: {len(clientes)}")
    print(f"Servicios registrados válidos: {len(servicios)}")
    print(f"Reservas procesadas con éxito: {sum(1 for r in reservas if r.estado == 'PROCESADA')}")
    print("\n📄 Revisa la carpeta 'logs' para ver el archivo 'sistema.log'.")

if __name__ == "__main__":
    main()