import threading
import tkinter as tk
from tkinter import Canvas, Scrollbar, Toplevel
from PIL import Image, ImageTk
import fitz  # PyMuPDF para manejar el PDF

def abrir_pdf(pdf_path):
    def iniciar_visor():
        # Cargar el documento PDF
        pdf_doc = fitz.open(pdf_path)
        current_page = 0
        zoom_level = 1.0  # Nivel inicial de zoom

        def mostrar_pagina(page_num, zoom):
            # Renderizar la página del PDF con el zoom especificado
            page = pdf_doc[page_num]
            mat = fitz.Matrix(zoom, zoom)  # Matriz de escalado
            pix = page.get_pixmap(matrix=mat)
            img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)

            # Convertir la imagen para Tkinter
            tk_img = ImageTk.PhotoImage(img)
            canvas.image = tk_img  # Guardar la referencia para evitar el garbage collection
            canvas.delete("all")  # Limpiar el canvas
            canvas.create_image(0, 0, anchor="nw", image=tk_img)

            # Ajustar el área de scroll del canvas
            canvas.config(scrollregion=(0, 0, pix.width, pix.height))

        def pagina_anterior():
            nonlocal current_page
            if current_page > 0:
                current_page -= 1
                mostrar_pagina(current_page, zoom_level)

        def pagina_siguiente():
            nonlocal current_page
            if current_page < len(pdf_doc) - 1:
                current_page += 1
                mostrar_pagina(current_page, zoom_level)

        def hacer_zoom(escala):
            nonlocal zoom_level
            zoom_level *= escala
            mostrar_pagina(current_page, zoom_level)

        # Crear la ventana del visor
        root = Toplevel()
        root.title("Visor de PDF")
        root.geometry("800x600")

        # Crear un canvas para mostrar las páginas
        canvas = Canvas(root, bg="gray")
        canvas.pack(fill="both", expand=True, side="left")

        # Barras de desplazamiento
        v_scroll = Scrollbar(root, orient="vertical", command=canvas.yview)
        v_scroll.pack(fill="y", side="right")
        h_scroll = Scrollbar(root, orient="horizontal", command=canvas.xview)
        h_scroll.pack(fill="x", side="bottom")

        canvas.config(yscrollcommand=v_scroll.set, xscrollcommand=h_scroll.set)

        # Frame para controles
        frame_controles = tk.Frame(root)
        frame_controles.pack(fill="x", side="bottom")

        # Botones de navegación
        btn_anterior = tk.Button(frame_controles, text="Anterior", command=pagina_anterior)
        btn_anterior.pack(side="left", padx=5, pady=5)

        btn_siguiente = tk.Button(frame_controles, text="Siguiente", command=pagina_siguiente)
        btn_siguiente.pack(side="left", padx=5, pady=5)

        # Botones de zoom
        btn_zoom_in = tk.Button(frame_controles, text="Zoom +", command=lambda: hacer_zoom(1.2))
        btn_zoom_in.pack(side="right", padx=5, pady=5)

        btn_zoom_out = tk.Button(frame_controles, text="Zoom -", command=lambda: hacer_zoom(0.8))
        btn_zoom_out.pack(side="right", padx=5, pady=5)

        # Mostrar la primera página
        mostrar_pagina(current_page, zoom_level)

        # Ejecutar el bucle principal de Tkinter
        root.mainloop()

    # Ejecutar la función en un hilo separado
    threading.Thread(target=iniciar_visor, daemon=True).start()
