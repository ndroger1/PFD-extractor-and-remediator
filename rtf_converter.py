#!/usr/bin/env python3
"""
RTF Converter - Convert between PDF and RTF formats

This module provides functionality to:
1. Extract content from PDF and convert to RTF
2. Convert RTF back to PDF
3. Preserve formatting, images, and structure

Usage:
    # PDF to RTF
    python rtf_converter.py input.pdf --output document.rtf

    # RTF to PDF
    python rtf_converter.py document.rtf --output output.pdf

    # With the workflow
    python pdf_rtf_workflow.py input.pdf
"""

import sys
import argparse
import subprocess
from pathlib import Path
from typing import Optional, Dict, List, Tuple
from dataclasses import dataclass
import json

try:
    from pdf_extractor import PDFExtractor, PDFExtraction
    HAS_EXTRACTOR = True
except ImportError:
    HAS_EXTRACTOR = False
    print("Warning: pdf_extractor not found")


@dataclass
class RTFConversionOptions:
    """Options for RTF conversion."""
    preserve_images: bool = True
    preserve_formatting: bool = True
    preserve_colors: bool = True
    include_metadata: bool = True


class RTFConverter:
    """Convert between PDF and RTF formats."""

    def __init__(self, input_path: str, output_path: str,
                 options: Optional[RTFConversionOptions] = None):
        """
        Initialize the converter.

        Args:
            input_path: Path to input file (PDF or RTF)
            output_path: Path to output file (RTF or PDF)
            options: Conversion options
        """
        self.input_path = Path(input_path)
        self.output_path = Path(output_path)
        self.options = options or RTFConversionOptions()

        if not self.input_path.exists():
            raise FileNotFoundError(f"Input file not found: {input_path}")

    def convert(self) -> bool:
        """
        Convert between formats based on file extensions.

        Returns:
            True if conversion successful
        """
        input_ext = self.input_path.suffix.lower()
        output_ext = self.output_path.suffix.lower()

        if input_ext == '.pdf' and output_ext == '.rtf':
            return self.pdf_to_rtf()
        elif input_ext == '.rtf' and output_ext == '.pdf':
            return self.rtf_to_pdf()
        else:
            raise ValueError(f"Unsupported conversion: {input_ext} → {output_ext}")

    def pdf_to_rtf(self) -> bool:
        """
        Convert PDF to RTF format.

        Returns:
            True if successful
        """
        print(f"Converting PDF to RTF: {self.input_path}")

        # Try different methods in order of preference
        methods = [
            ('pandoc', self._pdf_to_rtf_pandoc),
            ('libreoffice', self._pdf_to_rtf_libreoffice),
            ('python', self._pdf_to_rtf_python),
        ]

        for method_name, method_func in methods:
            try:
                print(f"  Trying method: {method_name}")
                if method_func():
                    print(f"  ✓ Success using {method_name}")
                    return True
            except Exception as e:
                print(f"  ✗ {method_name} failed: {e}")
                continue

        print("✗ All conversion methods failed")
        return False

    def rtf_to_pdf(self) -> bool:
        """
        Convert RTF to PDF format.

        Returns:
            True if successful
        """
        print(f"Converting RTF to PDF: {self.input_path}")

        # Try different methods in order of preference
        methods = [
            ('pandoc', self._rtf_to_pdf_pandoc),
            ('libreoffice', self._rtf_to_pdf_libreoffice),
            ('python', self._rtf_to_pdf_python),
        ]

        for method_name, method_func in methods:
            try:
                print(f"  Trying method: {method_name}")
                if method_func():
                    print(f"  ✓ Success using {method_name}")
                    return True
            except Exception as e:
                print(f"  ✗ {method_name} failed: {e}")
                continue

        print("✗ All conversion methods failed")
        return False

    def _pdf_to_rtf_pandoc(self) -> bool:
        """Convert PDF to RTF using pandoc."""
        # Check if pandoc is available
        result = subprocess.run(['pandoc', '--version'],
                              capture_output=True, text=True)
        if result.returncode != 0:
            raise RuntimeError("pandoc not found")

        # Convert using pandoc
        cmd = ['pandoc', str(self.input_path), '-o', str(self.output_path)]
        result = subprocess.run(cmd, capture_output=True, text=True)

        if result.returncode == 0:
            return self.output_path.exists()
        else:
            raise RuntimeError(f"pandoc error: {result.stderr}")

    def _rtf_to_pdf_pandoc(self) -> bool:
        """Convert RTF to PDF using pandoc."""
        # Check if pandoc is available
        result = subprocess.run(['pandoc', '--version'],
                              capture_output=True, text=True)
        if result.returncode != 0:
            raise RuntimeError("pandoc not found")

        # Convert using pandoc
        cmd = ['pandoc', str(self.input_path), '-o', str(self.output_path),
               '--pdf-engine=pdflatex']
        result = subprocess.run(cmd, capture_output=True, text=True)

        if result.returncode == 0:
            return self.output_path.exists()
        else:
            raise RuntimeError(f"pandoc error: {result.stderr}")

    def _pdf_to_rtf_libreoffice(self) -> bool:
        """Convert PDF to RTF using LibreOffice."""
        # Check if LibreOffice is available
        for cmd_name in ['libreoffice', 'soffice']:
            result = subprocess.run([cmd_name, '--version'],
                                  capture_output=True, text=True)
            if result.returncode == 0:
                # Convert using LibreOffice
                cmd = [cmd_name, '--headless', '--convert-to', 'rtf',
                       str(self.input_path), '--outdir', str(self.output_path.parent)]
                result = subprocess.run(cmd, capture_output=True, text=True)

                if result.returncode == 0:
                    # LibreOffice might change the output filename
                    expected_output = self.output_path.parent / f"{self.input_path.stem}.rtf"
                    if expected_output.exists() and expected_output != self.output_path:
                        expected_output.rename(self.output_path)
                    return self.output_path.exists()

        raise RuntimeError("LibreOffice not found")

    def _rtf_to_pdf_libreoffice(self) -> bool:
        """Convert RTF to PDF using LibreOffice."""
        # Check if LibreOffice is available
        for cmd_name in ['libreoffice', 'soffice']:
            result = subprocess.run([cmd_name, '--version'],
                                  capture_output=True, text=True)
            if result.returncode == 0:
                # Convert using LibreOffice
                cmd = [cmd_name, '--headless', '--convert-to', 'pdf',
                       str(self.input_path), '--outdir', str(self.output_path.parent)]
                result = subprocess.run(cmd, capture_output=True, text=True)

                if result.returncode == 0:
                    # LibreOffice might change the output filename
                    expected_output = self.output_path.parent / f"{self.input_path.stem}.pdf"
                    if expected_output.exists() and expected_output != self.output_path:
                        expected_output.rename(self.output_path)
                    return self.output_path.exists()

        raise RuntimeError("LibreOffice not found")

    def _pdf_to_rtf_python(self) -> bool:
        """Convert PDF to RTF using Python libraries."""
        if not HAS_EXTRACTOR:
            raise RuntimeError("pdf_extractor not available")

        try:
            # Extract content from PDF
            extractor = PDFExtractor(
                pdf_path=str(self.input_path),
                extract_images=self.options.preserve_images
            )
            extraction = extractor.extract()

            # Convert to RTF format
            rtf_content = self._build_rtf_from_extraction(extraction)

            # Write RTF file
            with self.output_path.open('w', encoding='utf-8') as f:
                f.write(rtf_content)

            return True

        except Exception as e:
            raise RuntimeError(f"Python conversion failed: {e}")

    def _rtf_to_pdf_python(self) -> bool:
        """Convert RTF to PDF using Python libraries."""
        try:
            # Try using reportlab
            from reportlab.lib.pagesizes import letter
            from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
            from reportlab.lib.styles import getSampleStyleSheet

            # Read RTF and extract text
            with self.input_path.open('r', encoding='utf-8', errors='ignore') as f:
                rtf_content = f.read()

            # Basic RTF parsing (remove RTF codes)
            text = self._strip_rtf_codes(rtf_content)

            # Create PDF
            doc = SimpleDocTemplate(str(self.output_path), pagesize=letter)
            styles = getSampleStyleSheet()
            story = []

            # Add content
            for line in text.split('\n'):
                if line.strip():
                    story.append(Paragraph(line, styles['Normal']))
                    story.append(Spacer(1, 12))

            doc.build(story)
            return True

        except ImportError:
            raise RuntimeError("reportlab not available")
        except Exception as e:
            raise RuntimeError(f"Python RTF to PDF failed: {e}")

    def _build_rtf_from_extraction(self, extraction: PDFExtraction) -> str:
        """
        Build RTF content from PDF extraction data.

        Args:
            extraction: Extracted PDF data

        Returns:
            RTF formatted string
        """
        rtf_lines = []

        # RTF header
        rtf_lines.append(r'{\rtf1\ansi\deff0')
        rtf_lines.append(r'{\fonttbl{\f0\fnil\fcharset0 Arial;}}')
        rtf_lines.append(r'{\colortbl;\red0\green0\blue0;}')

        # Add metadata if available
        if self.options.include_metadata:
            if extraction.title:
                rtf_lines.append(f'{{\\info{{\\title {extraction.title}}}}}')
            if extraction.author:
                rtf_lines.append(f'{{\\info{{\\author {extraction.author}}}}}')

        # Add content page by page
        for page in extraction.pages:
            # Add page break (except first page)
            if page.page_number > 1:
                rtf_lines.append(r'\page')

            # Group words by line (approximate)
            current_line = []
            current_y = None

            for word in page.words:
                # Start new line if y position changed significantly
                if current_y is None or abs(word.y0 - current_y) > 5:
                    if current_line:
                        line_text = ' '.join(current_line)
                        # Apply formatting
                        if self.options.preserve_formatting:
                            font_size = int(word.font_size * 2)  # RTF uses half-points
                            rtf_lines.append(f'\\f0\\fs{font_size} {self._escape_rtf(line_text)}\\par')
                        else:
                            rtf_lines.append(f'{self._escape_rtf(line_text)}\\par')
                        current_line = []
                    current_y = word.y0

                current_line.append(word.text)

            # Add last line
            if current_line:
                line_text = ' '.join(current_line)
                rtf_lines.append(f'{self._escape_rtf(line_text)}\\par')

        # RTF footer
        rtf_lines.append('}')

        return '\n'.join(rtf_lines)

    def _escape_rtf(self, text: str) -> str:
        """Escape special characters for RTF."""
        text = text.replace('\\', '\\\\')
        text = text.replace('{', '\\{')
        text = text.replace('}', '\\}')
        return text

    def _strip_rtf_codes(self, rtf_text: str) -> str:
        """
        Basic RTF code stripping to extract plain text.

        Args:
            rtf_text: RTF formatted text

        Returns:
            Plain text
        """
        # This is a simplified version - for production use a proper RTF parser
        import re

        # Remove RTF header
        text = re.sub(r'\\rtf\d+.*?\\deff\d+', '', rtf_text)

        # Remove font table
        text = re.sub(r'{\\fonttbl.*?}', '', text)

        # Remove color table
        text = re.sub(r'{\\colortbl.*?}', '', text)

        # Remove info block
        text = re.sub(r'{\\info.*?}', '', text)

        # Remove RTF commands
        text = re.sub(r'\\[a-z]+\d*\s?', '', text)

        # Remove braces
        text = text.replace('{', '').replace('}', '')

        # Clean up whitespace
        text = '\n'.join(line.strip() for line in text.split('\n') if line.strip())

        return text


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Convert between PDF and RTF formats",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # PDF to RTF
  python rtf_converter.py document.pdf --output document.rtf

  # RTF to PDF
  python rtf_converter.py document.rtf --output document.pdf

  # With options
  python rtf_converter.py document.pdf --output document.rtf --no-images
        """
    )

    parser.add_argument('input', help='Input file (PDF or RTF)')
    parser.add_argument('-o', '--output', required=True, help='Output file (RTF or PDF)')
    parser.add_argument('--no-images', action='store_true',
                       help='Do not preserve images')
    parser.add_argument('--no-formatting', action='store_true',
                       help='Do not preserve formatting')
    parser.add_argument('--no-metadata', action='store_true',
                       help='Do not include metadata')

    args = parser.parse_args()

    # Create conversion options
    options = RTFConversionOptions(
        preserve_images=not args.no_images,
        preserve_formatting=not args.no_formatting,
        include_metadata=not args.no_metadata
    )

    # Create converter
    converter = RTFConverter(args.input, args.output, options)

    # Convert
    try:
        success = converter.convert()
        if success:
            print(f"\n✓ Conversion successful: {args.output}")
            sys.exit(0)
        else:
            print(f"\n✗ Conversion failed")
            sys.exit(1)
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
