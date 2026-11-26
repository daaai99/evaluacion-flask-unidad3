from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
app.secret_key = 'iplacex_diseno_web_clave_secreta'

# Listas en memoria para cumplir con el criterio 10 de la pauta de evaluación:
# "La manipulación de registros almacenados en memoria se realiza mediante formularios"
historial_evaluaciones = []
historial_nombres = []


@app.route('/')
def index():
    """Ruta principal que renderiza el menú con los dos botones."""
    return render_template('index.html')


@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    """
    Ejercicio 1: Formulario de Notas y Asistencia.
    Recibe 3 notas (10 a 70) y una asistencia (0 a 100).
    Calcula el promedio y determina si aprueba (promedio >= 40 y asistencia >= 75).
    """
    resultado = None
    nota1 = ''
    nota2 = ''
    nota3 = ''
    asistencia = ''

    if request.method == 'POST':
        try:
            # Obtener datos del formulario
            nota1 = float(request.form.get('nota1', 0))
            nota2 = float(request.form.get('nota2', 0))
            nota3 = float(request.form.get('nota3', 0))
            asistencia = float(request.form.get('asistencia', 0))

            # Validación de rangos según requerimiento
            if not (10 <= nota1 <= 70 and 10 <= nota2 <= 70 and 10 <= nota3 <= 70):
                error_msg = "Las notas deben estar comprendidas entre 10 y 70."
                return render_template('ejercicio1.html', error=error_msg,
                                       nota1=request.form.get('nota1'),
                                       nota2=request.form.get('nota2'),
                                       nota3=request.form.get('nota3'),
                                       asistencia=request.form.get('asistencia'))

            if not (0 <= asistencia <= 100):
                error_msg = "La asistencia debe estar comprendida entre 0% y 100%."
                return render_template('ejercicio1.html', error=error_msg,
                                       nota1=request.form.get('nota1'),
                                       nota2=request.form.get('nota2'),
                                       nota3=request.form.get('nota3'),
                                       asistencia=request.form.get('asistencia'))

            # Cálculo de promedio
            promedio = (nota1 + nota2 + nota3) / 3

            # Condición de aprobación: promedio >= 40 y asistencia >= 75%
            if promedio >= 40 and asistencia >= 75:
                estado = "APROBADO"
            else:
                estado = "REPROBADO"

            # Formatear el promedio a 1 decimal como en la pauta (ej: 55.0)
            promedio_formateado = round(promedio, 1)

            resultado = {
                'promedio': f"{promedio_formateado:.1f}",
                'estado': estado
            }

            # Guardar en memoria (criterio 10 de la pauta)
            historial_evaluaciones.append({
                'notas': [nota1, nota2, nota3],
                'asistencia': asistencia,
                'promedio': promedio_formateado,
                'estado': estado
            })

            # Devolver valores originales como enteros si no tienen decimales para coincidir con la captura
            n1_val = int(nota1) if nota1.is_integer() else nota1
            n2_val = int(nota2) if nota2.is_integer() else nota2
            n3_val = int(nota3) if nota3.is_integer() else nota3
            asis_val = int(asistencia) if asistencia.is_integer() else asistencia

            return render_template('ejercicio1.html',
                                   resultado=resultado,
                                   nota1=n1_val,
                                   nota2=n2_val,
                                   nota3=n3_val,
                                   asistencia=asis_val)

        except (ValueError, TypeError):
            error_msg = "Por favor ingrese valores numéricos válidos."
            return render_template('ejercicio1.html', error=error_msg)

    return render_template('ejercicio1.html', resultado=resultado)


@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    """
    Ejercicio 2: Formulario de Nombres.
    Recibe 3 nombres diferentes.
    Determina el nombre con mayor cantidad de caracteres y muestra su conteo.
    """
    resultado = None
    nombre1 = ''
    nombre2 = ''
    nombre3 = ''

    if request.method == 'POST':
        nombre1 = request.form.get('nombre1', '').strip()
        nombre2 = request.form.get('nombre2', '').strip()
        nombre3 = request.form.get('nombre3', '').strip()

        if not nombre1 or not nombre2 or not nombre3:
            error_msg = "Por favor complete los tres nombres."
            return render_template('ejercicio2.html', error=error_msg,
                                   nombre1=nombre1, nombre2=nombre2, nombre3=nombre3)

        # Lista de nombres recibidos
        lista_nombres = [nombre1, nombre2, nombre3]

        # Encontrar el nombre con mayor longitud (len)
        nombre_mayor = max(lista_nombres, key=len)
        cantidad_caracteres = len(nombre_mayor)

        resultado = {
            'nombre_mayor': nombre_mayor,
            'cantidad': cantidad_caracteres
        }

        # Guardar en memoria (criterio 10 de la pauta)
        historial_nombres.append({
            'nombres': lista_nombres,
            'mayor': nombre_mayor,
            'caracteres': cantidad_caracteres
        })

        return render_template('ejercicio2.html',
                               resultado=resultado,
                               nombre1=nombre1,
                               nombre2=nombre2,
                               nombre3=nombre3)

    return render_template('ejercicio2.html', resultado=resultado)


if __name__ == '__main__':
    # Ejecución en modo desarrollo con debug habilitado
    app.run(debug=True, port=5000)
