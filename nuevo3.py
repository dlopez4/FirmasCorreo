import pandas as pd
import os

# Leer el archivo Excel
archivo_excel = 'https://www.tecnologia.ergonomic.com.mx/Firmas_Electronicas_2025/Datos_de_Usuarios.xlsx'  # Ruta de tu archivo Excel
df = pd.read_excel(archivo_excel, sheet_name='Hoja2')

# Ruta de la carpeta donde quieres guardar las firmas generadas
carpeta_salida = 'firmas_generadas'

# Crear la carpeta si no existe
if not os.path.exists(carpeta_salida):
    os.makedirs(carpeta_salida)

# Plantilla HTML
html_template = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Firma</title>
    <style>
        @font-face {{
            font-family: 'Fixture'; /* Nombre con el que podrás usar la fuente */
            src: url('Fixture/Fixture-ExpandedRegular.ttf') format('truetype'); /* Ruta al archivo de la fuente */
            font-weight: normal;
            font-style: normal;
        }}
        /* Define el estilo global de la página */
        body {{
            font-family: 'Fixture', Arial, sans-serif; /* Fuente estándar para legibilidad */
            line-height: 1.5; /* Altura de línea para mejorar la lectura */
            color: #333; /* Color del texto principal */
        }}
        /* Contenedor principal de la firma */
        .container {{
            width: 800px; /* Ancho fijo para diseño uniforme */
            margin: auto; /* Centra el contenido horizontalmente */
            border-top: 2px solid #ccc; /* Línea superior para separar visualmente */
            padding-top: 20px; /* Espaciado superior dentro del contenedor */
        }}
        /* Encabezado con el nombre y puesto */
        .header {{
            display: flex; /* Flexbox para alineación */
            flex-direction: column; /* Elementos en columna */
            align-items: flex-start; /* Alinea los elementos a la izquierda */
        }}
        .header h2 {{
            display: flex;
            align-items: center;
            gap: 5px;
            margin: 0; /* Quita el margen superior e inferior */
            font-size: 20px; /* Tamaño del nombre */
            color: #333; /* Color del texto */
            flex-wrap: nowrap;
        }}
        .header img{{
            width: 30px;
            height: 30px;
            vertical-align: middle;
        }}
        .header strong, .header span {{
            line-height: 30px; /* Asegura alineación con la imagen */
            display: inline-flex;
            align-items: center;
        }}
        .header .cargo {{
            margin: 0; /* Quita el margen para un diseño compacto */
            font-size: 10px; /* Tamaño del texto del puesto */
            color: red; /* Color gris para diferenciar del nombre */
            font-weight: bold;
            top: 0px;
        }}
        /* Línea divisoria entre secciones */
        .divider {{
            border-top: 1px solid #ccc; /* Línea gris */
            margin: 20px 0; /* Espaciado arriba y abajo de la línea */
        }}
        /* Información de contacto en formato de grid */
        .contact-info {{
            display: grid; /* Grid layout para alinear íconos y texto */
            grid-template-columns: 15px auto; /* Primera columna para íconos, segunda para texto */
            gap: 10px 20px; /* Espaciado entre filas y columnas */
            align-items: center; /* Alinea íconos con el texto */
        }}
        .contact-info img {{
            width: 30px; /* Tamaño uniforme de los íconos */
            height: 30px;
        }}
        .contact-info div {{
            display: flex;
            align-items: center; /* Asegura que el texto esté alineado verticalmente con el icono */
            gap: 5px; /* Espaciado entre elementos dentro del div */
        }}
        .contact-info .ciudad {{
            font-size: 12px; /* Tamaño del texto del puesto */
            color: red; /* Color gris para diferenciar del nombre */
            font-weight: bold;
        }}
        .contact-info a{{
            text-decoration: none;
            color: inherit;
        }}
        .contact-info strong {{
            font-weight: bold; /* Destaca las etiquetas como "Teléfono" */
        }}
        /* Logo centralizado */
        .logo {{
            margin: 20px 0; /* Espaciado superior e inferior */
            text-align: center; /* Centra el contenido */
        }}
        .logo img {{
            width: 270px; /* Tamaño del logo */
        }}
        .logo .aniv{{
            width: 60px;
        }}
        /* Texto del pie de página */
        .footer {{
            display: block; /* Grid layout para alinear íconos y texto */
            text-align: left;            
        }}
        .footer table {{
            border-collapse: collapse;
            width: 50%;
            margin: 0 auto;
        }}
        .footer td {{
            padding: 5px;
            vertical-align: middle;
            white-space: nowrap;
        }}
        .footer img {{
            width: 100px;
            height: auto;
            display: block;
            margin: 0 auto;
        }}
        .footer p {{
            font-size: 9px; /* Tamaño pequeño para texto secundario */
            color: dimgray; /* Color gris */
            margin: 0; /* Espaciado superior */
        }}
        .footer a {{
            display: inline;
            color: #0066cc; /* Color azul para enlaces */
            text-decoration: none; /* Quita el subrayado de los enlaces */
        }}
        /* Íconos promocionales al final */
        .icons {{
            display: flex; /* Flexbox para alineación horizontal */
            text-align: center;
            justify-content: center; /* Centra los íconos horizontalmente */
            gap: 10px; /* Espaciado entre íconos */
            margin-top: 10px; /* Espaciado superior */
        }}
        .icons img {{
            width: 190px; /* Tamaño uniforme de los íconos */
            height: auto; /* Conserva la proporción del ancho */
        }}
    </style>
</head>
<body>
    <!-- Contenedor principal -->
    <div class="container">
        <!-- Sección del encabezado con el nombre -->
        <table class="header">
            <tr>
                <h2>
                <td style="white-space: nowrap;">
                    <img src="https://www.tecnologia.ergonomic.com.mx/Firmas_Electronicas_2025/icono-usuario.png" alt="usuario">
                    <strong>{}</strong>
                    <span style="font-weight: lighter;">{} &nbsp;/&nbsp;</span>
                    <span class="cargo">{}</span> <!-- Puesto -->
                </td>
                </h2> <!-- Nombre principal -->
            </tr>
        </table>

        <div class="divider"></div> <!-- Línea divisoria -->

        <table style="border-collapse: collapse; width: 100%;">
            <!-- Información de contacto -->
            <tr class="contact-info">
                <td style="white-space: nowrap;">
                    <img src="https://www.tecnologia.ergonomic.com.mx/Firmas_Electronicas_2025/icono-telefono.png" alt="Icono teléfono">
                    <strong>{}</strong><strong style="color: red; font-weight:bold">&nbsp;{}</strong><strong>&nbsp;/&nbsp;{}</strong>
                </td>
            </tr>
            <tr class="contact-info">
                <td style="white-space: nowrap;">
                    <img src="https://www.tecnologia.ergonomic.com.mx/Firmas_Electronicas_2025/icono-ubicacion.png" alt="Icono ubicación">
                    <strong>{} &nbsp;-</strong> &nbsp;<span class="ciudad">{}</span>
                </td>
            </tr>
            <tr class="contact-info">
                <td style="white-space: nowrap;">
                    <img src="https://www.tecnologia.ergonomic.com.mx/Firmas_Electronicas_2025/icono-celular.png" alt="Icono teléfono adicional">
                    <strong>{} &nbsp;-&nbsp;&nbsp;</strong>
                    <img src="https://www.tecnologia.ergonomic.com.mx/Firmas_Electronicas_2025/icono-web.png" alt="Icono sitio web">
                    <a href="https://www.ergonomic.com.mx/"><strong style="color: #333">ergonomic.com.</strong><strong style="color: red">mx</strong></a>
                </td>
             </tr>
        </table>

        <div class="divider"></div> <!-- Línea divisoria -->

        <!-- Logo de la empresa -->
        <div class="logo">
            <img src="https://ergonomicmx.vtexassets.com/assets/vtex.file-manager-graphql/images/a6504729-5432-46ed-9f56-74ecbd7aa78a___a3366f13c0912ad1d379c9aab2c1ee9b.png" alt="Riverline Ergonomic Logo">
            <img class="aniv" src="https://www.tecnologia.ergonomic.com.mx/Firmas_Electronicas_2025/Logo_30aniversario.png" alt="Icono aniversario">
        </div>

        <!-- Pie de página con aviso -->
        <div class="footer">
            <table>
                <tr>
                    <td>
                        <img src="https://www.tecnologia.ergonomic.com.mx/Firmas_Electronicas_2025/icono-esr.png" alt="Icono sitio web">
                    </td>
                    <td>
                        <p>CONSULTA NUESTRO AVISO DE PRIVACIDAD Y CONFIDENCIALIDAD EN NUESTRO <a href="https://www.ergonomic.com.mx/">SITIO WEB</a><br>SE CONCIENTE, RESPONSABLE Y EVITA IMPRIMIR ESTE CORREO</p>
                    </td>
                </tr>
            </table>
        </div>

        <!-- Íconos promocionales -->
        <div class="icons">
            <img src="https://www.tecnologia.ergonomic.com.mx/Firmas_Electronicas_2025/img%20_01.jpg" alt="Icono 1">
            <img src="https://www.tecnologia.ergonomic.com.mx/Firmas_Electronicas_2025/img_03.jpg" alt="Icono 2">
            <img src="https://www.tecnologia.ergonomic.com.mx/Firmas_Electronicas_2025/img%20_02.jpg" alt="Icono 3">
        </div>
    </div>
</body>
</html>
"""

# Generar firmas HTML para cada fila
for index, row in df.iterrows():
    # Insertar los datos del Excel en la plantilla HTML
    print(df.columns)  # Imprime los nombres de las columnas para verificar

    html_content = html_template.format(
        row['Nombre'],
        row['Apellido'], 
        row['Cargo'], 
        row['Telefono'], 
        row['Extensión'], 
        row['Telefono2'], 
        row['Ubicación'],
        row['Ciudad'],
        row['Celular']
    )
    
    # Guardar la firma HTML en un archivo
    archivo_salida = os.path.join(carpeta_salida, f"firma_{row['Apellido'].replace(' ', '_').replace('/', '_')}.html")
    with open(archivo_salida, "w", encoding="utf-8") as f:
        f.write(html_content)

    print(f"Firma HTML generada para {row['Apellido']}")