import requests

# URL base para la API de productos
base_url = "https://api.escuelajs.co/api/v1/products/"

def get_all_products():
    """Consulta y muestra todos los productos."""
    try:
        response = requests.get(base_url)
        print("\n--- PRODUCTOS DISPONIBLES ---")
        if response.status_code == 200:
            for product in response.json():
                print(f"ID: {product['id']} | Título: {product['title']} | Precio: ${product['price']}")
        else:
            print(f"Error al obtener productos. Código de estado: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"Error de conexión: {e}")

def get_specific_product():
    """Consulta un producto específico por su ID."""
    try:
        product_id = int(input("Ingrese el ID del producto a buscar: "))
        response = requests.get(f"{base_url}{product_id}")
        if response.status_code == 200:
            product = response.json()
            print("\n--- DETALLES DEL PRODUCTO ---")
            print(f"ID: {product['id']}")
            print(f"Título: {product['title']}")
            print(f"Precio: ${product['price']}")
            print(f"Descripción: {product['description']}")
            print(f"Imagen: {product['images'][0]}")
        elif response.status_code == 404:
            print("Producto no encontrado. Verifique el ID.")
        else:
            print(f"Error al obtener el producto. Código de estado: {response.status_code}")
    except ValueError:
        print("Entrada inválida. Debe ingresar un número.")
    except requests.exceptions.RequestException as e:
        print(f"Error de conexión: {e}")

def create_product():
    """Crea un nuevo producto en la API."""
    try:
        title = input("Título del producto: ")
        price = int(input("Precio: "))
        description = input("Descripción: ")
        images = input("URL de la imagen (opcional): ").strip()
        
        new_product = {
            "title": title,
            "price": price,
            "description": description,
            "images": [images],
            "categoryId": 1, 
            "images": ["https://placeimg.com/640/480/any"]
        }
        
        response = requests.post(base_url, json=new_product)
        if response.status_code == 201:
            print("\n✅ ¡Producto creado exitosamente!")
        else:
            print(f"Error al crear producto. Código de estado: {response.status_code}")
    except ValueError:
        print("Entrada inválida. El precio debe ser un número.")
    except requests.exceptions.RequestException as e:
        print(f"Error de conexión: {e}")

def update_product():
    """Actualiza un producto existente por su ID."""
    try:
        product_id = int(input("Ingrese el ID del producto a actualizar: "))
        title = input("Nuevo título (dejar en blanco para no cambiar): ")
        price_input = float(input("Nuevo precio (dejar en blanco para no cambiar): "))
        description = input("Nueva descripción (dejar en blanco para no cambiar): ")
        images  = input("Nueva URL de la imagen (opcional): ").strip()
        if not images:
            images = "https://placeimg.com/640/480/any"

        product_updated = {
            "title": title,
            "price": price_input,
            "description": description,
            "images": [images]
        }
        response =requests.put(f"{base_url}{product_id}", json=product_updated)

        if response.status_code == 200:
            print("\n✅ ¡Producto actualizado exitosamente!")
        elif response.status_code == 404:
            print("Producto no encontrado. No se puede actualizar.")
        else:
            print(f"\n❌ Error al actualizar producto. Código de estado: {response.status_code}")
            try:
                # Intenta imprimir el mensaje de error de la API si la respuesta es JSON
                error_data = response.json()
                print("Mensaje de error del servidor:", error_data)
            except requests.exceptions.JSONDecodeError:
                # Si no es JSON, imprime el texto de la respuesta
                print("Respuesta de error (no JSON):", response.text)

    except ValueError:
        print("\nEntrada inválida. Asegúrate de ingresar números para el ID y el precio.")
    except requests.exceptions.RequestException as e:
        print(f"\nError de conexión: {e}")

def delete_product():
    """Elimina un producto por su ID."""
    try:
        product_id = int(input("Ingrese el ID del producto a eliminar: "))
        response = requests.delete(f"{base_url}{product_id}")
        if response.status_code == 200:
            print(f"\n✅ ¡Producto con ID {product_id} eliminado exitosamente!")
        elif response.status_code == 404:
            print("Producto no encontrado. No se puede eliminar.")
        else:
            print(f"Error al eliminar producto. Código de estado: {response.status_code}")
    except ValueError:
        print("Entrada inválida. Debe ingresar un número.")
    except requests.exceptions.RequestException as e:
        print(f"Error de conexión: {e}")

# Bucle principal para mostrar el menú
while True:
    print("\n" + "="*60)
    print("      ¡Bienvenido al sistema de gestión de productos!")
    print("="*60)
    print("1. 🔍GET    - Consultar todos los productos")
    print("2. 🔍GET    - Consultar producto específico")
    print("3. ✍🏻POST   - Crear nuevo producto")
    print("4. 📝PUT    - Actualizar producto existente")
    print("5. ⛔DELETE - Eliminar producto")
    print("6. Salir")
    print("-" * 60)

    option = input("Selecciona una opción (1-6): ")

    if option == "1":
        get_all_products()
    elif option == "2":
        get_specific_product()
    elif option == "3":
        create_product()
    elif option == "4":
        update_product()
    elif option == "5":
        delete_product()
    elif option == "6":
        print("\n👋 ¡Gracias por usar el sistema! ¡Hasta luego!")
        break
    else:
        print("\n❌ Opción no válida. Por favor, selecciona un número del 1 al 6.")