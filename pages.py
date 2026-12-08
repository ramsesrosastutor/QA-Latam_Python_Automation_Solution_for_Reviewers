"""Page Object de Urban Routes para automatizar la solicitud de un taxi."""

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

import helpers


class UrbanRoutesPage:
    """Encapsula los localizadores y las interacciones con Urban Routes.

    Los métodos get_ devuelven WebElements.
    Los métodos set_ y click_ realizan acciones.
    Los métodos read_ consultan valores o estados.

    Las aserciones de cada escenario pertenecen al archivo de pruebas.
    """
    # Localizadores de la interfaz

    # Configuración de la ruta
    campo_desde = (By.ID, "from")
    campo_hasta = (By.ID, "to")

    # Solicitud inicial y selección de tarifa
    boton_pedir_taxi = (
        By.XPATH,
        '//button[contains(text(), "Pedir un taxi")]'
    )

    tarjeta_tarifa_comfort = (
        By.XPATH,
        '//div[contains(text(), "Comfort")]'
    )

    tarjeta_de_tarifa_seleccionada = (
        By.XPATH,
        '//div[@class="tcard active"]//div[@class="tcard-title"]'
    )

    # Agregar numero de telefono
    boton_agregar_numero_de_telefono = (
        By.XPATH,
        '//div[@class="np-button"]//div[contains(text(), "Número de teléfono")]')

    campo_ingresar_numero_de_telefono = (
        By.ID,
        'phone'
    )
    boton_siguiente_en_modal_de_numero_de_telefono = (
        By.CSS_SELECTOR,
        '.full'
    )

    campo_codigo_sms = (
        By.ID,
        'code'
    )

    boton_confirmar_numero_de_telefono = (
        By.XPATH,
        '//button[contains(text(), "Confirmar")]'
    )

    numero_de_telefono_guardado_en_el_formulario = (
        By.CLASS_NAME,
        'np-text'
    )

    # Agregar metodo de pago
    boton_agregar_metodo_de_pago = (
        By.XPATH,
        '//div[@class="pp-button filled"]//div[contains(text(), "Método de pago")]'
    )

    boton_agregar_tarjeta = (
        By.XPATH,
        '//div[contains(text(), "Agregar tarjeta")]'
    )

    campo_ingresar_numero_de_tarjeta = (
        By.ID,
        'number'
    )

    campo_ingresar_codigo_de_tarjeta = (
        By.XPATH,
        '//input[@class="card-input" and @id="code"]'
    )

    boton_confirmacion_agregar_tarjeta = (
        By.XPATH,
        '//button[contains(text(), "Agregar")]'
    )

    tipo_de_metodo_de_pago = (
        By.CLASS_NAME,
        'pp-value-text'
    )

    boton_cerrar_modal_de_agregar_tarjeta = (
        By.XPATH,
        '//div[@class="payment-picker open"]//button[@class="close-button section-close"]'
    )

    # Comentario para el conductor
    campo_ingresar_comentario = (
        By.ID,
        'comment'
    )

    # Agregar manta y pañuelos
    boton_agregar_manta_y_panuelos = (
        By.CLASS_NAME,
        'switch'
    )

    estado_del_boton_agregar_manta_y_panuelos = (
        By.CLASS_NAME,
        'switch-input'
    )

    # Servicios adicionales: helados
    boton_sumar_un_helado = (
        By.CLASS_NAME,
        'counter-plus'
    )

    cantidad_de_helados = (
        By.CLASS_NAME,
        'counter-value'
    )

    # Pedir un taxi
    boton_para_ordenar_taxi = (
        By.CLASS_NAME,
        'smart-button-wrapper'
    )


    modal_de_busqueda_de_automovil = (
        By.CLASS_NAME,
        'order-body'
    )

    # ------------------------------------------------------------------------
    # Inicialización
    # ------------------------------------------------------------------------

    def __init__(self, driver):
        """Recibe el WebDriver existente y configura la espera explícita."""
        self.driver = driver
        self.wait = WebDriverWait(driver, 5)

    # ------------------------------------------------------------------------
    # 1. Configuración de la ruta
    # ------------------------------------------------------------------------

    def get_campo_desde(self):
        """Localiza el campo Desde y devuelve el WebElement visible."""
        return self.wait.until(
            EC.visibility_of_element_located(self.campo_desde)
        )

    def set_campo_desde(self, from_address):
        self.get_campo_desde().send_keys(from_address)

    def get_campo_hasta(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.campo_hasta)
        )

    def set_campo_hasta(self, to_address):
        self.get_campo_hasta().send_keys(to_address)

    def read_campo_desde(self):
        """Devuelve la dirección de origen actualmente ingresada."""
        return self.get_campo_desde().get_property('value')

    def read_campo_hasta(self):
        """Devuelve la dirección de destino actualmente ingresada."""
        return self.get_campo_hasta().get_property('value')

    def set_route(self, address_from, address_to):
        """Ingresa las direcciones de origen y destino del viaje."""
        self.set_campo_desde(address_from)
        self.set_campo_hasta(address_to)

    # ------------------------------------------------------------------------
    # 2. Selecciona la Tarifa
    # ------------------------------------------------------------------------

    def get_boton_pedir_taxi(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.boton_pedir_taxi)
        )

    # Hacer clic en el botón para pedir taxi
    def click_boton_pedir_taxi(self):
        self.get_boton_pedir_taxi().click()

    def get_tarjeta_tarifa_comfort(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.tarjeta_tarifa_comfort)
        )

    def click_tarjeta_tarifa_comfort(self):
        self.get_tarjeta_tarifa_comfort().click()

    def get_tarjeta_de_tarifa_seleccionada(self):
        return self.wait.until(
            EC.presence_of_element_located(self.tarjeta_de_tarifa_seleccionada)
        )

    def read_tarjeta_de_tarifa_seleccionada(self):
        """Devuelve el texto de la tarifa seleccionada."""
        return self.get_tarjeta_de_tarifa_seleccionada().text

    # ------------------------------------------------------------------------
    # 3. Agregar numero de telefono
    # ------------------------------------------------------------------------

    def get_boton_agregar_numero_de_telefono(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.boton_agregar_numero_de_telefono)
        )

    def click_boton_agregar_numero_de_telefono(self):
        self.get_boton_agregar_numero_de_telefono().click()

    def get_campo_ingresar_numero_de_telefono(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.campo_ingresar_numero_de_telefono)
        )

    def set_campo_ingresar_numero_de_telefono(self, numero_de_telefono):
        self.get_campo_ingresar_numero_de_telefono().send_keys(numero_de_telefono)

    def get_boton_siguiente_en_modal_de_numero_de_telefono(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.boton_siguiente_en_modal_de_numero_de_telefono)
        )

    def click_boton_siguiente_en_modal_de_numero_de_telefono(self):
        self.get_boton_siguiente_en_modal_de_numero_de_telefono().click()

    def get_campo_codigo_sms(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.campo_codigo_sms)
        )

    def set_campo_codigo_sms(self):
        """Recupera e ingresa el código SMS del entorno de pruebas."""

        # El helper obtiene el código desde los registros del navegador.
        codigo_sms = helpers.retrieve_phone_code(self.driver)

        self.get_campo_codigo_sms().send_keys(codigo_sms)

    def get_boton_confirmar_numero_de_telefono(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.boton_confirmar_numero_de_telefono)
        )

    def click_boton_confirmar_numero_de_telefono(self):
        self.get_boton_confirmar_numero_de_telefono().click()

    def get_numero_de_telefono_guardado_en_el_formulario(self):
        return self.wait.until(
            EC.presence_of_element_located(self.numero_de_telefono_guardado_en_el_formulario)
        )

    def read_numero_de_telefono_guardado_en_el_formulario(self):
        web_element = self.get_numero_de_telefono_guardado_en_el_formulario().text
        return web_element

    # ------------------------------------------------------------------------
    # 4. Agregar Metodo de Pago
    # ------------------------------------------------------------------------

    def get_boton_agregar_metodo_de_pago(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.boton_agregar_metodo_de_pago)
        )

    def click_boton_agregar_metodo_de_pago(self):
        self.get_boton_agregar_metodo_de_pago().click()

    def get_boton_agregar_tarjeta(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.boton_agregar_tarjeta)
        )

    def click_boton_agregar_tarjeta(self):
        self.get_boton_agregar_tarjeta().click()

    def get_campo_ingresar_numero_de_tarjeta(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.campo_ingresar_numero_de_tarjeta)
        )

    def set_campo_ingresar_numero_de_tarjeta(self, numero_de_tarjeta):
        self.get_campo_ingresar_numero_de_tarjeta().send_keys(numero_de_tarjeta)

    def get_campo_ingresar_codigo_de_tarjeta(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.campo_ingresar_codigo_de_tarjeta)
        )

    def set_campo_ingresar_codigo_de_tarjeta(self, codigo_de_tarjeta):
        self.get_campo_ingresar_codigo_de_tarjeta().send_keys(codigo_de_tarjeta)

    def get_boton_confirmacion_agregar_tarjeta(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.boton_confirmacion_agregar_tarjeta)
        )

    def click_boton_confirmacion_agregar_tarjeta(self):
        """Retira el foco del campo de código y confirma la tarjeta."""

        # TAB cambia el foco antes de confirmar el metodo de pago.
        self.get_campo_ingresar_codigo_de_tarjeta().send_keys(Keys.TAB)

        self.get_boton_confirmacion_agregar_tarjeta().click()

    def get_boton_cerrar_modal_de_agregar_tarjeta(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.boton_cerrar_modal_de_agregar_tarjeta)
        )

    def click_boton_cerrar_modal_de_agregar_tarjeta(self):
        self.get_boton_cerrar_modal_de_agregar_tarjeta().click()

    def get_tipo_de_metodo_de_pago(self):
        return self.wait.until(
            EC.presence_of_element_located(self.tipo_de_metodo_de_pago)
        )

    def read_tipo_de_metodo_de_pago(self):
        web_element = self.get_tipo_de_metodo_de_pago().text
        return web_element

    # ------------------------------------------------------------------------
    # 5. Ingresar comentario para el conductor
    # ------------------------------------------------------------------------

    def get_campo_ingresar_comentario(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.campo_ingresar_comentario)
        )

    def set_campo_ingresar_comentario(self, comentario):
        self.get_campo_ingresar_comentario().send_keys(comentario)

    def read_campo_ingresar_comentario(self):
        web_element = self.get_campo_ingresar_comentario().get_property('value')
        return web_element

    # ----------------------------------------------------------------------
    # 6. Servicios adicionales: manta y pañuelos
    # ----------------------------------------------------------------------

    def get_boton_agregar_manta_y_panuelos(self):
        """Espera a que el control de manta y pañuelos sea clickeable."""
        return self.wait.until(
            EC.element_to_be_clickable(
                self.boton_agregar_manta_y_panuelos
            )
        )

    def click_boton_agregar_manta_y_panuelos(self):
        """Activa el estado de la opción de manta y pañuelos."""
        self.get_boton_agregar_manta_y_panuelos().click()

    def get_estado_del_boton_agregar_manta_y_panuelos(self):
        """Localiza en el DOM el elemento que representa el estado de la opción manta y pañuelos."""
        return self.wait.until(
            EC.presence_of_element_located(
                self.estado_del_boton_agregar_manta_y_panuelos
            )
        )

    def read_estado_del_boton_agregar_manta_y_panuelos(self):
        """Devuelve el estado booleano de la propiedad checked."""
        web_element = self.get_estado_del_boton_agregar_manta_y_panuelos().get_property('checked')
        return web_element

    # ------------------------------------------------------------------------
    # 7. Agregar dos helados
    # ------------------------------------------------------------------------

    def get_boton_sumar_un_helado(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.boton_sumar_un_helado)
        )

    def click_boton_sumar_un_helado(self):
        self.get_boton_sumar_un_helado().click()

    def get_cantidad_de_helados(self):
        return self.wait.until(
            EC.presence_of_element_located(self.cantidad_de_helados)
        )

    def read_cantidad_de_helados(self):
        web_element = self.get_cantidad_de_helados().text
        return web_element

    # ------------------------------------------------------------------------
    # 8. Ordenar Taxi
    # ------------------------------------------------------------------------

    def get_boton_para_ordenar_taxi(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.boton_para_ordenar_taxi)
        )

    def click_boton_para_ordenar_taxi(self):
        self.get_boton_para_ordenar_taxi().click()

    def get_modal_de_busqueda_de_automovil(self):
        return self.wait.until(
            EC.presence_of_element_located(self.modal_de_busqueda_de_automovil)
        )

    def read_modal_de_busqueda_de_automovil(self):
        web_element = self.get_modal_de_busqueda_de_automovil().is_displayed()
        return web_element