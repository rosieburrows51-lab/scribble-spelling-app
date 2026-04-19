import streamlit as st
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter, landscape
from pypdf import PdfReader, PdfWriter
import io

# THE WEB INTERFACE
st.set_page_config(page_title="Scribble Spelling Maker")
st.title("🖍️ Scribble Spelling Generator")

# User inputs words on the webpage
user_input = st.text_input("Enter spelling words (comma separated):", "one, two, three")
words = [w.strip() for w in user_input.split(",")]

# User uploads the template
template_file = st.file_uploader("Upload your 'numbered_template.pdf'", type="pdf")

if template_file and st.button("Generate PDF"):
    # YOUR PERFECTED COORDINATES
    locations = [
        (85, 487), (280, 505), (525, 495), (750, 490),
        (80, 340), (440, 365), (560, 230),
        (190, 305), (305, 105), (685, 210), (705, 205),
        (305, 85)
    ]

    # CREATE THE OVERLAY
    packet = io.BytesIO()
    c = canvas.Canvas(packet, pagesize=landscape(letter))
    c.setFont("Helvetica-Bold", 14)
    
    for i in range(min(len(words), len(locations))):
        x, y = locations[i]
        c.drawString(x, y, words[i])
    c.save()

    # MERGE THE TEMPLATE AND WORDS
    packet.seek(0)
    overlay_pdf = PdfReader(packet)
    template_pdf = PdfReader(template_file)
    writer = PdfWriter()

    page = template_pdf.pages[0]
    page.merge_page(overlay_pdf.pages[0])
    writer.add_page(page)

    # PREPARE DOWNLOAD
    output_stream = io.BytesIO()
    writer.write(output_stream)
    
    st.success("Worksheet Created!")
    st.download_button(
        label="📥 Download Worksheet",
        data=output_stream.getvalue(),
        file_name="Scribble_Spelling_Practice.pdf",
        mime="application/pdf"
    )
