import barcode #pip install barcode
from barcode.writer import ImageWriter #pip install python-barcode pillow
from IPython.display import Image, display #pip install ipython
import random

# Generamos 12 dígitos aleatorios (EAN-13 usa 12 + 1 de control)
barcode_number = ''.join([str(random.randint(0, 9)) for _ in range(12)])

try:
    # Configuración del renderizador de imagen
    vis_writer = ImageWriter()
    
    # Creación del objeto barcode (formato EAN-13)
    # La librería calculará el dígito de control final automáticamente
    barcode_image = barcode.get('ean13', barcode_number, writer=vis_writer)
    
    # Nombre del archivo basado en el número generado para evitar sobreescritura
    barcode_filename = f'barcode_{barcode_number}'
    ruta_guardada = barcode_image.save(barcode_filename)

    print(f"Código generado: {barcode_number}")
    display(Image(filename=ruta_guardada))
    
except Exception as e:
    print(f"Error detectado: {e}")
