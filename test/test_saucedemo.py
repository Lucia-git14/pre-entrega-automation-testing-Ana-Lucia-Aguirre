import pytest
from selenium.webdriver.common.by import By
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),'..')))

from utils.helpers import login_saucedemo, get_driver



@pytest.fixture(scope="session")
def driver():
    driver = get_driver()

    yield driver              #le doy al navegador el driver correcto
    driver.quit()

def test_login(driver):
    login_saucedemo(driver)

    assert "/inventory.html" in driver.current_url
    titulo = driver.find_element(By.CSS_SELECTOR, "div.header_secondary_container .title").text  #Dentro del padre [Primer Div] buscará la siguiente clase llamada "title"
    assert titulo == "Products"

def test_catalogo(driver):
    login_saucedemo(driver)
  
    productos = driver.find_elements(By.CLASS_NAME, "inventory_item")
    assert len(productos) > 0    #Para saber si tiene o no items


def test_carrito(driver):
    login_saucedemo(driver)

    productos = driver.find_elements(By.CLASS_NAME, "inventory_item")
    totalProductos = len(productos)
    productos[0].find_element(By.TAG_NAME,"button").click()   #Como accedo por etiqueta, uso el button. Solo se agrega un producto al carrito con esta línea de código
    #Como se que hay solo un botón por producto, en la lista productos[0] busco con find_element (en singular)
    numCarrito = driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text

    assert int(numCarrito) > 0 
    