import helpers
import data
from pages import UrbanRoutesPage
from selenium import webdriver


class TestUrbanRoutes:

    @classmethod
    def setup_class(cls):
        # no modificar
        # Revisa que la URL no ha expirado antes de abrir el navegador
        if not helpers.is_url_reachable(data.URBAN_ROUTES_URL):
            raise Exception("Cannot connect to Urban Routes. Check the server is on and still running")
        print("Connected to the Urban Routes server")
        from selenium.webdriver import DesiredCapabilities
        capabilities = DesiredCapabilities.CHROME
        capabilities["goog:loggingPrefs"] = {'performance': 'ALL'}
        cls.driver = webdriver.Chrome()
        cls.driver.implicitly_wait(5)
        cls.routes_page = UrbanRoutesPage(cls.driver)
        cls.routes_page.driver.get(data.URBAN_ROUTES_URL)



    def test_set_route(self):
        address_from = data.ADDRESS_FROM
        address_to = data.ADDRESS_TO
        self.routes_page.set_route(address_from, address_to)

        assert self.routes_page.read_campo_desde() == address_from
        assert self.routes_page.read_campo_hasta() == address_to


    def test_select_plan(self):
        self.routes_page.click_boton_pedir_taxi()
        self.routes_page.click_tarjeta_tarifa_comfort()

        assert self.routes_page.read_tarjeta_de_tarifa_seleccionada() == "Comfort"


    def test_fill_phone_number(self):
        self.routes_page.click_boton_agregar_numero_de_telefono()
        self.routes_page.set_campo_ingresar_numero_de_telefono(data.PHONE_NUMBER)
        self.routes_page.click_boton_siguiente_en_modal_de_numero_de_telefono()
        self.routes_page.set_campo_codigo_sms()
        self.routes_page.click_boton_confirmar_numero_de_telefono()

        assert self.routes_page.read_numero_de_telefono_guardado_en_el_formulario() == data.PHONE_NUMBER


    def test_fill_card(self):
        self.routes_page.click_boton_agregar_metodo_de_pago()
        self.routes_page.click_boton_agregar_tarjeta()
        self.routes_page.set_campo_ingresar_numero_de_tarjeta(data.CARD_NUMBER)
        self.routes_page.set_campo_ingresar_codigo_de_tarjeta(data.CARD_CODE)
        self.routes_page.click_boton_confirmacion_agregar_tarjeta()

        assert self.routes_page.read_tipo_de_metodo_de_pago() == "Tarjeta"

        self.routes_page.click_boton_cerrar_modal_de_agregar_tarjeta()


    def test_comment_for_driver(self):
        self.routes_page.set_campo_ingresar_comentario(data.MESSAGE_FOR_DRIVER)

        assert self.routes_page.read_campo_ingresar_comentario() == data.MESSAGE_FOR_DRIVER


    def test_order_blanket_and_handkerchiefs(self):
        self.routes_page.click_boton_agregar_manta_y_panuelos()

        assert self.routes_page.read_estado_del_boton_agregar_manta_y_panuelos() == True


    def test_order_2_ice_creams(self):
        for _ in range(2):
            self.routes_page.click_boton_sumar_un_helado()

        assert self.routes_page.read_cantidad_de_helados() == '2'


    def test_car_search_model_appears(self):
        self.routes_page.click_boton_para_ordenar_taxi()

        assert self.routes_page.read_modal_de_busqueda_de_automovil() == True


    @classmethod
    def teardown_class(cls):
        cls.driver.quit()