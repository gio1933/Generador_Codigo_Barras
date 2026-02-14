import barcode
from barcode.writer import ImageWriter
from IPython.display import Image, display

barcode_number = '123456789012' 

try:
    vis_writer = ImageWriter()
    
    barcode_image = barcode.get('ean13', barcode_number, writer=vis_writer)
    
    barcode_filename = 'mi_codigo_barra'
    ruta_guardada = barcode_image.save(barcode_filename)

    display(Image(filename=ruta_guardada))
    
except Exception as e:
    print(f"Error detectado: {e}")