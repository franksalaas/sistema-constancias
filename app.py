from flask import Flask, request, send_file
from generador import generar_pdf, obtener_siguiente_codigo
from base_datos import registrar_constancia, obtener_constancias, buscar_constancia
import os

app = Flask(__name__)


@app.route("/")
def inicio():
    return """
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Sistema de Constancias</title>

        <style>
            * {
                box-sizing: border-box;
                margin: 0;
                padding: 0;
                font-family: Arial, sans-serif;
            }

            body {
                background-color: #f4f6f9;
            }

            .encabezado {
                background-color: #123c69;
                color: white;
                padding: 25px;
                text-align: center;
            }

            .encabezado h1 {
                font-size: 28px;
            }

            .encabezado p {
                margin-top: 8px;
                font-size: 16px;
            }

            .contenedor {
                width: 90%;
                max-width: 1100px;
                margin: 40px auto;
            }

            .bienvenida {
                background: white;
                padding: 30px;
                border-radius: 12px;
                text-align: center;
                box-shadow: 0 3px 10px rgba(0,0,0,0.1);
            }

            .bienvenida h2 {
                color: #123c69;
                margin-bottom: 15px;
            }

            .bienvenida p {
                color: #555;
                margin-bottom: 30px;
            }

            .menu {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
                gap: 20px;
            }

            .tarjeta {
                background: white;
                padding: 30px;
                border-radius: 12px;
                text-align: center;
                box-shadow: 0 3px 10px rgba(0,0,0,0.1);
                transition: 0.2s;
            }

            .tarjeta:hover {
                transform: translateY(-5px);
            }

            .icono {
                font-size: 45px;
                margin-bottom: 15px;
            }

            .tarjeta h3 {
                color: #123c69;
                margin-bottom: 10px;
            }

            .tarjeta p {
                color: #666;
                margin-bottom: 20px;
            }

            .boton {
                display: inline-block;
                background-color: #123c69;
                color: white;
                padding: 12px 25px;
                border-radius: 7px;
                text-decoration: none;
            }

            .boton:hover {
                background-color: #0d2d50;
            }

            footer {
                text-align: center;
                margin-top: 50px;
                padding: 20px;
                color: #777;
            }
        </style>
    </head>

    <body>

        <header class="encabezado">
            <h1>SISTEMA DE CONSTANCIAS</h1>
            <p>Gestión y generación de constancias</p>
        </header>

        <main class="contenedor">

            <section class="bienvenida">
                <h2>Bienvenido al sistema</h2>

                <p>
                    Desde este sistema podrás generar, registrar
                    y verificar constancias de manera rápida y sencilla.
                </p>

                <div class="menu">

                    <div class="tarjeta">
                        <div class="icono">📝</div>
                        <h3>Nueva Constancia</h3>
                        <p>Generar una nueva constancia.</p>
                        <a href="/nueva" class="boton">
                            Crear constancia
                        </a>
                    </div>

                    <div class="tarjeta">
                        <div class="icono">🔎</div>
                        <h3>Verificar</h3>
                        <p>Comprobar la autenticidad de una constancia.</p>
                        <a href="/verificar" class="boton">
                            Verificar
                        </a>
                    </div>

                    <div class="tarjeta">
                        <div class="icono">📋</div>
                        <h3>Registro</h3>
                        <p>Consultar las constancias generadas.</p>
                        <a href="/registro" class="boton">
                            Ver registro
                        </a>
                    </div>

                </div>

            </section>

        </main>

        <footer>
            Sistema de Constancias
        </footer>

    </body>
    </html>
    """


@app.route("/nueva", methods=["GET", "POST"])
def nueva():

    if request.method == "POST":

        nombre = request.form["nombre"]
        escuela = request.form["escuela"]
        periodo = request.form["periodo"]
        actividad = request.form["actividad"]
        fecha = request.form["fecha"]

        # Obtener código consecutivo
        codigo = obtener_siguiente_codigo()

        # Generar PDF
        archivo = generar_pdf(
            nombre,
            escuela,
            periodo,
            fecha,
            codigo
        )

        registrar_constancia(
            codigo,
            nombre,
            escuela,
            periodo,
            fecha,
            os.path.basename(archivo)
        )
        nombre_archivo = os.path.basename(archivo)

        return f"""
        <!DOCTYPE html>
        <html lang="es">

        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">

            <title>Constancia generada</title>

            <style>

                body {{
                    font-family: Arial, sans-serif;
                    background-color: #f4f6f9;
                    margin: 0;
                }}

                .encabezado {{
                    background-color: #123c69;
                    color: white;
                    padding: 25px;
                    text-align: center;
                }}

                .contenedor {{
                    width: 90%;
                    max-width: 700px;
                    margin: 50px auto;
                }}

                .resultado {{
                    background: white;
                    padding: 40px;
                    border-radius: 12px;
                    text-align: center;
                    box-shadow: 0 3px 10px rgba(0,0,0,0.1);
                }}

                h2 {{
                    color: #123c69;
                }}

                .codigo {{
                    background: #f0f3f7;
                    padding: 15px;
                    margin: 20px 0;
                    font-weight: bold;
                    font-size: 18px;
                }}

                .boton {{
                    display: inline-block;
                    background-color: #123c69;
                    color: white;
                    padding: 14px 25px;
                    border-radius: 7px;
                    text-decoration: none;
                    margin: 8px;
                }}

                .boton:hover {{
                    background-color: #0d2d50;
                }}

            </style>

        </head>

        <body>

            <header class="encabezado">
                <h1>SISTEMA DE CONSTANCIAS</h1>
            </header>

            <div class="contenedor">

                <div class="resultado">

                    <h2>✓ Constancia generada correctamente</h2>

                    <div class="codigo">
                        Código: {codigo}
                    </div>

                    <p>
                        <strong>Docente:</strong> {nombre}
                    </p>

                    <p>
                        <strong>Escuela Profesional:</strong> {escuela}
                    </p>

                    <p>
                        <strong>Periodo:</strong> {periodo}
                    </p>

                    <br>

                    <a
                        class="boton"
                        href="/descargar/{nombre_archivo}"
                    >
                        📄 DESCARGAR CONSTANCIA
                    </a>

                    <a
                        class="boton"
                        href="/nueva"
                    >
                        📝 NUEVA CONSTANCIA
                    </a>

                    <br><br>

                    <a href="/">
                        ← Volver al inicio
                    </a>

                </div>

            </div>

        </body>

        </html>
        """

    return """
    <!DOCTYPE html>
    <html lang="es">

    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">

        <title>Nueva Constancia</title>

        <style>

            body {
                font-family: Arial, sans-serif;
                background-color: #f4f6f9;
                margin: 0;
            }

            .encabezado {
                background-color: #123c69;
                color: white;
                padding: 25px;
                text-align: center;
            }

            .contenedor {
                width: 90%;
                max-width: 700px;
                margin: 40px auto;
            }

            .formulario {
                background: white;
                padding: 35px;
                border-radius: 12px;
                box-shadow: 0 3px 10px rgba(0,0,0,0.1);
            }

            h2 {
                color: #123c69;
                text-align: center;
                margin-bottom: 30px;
            }

            label {
                display: block;
                margin-top: 18px;
                margin-bottom: 7px;
                font-weight: bold;
            }

            input {
                width: 100%;
                padding: 12px;
                border: 1px solid #ccc;
                border-radius: 6px;
                font-size: 15px;
            }

            button {
                width: 100%;
                margin-top: 30px;
                padding: 14px;
                background-color: #123c69;
                color: white;
                border: none;
                border-radius: 7px;
                font-size: 16px;
                cursor: pointer;
            }

            button:hover {
                background-color: #0d2d50;
            }

            .volver {
                display: block;
                text-align: center;
                margin-top: 20px;
                color: #123c69;
                text-decoration: none;
            }

        </style>

    </head>

    <body>

        <header class="encabezado">
            <h1>SISTEMA DE CONSTANCIAS</h1>
        </header>

        <div class="contenedor">

            <div class="formulario">

                <h2>Nueva Constancia</h2>

                <form method="POST">

                    <label>Nombre completo</label>
                    <input type="text" name="nombre" required>

                    <label>Escuela Profesional</label>
                    <input type="text" name="escuela" required>

                    <label>Periodo académico</label>
                    <input type="text" name="periodo" required>

                    <label>Actividad</label>
                    <input type="text" name="actividad" required>

                    <label>Fecha</label>
                    <input type="text" name="fecha" required>

                    <button type="submit">
                        GENERAR CONSTANCIA
                    </button>

                </form>

                <a class="volver" href="/">
                    ← Volver al inicio
                </a>

            </div>

        </div>

    </body>

    </html>
    """


@app.route("/descargar/<nombre_archivo>")
def descargar(nombre_archivo):

    carpeta = os.path.abspath("Constancias")

    archivo = os.path.join(
        carpeta,
        nombre_archivo
    )

    if not os.path.exists(archivo):
        return "La constancia no existe.", 404

    return send_file(
        archivo,
        as_attachment=True
    )


@app.route("/verificar", methods=["GET", "POST"])
def verificar():

    resultado = ""

    if request.method == "POST":

        codigo = request.form["codigo"].strip()

        constancia = buscar_constancia(codigo)

        if constancia:

            id_constancia = constancia[0]
            codigo_db = constancia[1]
            docente = constancia[2]
            escuela = constancia[3]
            semestre = constancia[4]
            fecha = constancia[5]

            resultado = f"""
            <div class="valida">

                <div class="icono">
                    ✓
                </div>

                <h2>
                    CONSTANCIA VÁLIDA
                </h2>

                <p class="mensaje">
                    La constancia se encuentra registrada
                    en el sistema.
                </p>

                <div class="datos">

                    <p>
                        <strong>Código:</strong>
                        {codigo_db}
                    </p>

                    <p>
                        <strong>Docente:</strong>
                        {docente}
                    </p>

                    <p>
                        <strong>Escuela Profesional:</strong>
                        {escuela}
                    </p>

                    <p>
                        <strong>Semestre académico:</strong>
                        {semestre}
                    </p>

                    <p>
                        <strong>Fecha:</strong>
                        {fecha}
                    </p>

                </div>

            </div>
            """

        else:

            resultado = """
            <div class="invalida">

                <div class="icono">
                    ✕
                </div>

                <h2>
                    CONSTANCIA NO VÁLIDA
                </h2>

                <p>
                    El código ingresado no se encuentra
                    registrado en nuestro sistema.
                </p>

                <p>
                    Verifique que el código sea correcto.
                </p>

            </div>
            """

    return f"""
    <!DOCTYPE html>

    <html lang="es">

    <head>

        <meta charset="UTF-8">

        <meta
            name="viewport"
            content="width=device-width, initial-scale=1.0"
        >

        <title>Verificar Constancia</title>

        <style>

            * {{
                box-sizing: border-box;
                font-family: Arial, sans-serif;
            }}

            body {{
                margin: 0;
                background-color: #f4f6f9;
            }}

            .encabezado {{
                background-color: #123c69;
                color: white;
                padding: 25px;
                text-align: center;
            }}

            .contenedor {{
                width: 90%;
                max-width: 700px;
                margin: 45px auto;
            }}

            .panel {{
                background-color: white;
                padding: 35px;
                border-radius: 12px;
                box-shadow: 0 3px 10px rgba(0,0,0,0.1);
                text-align: center;
            }}

            h2 {{
                color: #123c69;
            }}

            .descripcion {{
                color: #666;
                margin-bottom: 25px;
            }}

            input {{
                width: 100%;
                padding: 14px;
                border: 1px solid #ccc;
                border-radius: 7px;
                font-size: 16px;
                margin-bottom: 15px;
            }}

            button {{
                width: 100%;
                padding: 14px;
                background-color: #123c69;
                color: white;
                border: none;
                border-radius: 7px;
                font-size: 16px;
                font-weight: bold;
                cursor: pointer;
            }}

            button:hover {{
                background-color: #0d2d50;
            }}

            .valida {{
                margin-top: 30px;
                padding: 25px;
                border: 2px solid #28a745;
                border-radius: 10px;
                background-color: #f1fff4;
            }}

            .valida h2 {{
                color: #218838;
            }}

            .invalida {{
                margin-top: 30px;
                padding: 25px;
                border: 2px solid #dc3545;
                border-radius: 10px;
                background-color: #fff5f5;
            }}

            .invalida h2 {{
                color: #c82333;
            }}

            .icono {{
                font-size: 50px;
                font-weight: bold;
            }}

            .mensaje {{
                color: #555;
            }}

            .datos {{
                text-align: left;
                margin-top: 20px;
                background: white;
                padding: 20px;
                border-radius: 8px;
            }}

            .datos p {{
                margin: 12px 0;
            }}

            .volver {{
                display: inline-block;
                margin-top: 25px;
                color: #123c69;
                text-decoration: none;
                font-weight: bold;
            }}

        </style>

    </head>

    <body>

        <header class="encabezado">

            <h1>
                SISTEMA DE CONSTANCIAS
            </h1>

            <p>
                Verificación de autenticidad
            </p>

        </header>


        <main class="contenedor">

            <section class="panel">

                <h2>
                    🔎 Verificar Constancia
                </h2>

                <p class="descripcion">
                    Ingrese el código de la constancia
                    para comprobar su autenticidad.
                </p>

                <form method="POST">

                    <input
                        type="text"
                        name="codigo"
                        placeholder="VRA-SUTSP-CONSTANCIAS-0001"
                        required
                    >

                    <button type="submit">
                        VERIFICAR CONSTANCIA
                    </button>

                </form>

                {resultado}

                <a
                    class="volver"
                    href="/"
                >
                    ← Volver al inicio
                </a>

            </section>

        </main>

    </body>

    </html>
    """

@app.route("/verificar/<codigo>")
def verificar_codigo(codigo):

    constancia = buscar_constancia(codigo)

    if not constancia:

        return """
        <!DOCTYPE html>
        <html lang="es">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Constancia no válida</title>

            <style>
                body {
                    font-family: Arial, sans-serif;
                    background: #f4f6f9;
                    text-align: center;
                    padding: 50px;
                }

                .panel {
                    background: white;
                    max-width: 600px;
                    margin: auto;
                    padding: 40px;
                    border-radius: 12px;
                    box-shadow: 0 3px 10px rgba(0,0,0,0.1);
                }

                .icono {
                    font-size: 60px;
                    color: #dc3545;
                }

                h1 {
                    color: #c82333;
                }
            </style>
        </head>

        <body>

            <div class="panel">

                <div class="icono">✕</div>

                <h1>CONSTANCIA NO VÁLIDA</h1>

                <p>
                    El código de la constancia no se encuentra
                    registrado en el sistema.
                </p>

                <p>
                    <strong>Código:</strong>
                    """ + codigo + """
                </p>

            </div>

        </body>
        </html>
        """

    id_constancia = constancia[0]
    codigo_db = constancia[1]
    docente = constancia[2]
    escuela = constancia[3]
    semestre = constancia[4]
    fecha = constancia[5]

    return f"""
    <!DOCTYPE html>

    <html lang="es">

    <head>

        <meta charset="UTF-8">

        <meta
            name="viewport"
            content="width=device-width, initial-scale=1.0"
        >

        <title>Constancia válida</title>

        <style>

            body {{
                font-family: Arial, sans-serif;
                background: #f4f6f9;
                margin: 0;
                padding: 30px;
            }}

            .panel {{
                background: white;
                max-width: 700px;
                margin: 30px auto;
                padding: 40px;
                border-radius: 12px;
                box-shadow: 0 3px 10px rgba(0,0,0,0.1);
            }}

            .encabezado {{
                background: #123c69;
                color: white;
                padding: 20px;
                text-align: center;
                border-radius: 10px;
            }}

            .valida {{
                text-align: center;
                margin-top: 30px;
            }}

            .icono {{
                font-size: 60px;
                color: #28a745;
            }}

            h2 {{
                color: #218838;
            }}

            .datos {{
                text-align: left;
                margin-top: 30px;
                background: #f8f9fa;
                padding: 25px;
                border-radius: 10px;
            }}

            .datos p {{
                margin: 15px 0;
            }}

            .codigo {{
                color: #123c69;
                font-weight: bold;
            }}

        </style>

    </head>

    <body>

        <div class="panel">

            <div class="encabezado">

                <h1>
                    SISTEMA DE CONSTANCIAS
                </h1>

                <p>
                    Verificación de autenticidad
                </p>

            </div>

            <div class="valida">

                <div class="icono">
                    ✓
                </div>

                <h2>
                    CONSTANCIA VÁLIDA
                </h2>

                <p>
                    Esta constancia se encuentra
                    registrada en el sistema.
                </p>

            </div>

            <div class="datos">

                <p>
                    <strong>Código:</strong><br>
                    <span class="codigo">
                        {codigo_db}
                    </span>
                </p>

                <p>
                    <strong>Docente:</strong><br>
                    {docente}
                </p>

                <p>
                    <strong>Escuela Profesional:</strong><br>
                    {escuela}
                </p>

                <p>
                    <strong>Semestre académico:</strong><br>
                    {semestre}
                </p>

                <p>
                    <strong>Fecha:</strong><br>
                    {fecha}
                </p>

            </div>

        </div>

    </body>

    </html>
    """

@app.route("/registro")
def registro():

    constancias = obtener_constancias()

    filas = ""

    for constancia in constancias:

        id_constancia = constancia[0]
        codigo = constancia[1]
        docente = constancia[2]
        escuela = constancia[3]
        semestre = constancia[4]
        fecha = constancia[5]
        archivo = constancia[6]

        filas += f"""
        <tr>

            <td>{id_constancia}</td>

            <td>
                <strong>{codigo}</strong>
            </td>

            <td>
                {docente}
            </td>

            <td>
                {escuela}
            </td>

            <td>
                {semestre}
            </td>

            <td>
                {fecha}
            </td>

            <td>

                <a
                    class="boton"
                    href="/descargar/{archivo}"
                >
                    📄 PDF
                </a>

            </td>

        </tr>
        """

    if not filas:

        filas = """
        <tr>

            <td
                colspan="7"
                class="sin-registros"
            >
                No existen constancias registradas.
            </td>

        </tr>
        """

    return f"""
    <!DOCTYPE html>

    <html lang="es">

    <head>

        <meta charset="UTF-8">

        <meta
            name="viewport"
            content="width=device-width, initial-scale=1.0"
        >

        <title>Registro de Constancias</title>

        <style>

            * {{
                box-sizing: border-box;
                font-family: Arial, sans-serif;
            }}

            body {{
                margin: 0;
                background-color: #f4f6f9;
            }}

            .encabezado {{
                background-color: #123c69;
                color: white;
                padding: 25px;
                text-align: center;
            }}

            .contenedor {{
                width: 95%;
                max-width: 1400px;
                margin: 35px auto;
            }}

            .panel {{
                background-color: white;
                padding: 30px;
                border-radius: 12px;
                box-shadow: 0 3px 10px rgba(0,0,0,0.1);
            }}

            h2 {{
                color: #123c69;
                text-align: center;
                margin-bottom: 25px;
            }}

            .tabla-contenedor {{
                overflow-x: auto;
            }}

            table {{
                width: 100%;
                border-collapse: collapse;
                min-width: 1000px;
            }}

            th {{
                background-color: #123c69;
                color: white;
                padding: 14px;
                text-align: left;
            }}

            td {{
                padding: 12px;
                border-bottom: 1px solid #ddd;
            }}

            tr:hover {{
                background-color: #f5f7fa;
            }}

            .boton {{
                display: inline-block;
                background-color: #123c69;
                color: white;
                padding: 8px 12px;
                border-radius: 6px;
                text-decoration: none;
                font-size: 13px;
            }}

            .boton:hover {{
                background-color: #0d2d50;
            }}

            .sin-registros {{
                text-align: center;
                padding: 30px;
                color: #777;
            }}

            .volver {{
                display: inline-block;
                margin-top: 25px;
                color: #123c69;
                text-decoration: none;
                font-weight: bold;
            }}

        </style>

    </head>

    <body>

        <header class="encabezado">

            <h1>
                SISTEMA DE CONSTANCIAS
            </h1>

            <p>
                Registro de constancias generadas
            </p>

        </header>


        <main class="contenedor">

            <section class="panel">

                <h2>
                    📋 Registro de Constancias
                </h2>

                <div class="tabla-contenedor">

                    <table>

                        <thead>

                            <tr>

                                <th>N.º</th>

                                <th>Código</th>

                                <th>Docente</th>

                                <th>Escuela Profesional</th>

                                <th>Semestre</th>

                                <th>Fecha</th>

                                <th>Archivo</th>

                            </tr>

                        </thead>

                        <tbody>

                            {filas}

                        </tbody>

                    </table>

                </div>

                <a
                    class="volver"
                    href="/"
                >
                    ← Volver al inicio
                </a>

            </section>

        </main>

    </body>

    </html>
    """


if __name__ == "__main__":
    app.run(debug=True)