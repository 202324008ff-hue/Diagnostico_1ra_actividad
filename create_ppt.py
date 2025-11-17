from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN

prs = Presentation()

# Title slide
slide_layout = prs.slide_layouts[0]
slide = prs.slides.add_slide(slide_layout)
slide.shapes.title.text = "Diagnostico 1ra Actividad"
slide.placeholders[1].text = "Código para añadir, editar, eliminar y mostrar"

# Slide for README content
bullet_layout = prs.slide_layouts[1]
slide = prs.slides.add_slide(bullet_layout)
slide.shapes.title.text = "Contenido del README"
text_frame = slide.shapes.placeholders[1].text_frame
text_frame.clear()
for line in [
    "Diagnostico_1ra_actividad",
    "Código para añadir, editar, eliminar y mostrar",
]:
    p = text_frame.add_paragraph()
    p.text = line
    p.level = 0

# Placeholder slide for health 3D models description
slide = prs.slides.add_slide(bullet_layout)
slide.shapes.title.text = "Modelos 3D de Salud"
text_frame = slide.shapes.placeholders[1].text_frame
text_frame.clear()
text_frame.text = "Modelos 3D integrados para ilustrar la temática de salud."

prs.save("Diagnostico_1ra_actividad.pptx")
