"""
Inspiration from:
https://tex.stackexchange.com/questions/540659/how-to-remove-beamer-overlays-in-received-pdf/543548#543548
"""

from PyPDF2 import PdfReader, PdfWriter

# WRITE NAME OF PDF HERE - WILL BE SAVED AS name_cropped.pdf
input_file_name = "Pres7.pdf"

# Read PDF and count pages
infile = PdfReader(input_file_name)
totpages = len(infile.pages)

# Get the info from the first page
page_labels = infile.trailer["/Root"].get("/PageLabels", {}).get("/Nums", [])

# Extract page numbers
pdfpagenumaliases = page_labels[0::2] if page_labels else []

# Keep only the last overlay for each frame
pagestokeep = [x - 1 for x in pdfpagenumaliases[1::]] + [totpages - 1]

# Create Output PDF
output = PdfWriter()

# Add the selected pages from before
for i in pagestokeep:
    output.add_page(infile.pages[i])

# Write to output file
output_file_name = input_file_name[:-4] + "_cropped.pdf"
with open(output_file_name, "wb") as f:
    output.write(f)

print(f"Saved cleaned PDF with {len(pagestokeep)} pages.")