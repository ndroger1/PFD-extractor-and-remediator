# PDF Extractor and Remediator with RTF Editing

A complete PDF accessibility toolkit that combines extraction, RTF editing, and WCAG 2.2 AA remediation into one seamless workflow.

## 🎯 What This Does

This toolkit provides **three powerful workflows** for making PDFs accessible:

### 1. **Full RTF Editing Workflow** (New!)
```
PDF → RTF → Manual Editing → PDF → Accessibility Fixes → Accessible PDF
```

Convert PDFs to editable RTF format, make your improvements, then convert back with automatic accessibility remediation.

### 2. **Automatic Remediation Workflow**
```
PDF → Extract & Analyze → Remediate → Accessible PDF
```

Automatically fix accessibility issues without manual intervention.

### 3. **Extraction & Analysis Only**
```
PDF → Extract → Analysis Report
```

Understand document structure and identify accessibility issues.

## 🚀 Quick Start

### Installation

```bash
# Clone repository
git clone https://github.com/ndroger1/PDF-extractor-and-remediator.git
cd PDF-extractor-and-remediator

# Install dependencies
pip install -r requirements.txt

# Optional: Install pandoc or LibreOffice for better RTF conversion
# Windows: Download from pandoc.org or LibreOffice.org
# Mac: brew install pandoc
# Linux: sudo apt-get install pandoc
```

### Basic Usage

```bash
# Full workflow with manual RTF editing
python pdf_rtf_workflow.py document.pdf

# Automatic workflow (no editing)
python pdf_rtf_workflow.py document.pdf --skip-edit

# With AI-powered alt text
python pdf_rtf_workflow.py document.pdf --use-ai

# Just remediate (no RTF conversion)
python pdf_workflow.py document.pdf --output accessible.pdf
```

## 📋 Features

### PDF Extraction
- ✅ Extract every word with positioning and formatting
- ✅ Extract all images with metadata
- ✅ OCR support for scanned documents
- ✅ Detailed JSON output

### RTF Conversion (New!)
- ✅ **PDF → RTF**: Convert to editable format
- ✅ **RTF → PDF**: Convert back after editing
- ✅ Preserve formatting, fonts, and structure
- ✅ Multiple conversion methods (pandoc, LibreOffice, Python)
- ✅ Works with any RTF editor (Word, LibreOffice, WordPad, etc.)

### PDF Remediation
- ✅ WCAG 2.2 Level AA compliance
- ✅ Automatic structure tagging
- ✅ AI-powered alt-text generation (Claude/GPT-4)
- ✅ Reading order optimization
- ✅ Tag correction and validation
- ✅ OCR detection for scanned PDFs
- ✅ Comprehensive accessibility reports

## 🔄 Workflows

### Workflow 1: RTF Editing (Interactive)

Perfect when you need to make manual content improvements:

```bash
python pdf_rtf_workflow.py document.pdf
```

**What happens:**
1. ✅ Extracts content from PDF
2. ✅ Converts to RTF format
3. ⏸️  **Pauses for you to edit the RTF file**
4. ✅ Converts edited RTF back to PDF
5. ✅ Applies accessibility fixes
6. ✅ Creates accessible PDF

**When to use:**
- Need to fix content errors
- Want to improve text clarity
- Need to add proper heading structure
- Want to write better image descriptions manually

### Workflow 2: Automatic Remediation

Perfect for batch processing or when content is already good:

```bash
python pdf_rtf_workflow.py document.pdf --skip-edit
```

**What happens:**
1. ✅ Extracts content
2. ✅ Converts to RTF (optional)
3. ✅ Applies automatic accessibility fixes
4. ✅ Creates accessible PDF

**When to use:**
- Content is already correct
- Batch processing multiple PDFs
- Quick accessibility fixes needed
- Automated pipelines

### Workflow 3: Analysis Only

Perfect for understanding what needs fixing:

```bash
python pdf_workflow.py document.pdf --analyze-only --generate-report
```

**What happens:**
1. ✅ Extracts all content
2. ✅ Analyzes accessibility issues
3. ✅ Generates detailed report

**When to use:**
- Planning remediation strategy
- Understanding document complexity
- Identifying manual review areas
- Creating remediation quotes

## 📁 File Structure

```
PDF-extractor-and-remediator/
├── pdf_extractor.py          # Extract content from PDFs
├── pdf_remediator.py          # Fix accessibility issues
├── rtf_converter.py           # NEW: Convert PDF ↔ RTF
├── pdf_workflow.py            # Extraction + Remediation workflow
├── pdf_rtf_workflow.py        # NEW: Complete RTF editing workflow
├── requirements.txt           # All dependencies
├── requirements_extractor.txt # Extractor-only dependencies
├── README.md                  # This file
├── examples/                  # Example scripts
│   ├── basic_extraction.py
│   ├── rtf_editing_demo.py
│   └── batch_processing.py
└── docs/                      # Additional documentation
    ├── RTF_WORKFLOW_GUIDE.md
    ├── INSTALLATION.md
    └── API_REFERENCE.md
```

## 💡 Use Cases

### 1. Convert PDF for Editing

```bash
# Convert to RTF
python rtf_converter.py document.pdf --output document.rtf

# Edit in Word/LibreOffice/etc...
# (Add headings, fix images, improve links)

# Convert back to PDF
python rtf_converter.py document.rtf --output improved.pdf

# Remediate for accessibility
python pdf_remediator.py improved.pdf --output accessible.pdf --use-ai-alt-text
```

### 2. Batch Processing

```python
from pathlib import Path
from pdf_rtf_workflow import PDFRTFWorkflow

for pdf_file in Path("input_pdfs").glob("*.pdf"):
    workflow = PDFRTFWorkflow(
        input_pdf=str(pdf_file),
        skip_edit=True,  # Automatic mode
        use_ai=True
    )
    workflow.run()
```

### 3. Custom Integration

```python
from pdf_extractor import PDFExtractor
from rtf_converter import RTFConverter
from pdf_remediator import PDFRemediator

# Extract
extractor = PDFExtractor("document.pdf")
extraction = extractor.extract()

# Analyze
print(f"Found {extraction.total_images} images needing alt text")

# Convert to RTF for editing
converter = RTFConverter("document.pdf", "document.rtf")
converter.convert()

# ... user edits RTF ...

# Convert back
converter = RTFConverter("document.rtf", "edited.pdf")
converter.convert()

# Remediate
remediator = PDFRemediator("edited.pdf", "accessible.pdf")
remediator.remediate()
```

## 🛠️ Requirements

### Required
- Python 3.7+
- pikepdf 8.0.0+

### Recommended
- PyMuPDF (better extraction)
- pdfplumber (better text extraction)
- Pillow (image processing)

### Optional
- pandoc (best RTF conversion)
- LibreOffice (alternative RTF conversion)
- pytesseract + Tesseract-OCR (OCR support)
- anthropic or openai (AI alt-text generation)

### Install All

```bash
pip install pikepdf PyMuPDF pdfplumber Pillow pytesseract anthropic openai
```

## 📖 Documentation

### Quick Guides
- [Installation Guide](docs/INSTALLATION.md) - Detailed setup
- [RTF Workflow Guide](docs/RTF_WORKFLOW_GUIDE.md) - Complete RTF editing guide
- [API Reference](docs/API_REFERENCE.md) - Python API documentation

### Feature Guides
- [Extraction Guide](QUICKSTART_EXTRACTOR.md) - PDF extraction features
- [Remediation Guide](docs/REMEDIATION_GUIDE.md) - Accessibility fixes
- [AI Features](AI_QUICK_START.md) - AI alt-text generation

## 🎓 Examples

### Example 1: Convert PDF to Editable Format

```bash
# Step 1: Convert to RTF
python rtf_converter.py report.pdf --output report.rtf

# Step 2: Open in your favorite editor
# - Microsoft Word: File → Open → report.rtf
# - LibreOffice: File → Open → report.rtf
# - WordPad (Windows): Right-click → Open with WordPad
# - TextEdit (Mac): File → Open → report.rtf

# Step 3: Make improvements
#   ✓ Add proper heading styles (Heading 1, Heading 2, etc.)
#   ✓ Add alt text to images
#   ✓ Fix link text (change "click here" to descriptive text)
#   ✓ Add table headers
#   ✓ Fix reading order

# Step 4: Convert back to PDF with accessibility
python pdf_rtf_workflow.py report.rtf --output accessible_report.pdf
```

### Example 2: Batch Convert Multiple PDFs

```bash
# Create processing script
cat > batch_convert.sh << 'EOF'
#!/bin/bash
for pdf in input/*.pdf; do
    echo "Processing: $pdf"
    python pdf_rtf_workflow.py "$pdf" --skip-edit --use-ai
done
EOF

chmod +x batch_convert.sh
./batch_convert.sh
```

### Example 3: Interactive Editing Workflow

```bash
# Start interactive workflow
python pdf_rtf_workflow.py presentation.pdf

# The script will:
# 1. Extract content
# 2. Convert to RTF
# 3. Tell you where the RTF file is
# 4. WAIT for you to edit
# 5. Press ENTER when done
# 6. Convert back to PDF
# 7. Apply accessibility fixes
# 8. Create final accessible PDF
```

## 🔍 What Gets Fixed Automatically

### WCAG 2.2 AA Compliance
- ✅ **1.1.1 Non-text Content**: Alt text for images
- ✅ **1.3.1 Info and Relationships**: Document structure tags
- ✅ **1.3.2 Meaningful Sequence**: Reading order
- ✅ **2.4.2 Page Titled**: Document title
- ✅ **2.4.4 Link Purpose**: Descriptive links
- ✅ **2.4.6 Headings and Labels**: Heading hierarchy
- ✅ **3.1.1 Language**: Document language
- ✅ **4.1.2 Name, Role, Value**: Form labels

### Automatic Fixes
1. Document title and metadata
2. Language specification
3. Structure tree and tags
4. Image alt text (heuristic or AI)
5. Decorative image marking
6. Reading order optimization
7. Link text improvements
8. Table headers and summaries
9. Heading hierarchy fixes
10. Artifact marking

## 🤝 Contributing

Contributions welcome! Areas for improvement:

- [ ] Additional RTF editors integration
- [ ] Better table structure preservation
- [ ] Form field handling in RTF
- [ ] Custom RTF styling options
- [ ] Markdown as alternative to RTF
- [ ] HTML workflow option

## 📄 License

MIT License - see LICENSE file

## 🙏 Acknowledgments

Built by combining:
- **PDF Remediator** by adasheasu - https://github.com/adasheasu/pdfremediator
- **PDF Extractor** by ndroger1 - https://github.com/ndroger1/PDF-extractor

With new RTF editing workflow by ndroger1

Uses:
- [pikepdf](https://github.com/pikepdf/pikepdf) - PDF manipulation
- [PyMuPDF](https://pymupdf.readthedocs.io/) - PDF rendering
- [pdfplumber](https://github.com/jsvine/pdfplumber) - Text extraction
- pandoc or LibreOffice - RTF conversion

## 📞 Support

### Issues & Questions
- Report bugs: https://github.com/ndroger1/PDF-extractor-and-remediator/issues
- Ask questions: https://github.com/ndroger1/PDF-extractor-and-remediator/discussions

### Related Projects
- **PDF Remediator**: https://github.com/adasheasu/pdfremediator
- **PDF Extractor**: https://github.com/ndroger1/PDF-extractor

## 🚦 Status

✅ **Ready for Production**

This toolkit is actively maintained and ready for:
- Individual document remediation
- Batch processing workflows
- CI/CD integration
- Custom accessibility pipelines

---

**Made with ❤️ for digital accessibility**

*Last Updated: October 2024*
