Se agrego un nuevo parámetro escala en el constructor

Se agregó escala: float = 1.0 como parámetro del __init__. Recibe un valor decimal y tiene 1.0 como valor por defecto, lo que mantiene el comportamiento original sin cambios visibles.

Se modificó el método dibujar() para aplicar el factor de escala usando scale() de p5, envuelto en push_matrix() / pop_matrix() para que la transformación no afecte otros elementos del canvas.

Se actualizó la instanciación de Ventana para pasar la escala como argumento. Se incluyen los tres escenarios listos para activar.