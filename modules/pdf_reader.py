from pypdf import PdfReader


def extract_pages(uploaded_file):
    reader = PdfReader(uploaded_file)

    pages = []

    for page in reader.pages:
        text = page.extract_text() or ""
        pages.append(text)

    return pages


def extract_text(uploaded_file):
    pages = extract_pages(uploaded_file)
    return "\n".join(pages)