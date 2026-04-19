import streamlit as st
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter, landscape
from pypdf import PdfReader, PdfWriter
import io
import os

# 1. SETTINGS & TITLE
st.set_page_config(page_title="Scribble Spelling Maker")
st.title("🖍️ Scribble Spelling Generator")

# 2. THE INPUT BOX
user_input = st.text_input("Enter 10 spelling words (comma separated):", "one, two, three")
words = [w.strip() for w in user_input.split(",")]

# 3. LOCATE THE EMBEDDED TEMPLATE
# This tells the code to look for the file you just uploaded to GitHub
template_path = "numbered_template.pdf"

# 4. THE GENERATE BUTTON
if st.button("Generate PDF"):
    if os.path.exists(template_path):
        # YOUR PERFECTED COORDINATES
        locations = [
            (85, 487), (280, 505), (525, 495), (750, 490),
            (80, 340), (440, 365), (560, 230),
            (190, 305), (305, 105), (685, 210), (705, 205),
            (305, 85)
        ]

        packet = io.BytesIO()
        c = canvas.Canvas(packet, pagesize=landscape(letter))
        c.setFont("Helvetica-Bold", 14)
        
        for i in range(min(len(words), len(locations))):
            x, y = locations[i]
            c.drawString(x, y, words[i])
        c.save()

        packet.seek(0)
        overlay_pdf = PdfReader(packet)
        
        # This opens the file directly from your GitHub storage
        with open(template_path, "rb") as f:
            template_pdf = PdfReader(f)
            writer = PdfWriter()
            page = template_pdf.pages[0]
            page.merge_page(overlay_pdf.pages[0])
            writer.add_page(page)

            output_stream = io.BytesIO()
            writer.write(output_stream)
        
        st.success("Worksheet Created!")
        st.download_button(
            label="📥 Download Worksheet",
            data=output_stream.getvalue(),
            file_name="Scribble_Spelling_Practice.pdf",
            mime="application/pdf"
        )
    else:
        # This error shows if the file name on GitHub doesn't match
        st.error(f"Error: I can't find '{template_path}' in your GitHub files. Please check the name!")
