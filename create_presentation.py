import pptx
from pptx import Presentation
from pptx.util import Inches
from pptx.dml.color import RGBColor
from pptx.chart.data import ChartData
from pptx.enum.chart import XL_CHART_TYPE
from pptx.enum.shapes import MSO_SHAPE

prs = Presentation()

# Slide 1: README
slide1 = prs.slides.add_slide(prs.slide_layouts[0])
title1 = slide1.shapes.title
title1.text = "Health Presentation: Sistemas Operativos"
title1.text_frame.paragraphs[0].font.color.rgb = RGBColor(0, 128, 0)  # Green
subtitle1 = slide1.placeholders[1]
subtitle1.text = "# Diagnostico_1ra_actividad\nCodigo para añadir, editar, eliminar y mostrar"

# Add 3D shape: 3D oval as heart representation
shape = slide1.shapes.add_shape(MSO_SHAPE.OVAL, Inches(5), Inches(2), Inches(2), Inches(1.5))
shape.three_d_format.depth = Inches(0.2)
shape.fill.solid()
shape.fill.fore_color.rgb = RGBColor(255, 0, 0)  # Red for heart

# Slide 2: Class and variables
slide2 = prs.slides.add_slide(prs.slide_layouts[1])  # Title and content
title2 = slide2.shapes.title
title2.text = "Class Overview and Variables"
title2.text_frame.paragraphs[0].font.color.rgb = RGBColor(0, 0, 255)  # Blue
content2 = slide2.placeholders[1]
content2.text = """/*
 * Programa: SistemasOperativos.java
 * Descripción: Este programa implementa un menú para gestionar una lista
 *              de números enteros (agregar, eliminar, editar, mostrar).
 *              La lista tiene un tamaño fijo definido por el usuario.
 * Autor: OHM-ASTER
 */

package com.mycompany.sistemasoperativos;

import java.util.Scanner;

public class SistemasOperativos {

     // Declaré estas variables para controlar el tamaño, el número de elementos
    // y la lista donde guardé los valores.
    static int tam;       
    static int cont;      
    static int opt;       
    static String[] lista; 
"""

# Slide 3: Constructor
slide3 = prs.slides.add_slide(prs.slide_layouts[1])
title3 = slide3.shapes.title
title3.text = "Constructor"
title3.text_frame.paragraphs[0].font.color.rgb = RGBColor(0, 128, 0)  # Green
content3 = slide3.placeholders[1]
content3.text = """    // En este constructor inicialicé la lista con el tamaño indicado por el usuario
    // y puse el contador en cero para empezar con la lista vacía.
    public SistemasOperativos (int tam) {
        this.tam = tam;
        lista = new String[tam];
        cont = 0;
    }
"""

# Slide 4: Main method part 1
slide4 = prs.slides.add_slide(prs.slide_layouts[1])
title4 = slide4.shapes.title
title4.text = "Main Method: Input Size"
title4.text_frame.paragraphs[0].font.color.rgb = RGBColor(0, 0, 255)  # Blue
content4 = slide4.placeholders[1]
content4.text = """    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int t = 0;

        // Aquí pedí al usuario el tamaño de la lista y validé que fuera mayor a cero.
        while (true) {
            System.out.println(\"Ingresa el tamaño\");
            String entra = sc.nextLine();
            try {
                t = Integer.parseInt(entra);
                if (t > 0) {
                    break; 
                } else {
                    System.out.println(\"El tamaño debió ser mayor a cero\");
                }
            } catch (NumberFormatException e) {
                System.out.println(\"Debiste ingresar un número válido\");
            }
        }

        // Después de validar, creé el objeto con el tamaño definido por el usuario.
        SistemasOperativos so = new SistemasOperativos(t);

        String p = \" \";
"""

# Slide 5: Main method part 2: Menu loop
slide5 = prs.slides.add_slide(prs.slide_layouts[1])
title5 = slide5.shapes.title
title5.text = "Main Method: Menu Loop"
title5.text_frame.paragraphs[0].font.color.rgb = RGBColor(0, 128, 0)  # Green
content5 = slide5.placeholders[1]
content5.text = """        // Aquí construí el menú principal que repetí hasta que el usuario eligiera salir.
        do {
            System.out.println ( \"1- add\\n\"
                    + \"2- del\\n\"
                    + \"3- edit\\n\"
                    + \"4- show\\n\"
                    + \"5- exit\");

            String entrada = sc.nextLine();
            try {
                opt = Integer.parseInt(entrada);
            } catch (NumberFormatException e) {
                System.out.println(\"Debiste ingresar un número válido\");
                continue;
            }

            // Usé un switch para controlar cada opción del menú.
            switch (opt ) {
                case 1: // Agregar
                    if (cont < tam) {
                        try {
                            System.out.println(\"valor..\");
                            p = sc.nextLine();
                            int x = Integer.parseInt(p);
                            agregar(String.valueOf(x)); // Llamé al método agregar
                        } catch (NumberFormatException e) {
                            System.out.println(\"Debiste ingresar un número válido\");
                        }
                    } else {
                        System.out.println(\"La lista ya estaba llena\");
                    }
                    break;

                case 2: // Eliminar
                    if (cont > 0) {
                        eliminar (); // Llamé al método eliminar
                    } else {
                        System.out.println (\"La lista estaba vacía\");
                    }
                    break;

                case 3: // Editar
                    if (cont > 0) {
                        int pos;
                        try {
                            System.out.println (\"Posicion a editar\");
                            String entradaPos = sc.nextLine();
                            pos = Integer.parseInt (entrada);
                        } catch (NumberFormatException e) {
                            System.out.println(\"Lugar de lista vacia\");
                            continue;
                        }
                        if ( pos >= 0 && pos < cont ) {
                            try {
                                System.out.println(\"nuevo valor\");
                                p = sc.nextLine();
                                int y = Integer.parseInt (p);
                                editar (pos, String.valueOf (y)); // Llamé al método editar
                            } catch (NumberFormatException e) {
                                System.out.println(\"Debiste ingresar un número válido\");
                            }
                        } else {
                            System.out.println (\"Ingresaste una posición inválida\");
                        }
                    } else {
                        System.out.println(\"La lista estaba vacía\");
                    }
                    break;

                case 4: // Mostrar
                    if (cont == 0) {
                        System.out.println(\"La lista estaba vacía\");
                    } else {
                        mostrar(); // Llamé al método mostrar
                    }
                    break;

                case 5: // Salir
                    System.out.println (\"Saliendo...\");
                    break;

                default:
                    System.out.println (\"Ingresaste una opción inválida\");
            }
        } while (opt != 5);
    }
"""

# Slide 6: Method agregar
slide6 = prs.slides.add_slide(prs.slide_layouts[1])
title6 = slide6.shapes.title
title6.text = "Method: agregar"
title6.text_frame.paragraphs[0].font.color.rgb = RGBColor(0, 0, 255)  # Blue
content6 = slide6.placeholders[1]
content6.text = """    // En este método agregué un dato nuevo al final de la lista.
    public static void agregar(String p) {
        lista[cont] = p;
        System.out.println (\"dato agregado: \" + p + \" en pos: \" + cont );
        cont++;
    }
"""

# Slide 7: Method eliminar
slide7 = prs.slides.add_slide(prs.slide_layouts[1])
title7 = slide7.shapes.title
title7.text = "Method: eliminar"
title7.text_frame.paragraphs[0].font.color.rgb = RGBColor(0, 128, 0)  # Green
content7 = slide7.placeholders[1]
content7.text = """    // En este método eliminé el primer dato y recorrí los demás hacia la izquierda.
    public static void eliminar () {
        System.out.println (\"dato eliminado: \" + lista[0]);
        for (int i = 0; i < cont - 1; i++) {
            lista [i] = lista [i + 1];
        }
        lista[cont - 1] = null;
        cont--;
    }
"""

# Slide 8: Method editar
slide8 = prs.slides.add_slide(prs.slide_layouts[1])
title8 = slide8.shapes.title
title8.text = "Method: editar"
title8.text_frame.paragraphs[0].font.color.rgb = RGBColor(0, 0, 255)  # Blue
content8 = slide8.placeholders[1]
content8.text = """    // En este método reemplacé el valor de una posición específica por un nuevo valor.
    public static void editar ( int pos, String p) {
        lista[pos] = p;
    }
"""

# Slide 9: Method mostrar
slide9 = prs.slides.add_slide(prs.slide_layouts[1])
title9 = slide9.shapes.title
title9.text = "Method: mostrar"
title9.text_frame.paragraphs[0].font.color.rgb = RGBColor(0, 128, 0)  # Green
content9 = slide9.placeholders[1]
content9.text = """    // En este método mostré todos los elementos que estaban guardados en la lista.
    public static void mostrar() {
        for (int i = 0; i < cont; i++) {
            System.out.println ( lista [i] );
        }
    }
}
"""

# Add a 3D bar chart on slide 9, representing health metrics
chart_data = ChartData()
chart_data.categories = ['Steps', 'Heart Rate', 'Calories']
chart_data.add_series('Health Metrics', (10000, 70, 500))
chart = slide9.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED_3D, Inches(1), Inches(3), Inches(8), Inches(3)).chart
chart.replace_data(chart_data)

# Save the presentation
prs.save('/vercel/sandbox/health_presentation.pptx')