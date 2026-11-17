import helpers
import data

class TestUrbanRoutes:

    @classmethod
    def setup_class(cls):
        if helpers.is_url_reachable(data.URBAN_ROUTES_URL):
            print("Conectado al servidor de Urban Routes")
        else:
            print("No se puede conectar a Urban Routes, verifica que el servidor esté encendido.")

    def test_set_route(self):
        # Validar la configuración de las direcciones de origen y destino.
        # Agregar en S9
        pass

    def test_select_plan(self):
        # Verificar la selección del plan de viaje solicitado.
        # Agregar en S9
        pass

    def test_fill_phone_number(self):
        # Validar el ingreso del número de teléfono del pasajero.
        # Agregar en S9
        pass

    def test_fill_card(self):
        # Verificar el registro de una tarjeta como metodo de pago.
        # Agregar en S9
        pass

    def test_comment_for_driver(self):
        # Validar que se pueda agregar un comentario para el conductor.
        # Agregar en S9
        pass

    def test_order_blanket_and_handkerchiefs(self):
        # Verificar la solicitud de una manta y pañuelos.
        # Agregar en S9
        pass

    def test_order_2_ice_creams(self):
        # Validar la solicitud de dos helados durante el pedido.
        for _ in range(2):
            # Agregar en S9
            pass

    def test_car_search_model_appears(self):
        # Verificar que aparezca la interfaz de búsqueda de automóvil.
        # Agregar en S9
        pass