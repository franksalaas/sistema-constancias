from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import cm
from reportlab.pdfbase.pdfmetrics import stringWidth
import qrcode
import os


ancho, alto = A4

margen_izq = 2.5 * cm
margen_der = 2.5 * cm

ancho_texto = ancho - margen_izq - margen_der


def obtener_siguiente_codigo():

    carpeta = "Constancias"

    if not os.path.exists(carpeta):
        os.makedirs(carpeta)

    numero = 1

    while True:

        codigo = f"VRA-SUTSP-CONSTANCIAS-{numero:04d}"

        archivo = os.path.join(
            carpeta,
            f"Constancia_{codigo}.pdf"
        )

        if not os.path.exists(archivo):

            return codigo

        numero += 1
# ==========================================
# GENERAR PDF
# ==========================================

def generar_pdf(
    docente,
    escuela,
    semestre,
    fecha,
    codigo
):

    carpeta = "Constancias"

    if not os.path.exists(carpeta):
        os.makedirs(carpeta)

    archivo = os.path.join(
        carpeta,
        f"Constancia_{codigo}.pdf"
    )

    pdf = canvas.Canvas(
        archivo,
        pagesize=A4
    )

    # ======================================
    # ENCABEZADO
    # ======================================

    y = alto - 5.8 * cm

    pdf.setFont(
        "Helvetica-Oblique",
        8
    )

    pdf.drawCentredString(
        ancho / 2,
        y,
        "“Año de la Esperanza y el "
        "Fortalecimiento de la Democracia”"
    )

    # ======================================
    # TÍTULO
    # ======================================

    y -= 1.7 * cm

    pdf.setFont(
        "Helvetica-Bold",
        21
    )

    pdf.drawCentredString(
        ancho / 2,
        y,
        "CONSTANCIA DE TUTORÍA"
    )

    pdf.setLineWidth(1.5)

    pdf.line(
        5.5 * cm,
        y - 0.1 * cm,
        ancho - 5.5 * cm,
        y - 0.1 * cm
    )

    # ======================================
    # TEXTO INICIAL
    # ======================================

    y -= 1.3 * cm

    texto = (
        "El que suscribe, Jefe (e) de la Sub "
        "Unidad de Tutoría y Servicio "
        "Psicopedagógico de la Universidad "
        "Nacional del Altiplano de Puno."
    )

    pdf.setFont(
        "Helvetica",
        11
    )

    pdf.drawString(
        margen_izq,
        y,
        texto
    )

    # ======================================
    # HACE CONSTAR
    # ======================================

    y -= 1.3 * cm

    pdf.setFont(
        "Helvetica-Bold",
        13
    )

    pdf.drawCentredString(
        ancho / 4.2,
        y,
        "HACE CONSTAR QUE:"
    )

    # ======================================
    # TEXTO PRINCIPAL
    # ======================================

    y -= 1.0 * cm

    pdf.setFont(
        "Helvetica",
        11
    )

    texto_principal = (
        f"El/La docente {docente}. Ha realizado "
        f"LA LABOR DE DOCENTE TUTOR en la "
        f"Escuela Profesional de {escuela}, "
        f"en concordancia al reglamento y "
        f"normatividad del “Sistema de Tutoría "
        f"Universitaria” (aprobado según la "
        f"Resolución Rectoral N° 2480-2025-R-UNA). "
        f"El mismo que se evidencia en el sistema "
        f"de Tutoría e informado por el coordinador "
        f"de tutoría durante el semestre académico: "
        f"{semestre}."
    )

    # Dividir texto en líneas

    palabras = texto_principal.split()

    linea = ""

    for palabra in palabras:

        prueba = (
            linea + " " + palabra
        ).strip()

        if stringWidth(
            prueba,
            "Helvetica",
            11
        ) <= ancho_texto:

            linea = prueba

        else:

            pdf.drawString(
                margen_izq,
                y,
                linea
            )

            y -= 0.72 * cm

            linea = palabra

    if linea:

        pdf.drawString(
            margen_izq,
            y,
            linea
        )

        y -= 0.72 * cm

    # ======================================
    # PÁRRAFO FINAL
    # ======================================

    y -= 0.5 * cm

    pdf.setFont(
        "Helvetica",
        11
    )

    pdf.drawString(
        margen_izq,
        y,
        "Se expide la presente a solicitud del "
        "interesado para fines pertinentes."
    )

    # ======================================
    # FECHA
    # ======================================

    y -= 1.0 * cm

    pdf.drawRightString(
        ancho - margen_der,
        y,
        f"Puno C.U., {fecha}"
    )

    # ======================================
    # QR
    # ======================================

    url_verificacion = (
        os.environ.get(
           "URL_SISTEMA",
           "http://127.0.0.1:5000"
        )
        + "/verificar/"
        + codigo
    )

    datos_qr = url_verificacion
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=2
    )

    qr.add_data(datos_qr)

    qr.make(
        fit=True
    )

    imagen_qr = qr.make_image(
        fill_color="black",
        back_color="white"
    )

    archivo_qr = os.path.join(
        carpeta,
        f"codigo_qr_{codigo}.png"
    )

    imagen_qr.save(
        archivo_qr
    )

    tamano_qr = 2.5 * cm

    pdf.drawImage(
        archivo_qr,
        ancho / 4 - tamano_qr,
        4.0 * cm,
        width=tamano_qr,
        height=tamano_qr
    )

    # ======================================
    # ARCHIVO
    # ======================================

    pdf.setFont(
        "Helvetica",
        7.5
    )

    pdf.drawCentredString(
        ancho / 4 - tamano_qr / 2,
        2.75 * cm,
        "C.c"
    )

    pdf.drawCentredString(
        ancho / 4 - tamano_qr / 2,
        2.42 * cm,
        "Arch.2026"
    )

    # ======================================
    # GUARDAR
    # ======================================

    pdf.save()

    if os.path.exists(archivo_qr):
        os.remove(archivo_qr)

    return os.path.abspath(archivo)