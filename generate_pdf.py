"""Build a fictional, non-sensitive brief for the offline demo."""
from fpdf import FPDF


def create_pdf(filename="project_nova_brief.pdf"):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 16)
    pdf.multi_cell(0, 10, "Project Nova | Example brief", new_x="LMARGIN")
    pdf.set_font("Helvetica", size=12)
    pdf.multi_cell(0, 8, (
        "Project Nova is a fictional reading dashboard. The interface uses React. "
        "A FastAPI service stores reading lists in PostgreSQL. "
        "The first milestone is a searchable catalogue. "
        "The second milestone adds bookmarks. The pilot runs for six weeks. "
        "The review team tests search results every Friday."
    ))
    pdf.output(filename)


if __name__ == "__main__":
    create_pdf()
