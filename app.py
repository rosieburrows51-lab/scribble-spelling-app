import os
import tkinter as tk
from tkinter import simpledialog
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter, landscape
from pypdf import PdfReader, PdfWriter

def get_words():
    root = tk.Tk()
    root.withdraw()
    user_input = simpledialog.askstring("Scribble Spelling", 
        "Enter your spelling words (comma separated):")
    return [w.strip() for w in user_input.split(",")] if user_input else []

def create_spelling_sheet():
    desktop = os.path.expanduser("~/Desktop")
    template_path = os.path.join(desktop, "numbered_template.pdf")
    output_path = os.path.join(desktop, "Final_Spelling_Worksheet.pdf")
    overlay_temp = os.path.join(desktop, "temp_overlay.pdf")

    if not os.path.exists(template_path):
        print("Error: Could not find 'numbered_template.pdf' on Desktop.")
        return

    words = get_words()
    if not words: return

    # 1. Map the Numbers to Coordinates
    # We use these fixed coordinates to match the boxes in your Scribble Spelling template 
    locations = [
        (85, 487), (280, 505), (525, 495), (750, 490), # Top section
        (80, 340), (440, 365), (560, 230),            # Mid section
        (190, 305), (305, 105), (685, 210), (705, 205), # Lower section
        (305, 85)                                      # Bottom section
    ]

    # 2. Create the transparent overlay with words
    c = canvas.Canvas(overlay_temp, pagesize=landscape(letter))
    c.setFont("Helvetica-Bold", 14)
    
    # This loop matches 1 word to 1 coordinate 
    for i in range(min(len(words), len(locations))):
        x, y = locations[i]
        word = words[i]
        # Draw the word. Note: This will sit on top of your white boxes.
        c.drawString(x, y, word)
    c.save()

    # 3. Merge the words onto your template
    reader = PdfReader(template_path)
    writer = PdfWriter()
    page = reader.pages[0]
    
    overlay_reader = PdfReader(overlay_temp)
    overlay_page = overlay_reader.pages[0]
    
    page.merge_page(overlay_page)
    writer.add_page(page)
    
    with open(output_path, "wb") as f:
        writer.write(f)

    # Clean up and open
    if os.path.exists(overlay_temp): os.remove(overlay_temp)
    os.system(f"open '{output_path}'")

if __name__ == "__main__":
    create_spelling_sheet()