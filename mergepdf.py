from pypdf import PdfReader, PdfWriter

writer = PdfWriter()

# Adiciona o primeiro arquivo
reader1 = PdfReader("arquivo1.pdf")
for page in reader1.pages:
    writer.add_page(page)

# Adiciona o segundo arquivo
reader2 = PdfReader("arquivo2.pdf")
for page in reader2.pages:
    writer.add_page(page)

# Salva o arquivo final
with open("pdf_final.pdf", "wb") as f:
    writer.write(f)

print("Pronto! PDFs unidos com sucesso.")