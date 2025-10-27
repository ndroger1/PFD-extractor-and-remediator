# Quick Start Guide

Get started with PDF Extractor and Remediator in 5 minutes!

## Installation

```bash
# Clone the repository
git clone https://github.com/ndroger1/PDF-extractor-and-remediator.git
cd PDF-extractor-and-remediator

# Install required dependencies
pip install pikepdf PyMuPDF pdfplumber Pillow

# Optional: Install RTF conversion tools
# Windows: Download from pandoc.org
# Mac: brew install pandoc
# Linux: sudo apt-get install pandoc
```

## Your First Workflow

### Option 1: Quick Remediation (No Editing)

Fix accessibility issues automatically:

```bash
python pdf_rtf_workflow.py my_document.pdf --skip-edit
```

**Output**: `my_document_accessible.pdf`

### Option 2: Edit First, Then Remediate

Perfect for when you need to fix content:

```bash
# Start interactive workflow
python pdf_rtf_workflow.py my_document.pdf
```

**What happens:**
1. Converts PDF to RTF (editable format)
2. Tells you where the RTF file is
3. **PAUSES** - you edit the file
4. You press ENTER when done
5. Converts back to PDF
6. Applies accessibility fixes
7. Creates accessible PDF

### Option 3: Just Convert to RTF for Editing

```bash
# PDF to RTF
python rtf_converter.py document.pdf --output document.rtf

# Edit in Word, LibreOffice, etc...

# RTF back to PDF
python rtf_converter.py document.rtf --output edited.pdf
```

## Common Commands

### Extract Content
```bash
python pdf_extractor.py document.pdf --output data.json
```

### Analyze Accessibility
```bash
python pdf_workflow.py document.pdf --analyze-only --generate-report
```

### Full Remediation
```bash
python pdf_remediator.py document.pdf --output accessible.pdf
```

### With AI Alt-Text
```bash
# Set API key first
export ANTHROPIC_API_KEY='your-key-here'

# Run with AI
python pdf_rtf_workflow.py document.pdf --use-ai
```

## Editing the RTF File

When the workflow pauses for editing, you can use any RTF editor:

### Windows
- **Microsoft Word**: File → Open → select RTF file
- **WordPad**: Right-click RTF file → Open with WordPad
- **LibreOffice Writer**: File → Open → select RTF file

### Mac
- **Microsoft Word**: File → Open → select RTF file
- **Pages**: File → Open → select RTF file
- **TextEdit**: File → Open → select RTF file

### Linux
- **LibreOffice Writer**: File → Open → select RTF file
- **AbiWord**: File → Open → select RTF file

### What to Fix in RTF

1. **Add Headings**
   - Select text
   - Apply Heading 1, Heading 2, etc. styles

2. **Add Alt Text to Images**
   - Right-click image
   - Select "Edit Alt Text" or "Properties"
   - Add descriptive text

3. **Fix Links**
   - Select link text
   - Change "click here" to "Download Annual Report"

4. **Add Table Headers**
   - Select first row
   - Format → Table → Header Row

5. **Fix Reading Order**
   - Cut and paste content in correct order

## Troubleshooting

### "pandoc not found"
```bash
# Install pandoc
# Windows: Download from pandoc.org
# Mac: brew install pandoc
# Linux: sudo apt-get install pandoc
```

### "pikepdf not found"
```bash
pip install pikepdf
```

### "Cannot convert RTF"
The tool tries multiple methods:
1. pandoc (preferred)
2. LibreOffice (good)
3. Python libraries (basic)

Install pandoc or LibreOffice for best results.

### RTF file looks weird
Some PDFs don't convert perfectly to RTF. Try:
1. Use a different PDF viewer/creator
2. Flatten the PDF first
3. Export to RTF from Acrobat

## Next Steps

- [Full Documentation](README.md)
- [RTF Workflow Guide](docs/RTF_WORKFLOW_GUIDE.md)
- [API Reference](docs/API_REFERENCE.md)
- [Examples](examples/)

## Need Help?

- [Report Issues](https://github.com/ndroger1/PDF-extractor-and-remediator/issues)
- [Discussions](https://github.com/ndroger1/PDF-extractor-and-remediator/discussions)

---

**Ready to make your PDFs accessible!** 🚀
