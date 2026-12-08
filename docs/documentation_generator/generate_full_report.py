# generate_full_report.py - Master Assembly Script for MedStock 60-Page Documentation
import os
import shutil
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

from doc_helpers import add_footer_page_number, add_footer_total_pages

# Import all page builders
from pages_01_to_07 import (
    build_page_01, build_page_02, build_page_03, build_page_04,
    build_page_05, build_page_06, build_page_07
)
from pages_08_to_16 import (
    build_page_08, build_page_09, build_page_10, build_page_11,
    build_page_12, build_page_13, build_page_14, build_page_15,
    build_page_16
)
from pages_17_to_24 import (
    build_page_17, build_page_18, build_page_19, build_page_20,
    build_page_21, build_page_22, build_page_23, build_page_24
)
from pages_25_to_34 import (
    build_page_25, build_page_26, build_page_27, build_page_28,
    build_page_29, build_page_30, build_page_31, build_page_32,
    build_page_33, build_page_34
)
from pages_35_to_43 import (
    build_page_35, build_page_36, build_page_37, build_page_38,
    build_page_39, build_page_40, build_page_41, build_page_42,
    build_page_43
)
from pages_44_to_53 import (
    build_page_44, build_page_45, build_page_46, build_page_47,
    build_page_48, build_page_49, build_page_50, build_page_51,
    build_page_52, build_page_53
)
from pages_54_to_60 import (
    build_page_54, build_page_55, build_page_56, build_page_57,
    build_page_58, build_page_59, build_page_60
)

def create_full_document():
    doc = docx.Document()

    # Configure A4 dimensions & 1.0 inch margins
    section = doc.sections[0]
    section.page_width = Inches(8.27)
    section.page_height = Inches(11.69)
    section.top_margin = Inches(1.0)
    section.bottom_margin = Inches(1.0)
    section.left_margin = Inches(1.0)
    section.right_margin = Inches(1.0)

    # First page has different header/footer
    section.different_first_page_header_footer = True

    # Configure Header for Page 2+
    header = section.header
    hp = header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hp.paragraph_format.space_after = Pt(4)
    hr = hp.add_run("MedStock – Pharmacy Management System | MCA Project Report")
    hr.font.name = "Times New Roman"
    hr.font.size = Pt(8.5)
    hr.font.italic = True
    hr.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

    # Configure Footer for Page 2+
    footer = section.footer
    fp = footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    fp.paragraph_format.space_before = Pt(4)

    # Left run
    fl = fp.add_run("Department of Computer Applications | MCA Semester I")
    fl.font.name = "Times New Roman"
    fl.font.size = Pt(9)
    fl.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

    # Tab spacing to right
    fp.add_run("\t\t")

    # Right page numbering
    fr1 = fp.add_run("Page ")
    fr1.font.name = "Times New Roman"
    fr1.font.size = Pt(9)
    fr1.font.bold = True
    fr1.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

    add_footer_page_number(fp.add_run())

    fr2 = fp.add_run(" of ")
    fr2.font.name = "Times New Roman"
    fr2.font.size = Pt(9)
    fr2.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

    add_footer_total_pages(fp.add_run())

    # Configure Global Style Settings
    style_normal = doc.styles['Normal']
    style_normal.font.name = 'Times New Roman'
    style_normal.font.size = Pt(11) # 11pt fits cleanly without spilling
    style_normal.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

    page_builders = [
        build_page_01, build_page_02, build_page_03, build_page_04,
        build_page_05, build_page_06, build_page_07, build_page_08,
        build_page_09, build_page_10, build_page_11, build_page_12,
        build_page_13, build_page_14, build_page_15, build_page_16,
        build_page_17, build_page_18, build_page_19, build_page_20,
        build_page_21, build_page_22, build_page_23, build_page_24,
        build_page_25, build_page_26, build_page_27, build_page_28,
        build_page_29, build_page_30, build_page_31, build_page_32,
        build_page_33, build_page_34, build_page_35, build_page_36,
        build_page_37, build_page_38, build_page_39, build_page_40,
        build_page_41, build_page_42, build_page_43, build_page_44,
        build_page_45, build_page_46, build_page_47, build_page_48,
        build_page_49, build_page_50, build_page_51, build_page_52,
        build_page_53, build_page_54, build_page_55, build_page_56,
        build_page_57, build_page_58, build_page_59, build_page_60
    ]

    print(f"Total page builders to execute: {len(page_builders)}")

    for idx, builder in enumerate(page_builders):
        page_num = idx + 1
        print(f"Building Page {page_num:02d} / 60 ({builder.__name__})...")
        builder(doc)
        if page_num < 60:
            doc.add_page_break()

    # Output paths
    output_docx = os.path.abspath("MedStock_Project_Documentation_60_Pages.docx")
    output_pdf = os.path.abspath("MedStock_Project_Documentation_60_Pages.pdf")

    print(f"Saving generated document to: {output_docx}")
    doc.save(output_docx)
    print("Document saved successfully!")

    # Copy to Downloads directory as well
    downloads_docx = os.path.join(os.path.expanduser("~"), "Downloads", "MedStock_Project_Documentation_60_Pages.docx")
    downloads_pdf = os.path.join(os.path.expanduser("~"), "Downloads", "MedStock_Project_Documentation_60_Pages.pdf")
    shutil.copy2(output_docx, downloads_docx)
    print(f"Copied .docx to Downloads: {downloads_docx}")

    return output_docx, output_pdf, downloads_docx, downloads_pdf

def verify_and_export_pdf(docx_path, pdf_path, downloads_pdf):
    import win32com.client
    print("\nConnecting to Microsoft Word via COM for layout verification and PDF export...")
    word = win32com.client.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0

    try:
        doc_word = word.Documents.Open(docx_path, ReadOnly=True, ConfirmConversions=False)
        actual_pages = doc_word.ComputeStatistics(2) # 2 = wdStatisticPages
        print(f"============================================================")
        print(f"  EXACT PHYSICAL PAGE COUNT COMPUTED BY WORD: {actual_pages} PAGES")
        print(f"============================================================")

        # Export to PDF (17 = wdFormatPDF)
        print(f"Exporting PDF to: {pdf_path}")
        doc_word.SaveAs(pdf_path, FileFormat=17)
        print("PDF export completed successfully!")

        doc_word.Close(False)
    finally:
        word.Quit()

    if os.path.exists(pdf_path):
        shutil.copy2(pdf_path, downloads_pdf)
        print(f"Copied .pdf to Downloads: {downloads_pdf}")
        print(f"Final PDF file size: {os.path.getsize(pdf_path):,} bytes")

    return actual_pages

if __name__ == "__main__":
    docx_file, pdf_file, dl_docx, dl_pdf = create_full_document()
    pages = verify_and_export_pdf(docx_file, pdf_file, dl_pdf)
    print(f"\nFinal Result: Document contains {pages} pages.")
