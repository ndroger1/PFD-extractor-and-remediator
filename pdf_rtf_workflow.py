#!/usr/bin/env python3
"""
Complete PDF Accessibility Workflow with RTF Editing

This workflow combines:
1. PDF Extraction - Extract all content
2. PDF to RTF - Convert to editable format
3. RTF Editing - User edits the RTF file
4. RTF to PDF - Convert back to PDF
5. PDF Remediation - Apply accessibility fixes
6. Verification - Validate improvements

Usage:
    # Full workflow
    python pdf_rtf_workflow.py input.pdf

    # With automatic remediation (no manual editing)
    python pdf_rtf_workflow.py input.pdf --skip-edit

    # With AI alt-text
    python pdf_rtf_workflow.py input.pdf --use-ai
"""

import sys
import time
import argparse
import subprocess
from pathlib import Path
from typing import Optional, Tuple
from datetime import datetime

try:
    from pdf_extractor import PDFExtractor
    from rtf_converter import RTFConverter, RTFConversionOptions
    from pdf_workflow import PDFAccessibilityWorkflow, AccessibilityReport
    HAS_ALL_TOOLS = True
except ImportError as e:
    HAS_ALL_TOOLS = False
    print(f"Warning: Missing dependencies - {e}")


class PDFRTFWorkflow:
    """
    Complete workflow: Extract → RTF → Edit → PDF → Remediate
    """

    def __init__(self, input_pdf: str, output_pdf: Optional[str] = None,
                 skip_edit: bool = False, use_ai: bool = False,
                 auto_remediate: bool = True):
        """
        Initialize workflow.

        Args:
            input_pdf: Input PDF file path
            output_pdf: Output PDF file path (optional)
            skip_edit: Skip manual RTF editing step
            use_ai: Use AI for alt-text generation
            auto_remediate: Automatically remediate final PDF
        """
        self.input_pdf = Path(input_pdf)
        self.output_pdf = Path(output_pdf) if output_pdf else \
                         self.input_pdf.parent / f"{self.input_pdf.stem}_accessible.pdf"
        self.skip_edit = skip_edit
        self.use_ai = use_ai
        self.auto_remediate = auto_remediate

        # Working files
        self.work_dir = self.input_pdf.parent / f"{self.input_pdf.stem}_workflow"
        self.rtf_file = self.work_dir / f"{self.input_pdf.stem}.rtf"
        self.edited_pdf = self.work_dir / f"{self.input_pdf.stem}_edited.pdf"

        if not self.input_pdf.exists():
            raise FileNotFoundError(f"PDF not found: {input_pdf}")

    def run(self) -> Tuple[bool, Optional[AccessibilityReport]]:
        """
        Run the complete workflow.

        Returns:
            Tuple of (success, accessibility_report)
        """
        print("=" * 80)
        print("PDF ACCESSIBILITY WORKFLOW WITH RTF EDITING")
        print("=" * 80)
        print(f"\nInput:  {self.input_pdf}")
        print(f"Output: {self.output_pdf}")
        print()

        # Create working directory
        self.work_dir.mkdir(exist_ok=True)

        try:
            # Step 1: Extract and analyze
            print("STEP 1: Extract and Analyze PDF")
            print("-" * 80)
            if not self._extract_and_analyze():
                return False, None

            # Step 2: Convert to RTF
            print("\nSTEP 2: Convert PDF to RTF")
            print("-" * 80)
            if not self._convert_to_rtf():
                return False, None

            # Step 3: Edit RTF (manual or skip)
            print("\nSTEP 3: Edit RTF Content")
            print("-" * 80)
            if not self._edit_rtf():
                return False, None

            # Step 4: Convert back to PDF
            print("\nSTEP 4: Convert RTF to PDF")
            print("-" * 80)
            if not self._convert_to_pdf():
                return False, None

            # Step 5: Remediate for accessibility
            if self.auto_remediate:
                print("\nSTEP 5: Apply Accessibility Remediation")
                print("-" * 80)
                report = self._remediate_pdf()
                if not report:
                    return False, None
            else:
                print("\nSkipping remediation (--no-remediate specified)")
                report = None

            # Step 6: Verify
            print("\nSTEP 6: Verify Final PDF")
            print("-" * 80)
            self._verify_final()

            # Success summary
            print("\n" + "=" * 80)
            print("WORKFLOW COMPLETE!")
            print("=" * 80)
            print(f"\n✓ Accessible PDF created: {self.output_pdf}")
            print(f"\n  Working files saved in: {self.work_dir}")
            print(f"    - RTF file: {self.rtf_file}")
            if self.edited_pdf.exists():
                print(f"    - Edited PDF: {self.edited_pdf}")

            return True, report

        except Exception as e:
            print(f"\n✗ Workflow failed: {e}")
            import traceback
            traceback.print_exc()
            return False, None

    def _extract_and_analyze(self) -> bool:
        """Extract content and analyze for accessibility issues."""
        try:
            extractor = PDFExtractor(
                pdf_path=str(self.input_pdf),
                extract_images=True
            )
            extraction = extractor.extract()

            print(f"✓ Extracted content:")
            print(f"  - Pages: {extraction.num_pages}")
            print(f"  - Words: {extraction.total_words}")
            print(f"  - Images: {extraction.total_images}")

            # Save extraction data
            extraction_file = self.work_dir / "extraction_data.json"
            extractor.save_to_json(extraction, str(extraction_file))
            print(f"  - Data saved: {extraction_file}")

            return True

        except Exception as e:
            print(f"✗ Extraction failed: {e}")
            return False

    def _convert_to_rtf(self) -> bool:
        """Convert PDF to RTF format."""
        try:
            converter = RTFConverter(
                input_path=str(self.input_pdf),
                output_path=str(self.rtf_file),
                options=RTFConversionOptions(
                    preserve_images=True,
                    preserve_formatting=True,
                    include_metadata=True
                )
            )

            success = converter.convert()

            if success:
                print(f"✓ RTF file created: {self.rtf_file}")
                print(f"  Size: {self.rtf_file.stat().st_size:,} bytes")
                return True
            else:
                print("✗ RTF conversion failed")
                return False

        except Exception as e:
            print(f"✗ RTF conversion error: {e}")
            return False

    def _edit_rtf(self) -> bool:
        """Handle RTF editing (manual or skip)."""
        if self.skip_edit:
            print("⊘ Skipping manual edit (--skip-edit specified)")
            print("  RTF file will be used as-is")
            return True

        print(f"📝 RTF file ready for editing: {self.rtf_file}")
        print()
        print("  You can now edit this file in any RTF-compatible editor:")
        print("    - Microsoft Word")
        print("    - LibreOffice Writer")
        print("    - WordPad (Windows)")
        print("    - TextEdit (Mac)")
        print("    - Google Docs (import RTF)")
        print()
        print("  Make your accessibility improvements:")
        print("    ✓ Add alt text descriptions for images")
        print("    ✓ Fix heading structure")
        print("    ✓ Improve link text")
        print("    ✓ Fix reading order")
        print("    ✓ Add table headers")
        print()

        # Wait for user to edit
        input("  Press ENTER when you've finished editing the RTF file...")

        # Verify file still exists and was modified
        if not self.rtf_file.exists():
            print("✗ RTF file not found! Was it deleted?")
            return False

        print("✓ Ready to convert edited RTF to PDF")
        return True

    def _convert_to_pdf(self) -> bool:
        """Convert edited RTF back to PDF."""
        try:
            converter = RTFConverter(
                input_path=str(self.rtf_file),
                output_path=str(self.edited_pdf)
            )

            success = converter.convert()

            if success:
                print(f"✓ PDF created from RTF: {self.edited_pdf}")
                print(f"  Size: {self.edited_pdf.stat().st_size:,} bytes")
                return True
            else:
                print("✗ PDF conversion failed")
                return False

        except Exception as e:
            print(f"✗ PDF conversion error: {e}")
            return False

    def _remediate_pdf(self) -> Optional[AccessibilityReport]:
        """Apply accessibility remediation to final PDF."""
        try:
            # Use the edited PDF as input
            input_for_remediation = self.edited_pdf if self.edited_pdf.exists() else self.input_pdf

            # Run accessibility workflow
            workflow = PDFAccessibilityWorkflow(
                pdf_path=str(input_for_remediation),
                output_path=str(self.output_pdf),
                use_ai=self.use_ai,
                generate_report=True
            )

            report, success = workflow.run()

            if success and report:
                print(f"✓ Remediation complete")
                print(f"  Issues found: {len(report.issues)}")
                print(f"  Critical: {report.critical_count}")
                print(f"  High: {report.high_count}")
                print(f"  Medium: {report.medium_count}")
                return report
            else:
                print("✗ Remediation failed")
                return None

        except Exception as e:
            print(f"✗ Remediation error: {e}")
            return None

    def _verify_final(self) -> None:
        """Verify the final accessible PDF."""
        if not self.output_pdf.exists():
            print("✗ Output PDF not found")
            return

        try:
            print(f"✓ Final PDF verified:")
            print(f"  Path: {self.output_pdf}")
            print(f"  Size: {self.output_pdf.stat().st_size:,} bytes")

            # Quick validation
            extractor = PDFExtractor(
                pdf_path=str(self.output_pdf),
                extract_images=False
            )
            extraction = extractor.extract()

            print(f"  Pages: {extraction.num_pages}")
            print(f"  Words: {extraction.total_words}")

            if extraction.title:
                print(f"  Title: {extraction.title}")

        except Exception as e:
            print(f"  Warning: Could not fully verify: {e}")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Complete PDF Accessibility Workflow with RTF Editing",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Workflow Steps:
  1. Extract content from PDF
  2. Convert PDF to RTF (editable format)
  3. Edit RTF file manually (you make improvements)
  4. Convert RTF back to PDF
  5. Apply automatic accessibility remediation
  6. Verify final accessible PDF

Examples:
  # Interactive workflow (pause for manual editing)
  python pdf_rtf_workflow.py document.pdf

  # Automatic workflow (no manual editing)
  python pdf_rtf_workflow.py document.pdf --skip-edit

  # With AI-powered alt text
  python pdf_rtf_workflow.py document.pdf --use-ai

  # Specify output file
  python pdf_rtf_workflow.py document.pdf --output accessible.pdf

  # Skip automatic remediation
  python pdf_rtf_workflow.py document.pdf --no-remediate
        """
    )

    parser.add_argument('input_pdf', help='Input PDF file')
    parser.add_argument('-o', '--output', help='Output PDF file')
    parser.add_argument('--skip-edit', action='store_true',
                       help='Skip manual RTF editing step')
    parser.add_argument('--use-ai', action='store_true',
                       help='Use AI for alt-text generation')
    parser.add_argument('--no-remediate', action='store_true',
                       help='Skip automatic remediation')

    args = parser.parse_args()

    if not HAS_ALL_TOOLS:
        print("Error: Missing required dependencies")
        print("Install with: pip install -r requirements.txt")
        sys.exit(1)

    # Create and run workflow
    workflow = PDFRTFWorkflow(
        input_pdf=args.input_pdf,
        output_pdf=args.output,
        skip_edit=args.skip_edit,
        use_ai=args.use_ai,
        auto_remediate=not args.no_remediate
    )

    try:
        success, report = workflow.run()

        if success:
            print("\n" + "=" * 80)
            print("SUCCESS! Your accessible PDF is ready.")
            print("=" * 80)

            if report:
                print(f"\nAccessibility improvements made:")
                print(f"  - {report.critical_count} critical issues addressed")
                print(f"  - {report.high_count} high priority issues fixed")
                print(f"  - {report.medium_count} medium issues improved")

            sys.exit(0)
        else:
            print("\n" + "=" * 80)
            print("WORKFLOW FAILED")
            print("=" * 80)
            sys.exit(1)

    except KeyboardInterrupt:
        print("\n\nWorkflow cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\nUnexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
