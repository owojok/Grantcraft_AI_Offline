# src/pdf_exporter.py
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, Image, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.graphics.shapes import Drawing, Rect
from reportlab.graphics.charts.piecharts import Pie
from reportlab.graphics.charts.barcharts import VerticalBarChart
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER, TA_RIGHT
import os
from datetime import datetime
import matplotlib.pyplot as plt
import numpy as np
from io import BytesIO
import base64

class GrantReportPDFGenerator:
    """Generate comprehensive PDF reports for grant proposal analysis"""
    
    def __init__(self):
        self.styles = getSampleStyleSheet()
        self._setup_custom_styles()
    
    def _setup_custom_styles(self):
        """Setup custom paragraph styles"""
        # Title style
        self.title_style = ParagraphStyle(
            'CustomTitle',
            parent=self.styles['Title'],
            fontSize=18,
            spaceAfter=30,
            alignment=TA_CENTER,
            textColor=colors.HexColor('#2E4057')
        )
        
        # Heading style
        self.heading_style = ParagraphStyle(
            'CustomHeading',
            parent=self.styles['Heading1'],
            fontSize=14,
            spaceAfter=12,
            spaceBefore=20,
            textColor=colors.HexColor('#34495E'),
            borderWidth=0,
            borderColor=colors.HexColor('#3498DB'),
            borderPadding=5
        )
        
        # Subheading style
        self.subheading_style = ParagraphStyle(
            'CustomSubheading',
            parent=self.styles['Heading2'],
            fontSize=12,
            spaceAfter=8,
            spaceBefore=12,
            textColor=colors.HexColor('#2C3E50')
        )
        
        # Body text style
        self.body_style = ParagraphStyle(
            'CustomBody',
            parent=self.styles['Normal'],
            fontSize=10,
            spaceAfter=6,
            alignment=TA_JUSTIFY,
            leftIndent=10
        )
        
        # Highlight style for important metrics
        self.highlight_style = ParagraphStyle(
            'Highlight',
            parent=self.styles['Normal'],
            fontSize=11,
            textColor=colors.HexColor('#E74C3C'),
            fontName='Helvetica-Bold',
            alignment=TA_CENTER,
            backColor=colors.HexColor('#F8F9FA'),
            borderWidth=1,
            borderColor=colors.HexColor('#E74C3C'),
            borderPadding=8
        )

    def create_pdf_report(self, report_text, dashboard_image_path=None, output_path="outputs/grant_analysis_report.pdf"):
        """
        Create comprehensive PDF report from analysis results
        
        Args:
            report_text (str): Markdown-formatted report text
            dashboard_image_path (str): Path to dashboard image
            output_path (str): Output PDF file path
            
        Returns:
            str: Path to generated PDF file
        """
        
        # Ensure output directory exists
        os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else "outputs", exist_ok=True)
        
        # Create PDF document
        doc = SimpleDocTemplate(
            output_path,
            pagesize=A4,
            rightMargin=50,
            leftMargin=50,
            topMargin=50,
            bottomMargin=50
        )
        
        # Parse report content
        story = []
        self._add_header(story)
        self._parse_and_add_content(story, report_text)
        
        # Add dashboard image if available
        if dashboard_image_path and os.path.exists(dashboard_image_path):
            story.append(PageBreak())
            story.append(Paragraph("Visual Analytics Dashboard", self.heading_style))
            story.append(Spacer(1, 12))
            
            try:
                # Resize image to fit page
                img = Image(dashboard_image_path, width=7*inch, height=5*inch)
                story.append(img)
            except Exception as e:
                story.append(Paragraph(f"Dashboard image could not be loaded: {str(e)}", self.body_style))
        
        # Add footer
        self._add_footer(story)
        
        # Build PDF
        try:
            doc.build(story)
            return output_path
        except Exception as e:
            print(f"Error generating PDF: {e}")
            return None

    def _add_header(self, story):
        """Add header section to PDF"""
        # Title
        story.append(Paragraph("🎯 UNIJOS GrantCraft AI", self.title_style))
        story.append(Paragraph("Enhanced Grant Proposal Analysis Report", self.title_style))
        story.append(Spacer(1, 20))
        
        # Report metadata table
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        metadata = [
            ['Generated:', timestamp],
            ['System:', 'GrantCraft AI Enhanced Analytics v2.0'],
            ['Institution:', 'University of Jos (UNIJOS)'],
            ['Report Type:', 'Comprehensive Analysis']
        ]
        
        metadata_table = Table(metadata, colWidths=[2*inch, 4*inch])
        metadata_table.setStyle(TableStyle([
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 9),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
            ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#ECF0F1')),
            ('PADDING', (0, 0), (-1, -1), 6),
        ]))
        
        story.append(metadata_table)
        story.append(Spacer(1, 30))

    def _parse_and_add_content(self, story, report_text):
        """Parse markdown-like report text and add to PDF"""
        lines = report_text.split('\n')
        current_section = []
        
        for line in lines:
            line = line.strip()
            
            if not line:
                if current_section:
                    story.append(Spacer(1, 6))
                continue
            
            # Handle headers
            if line.startswith('# '):
                if current_section:
                    self._add_section_content(story, current_section)
                    current_section = []
                title = line[2:].strip()
                story.append(Paragraph(title, self.heading_style))
                story.append(Spacer(1, 10))
                
            elif line.startswith('## '):
                if current_section:
                    self._add_section_content(story, current_section)
                    current_section = []
                subtitle = line[3:].strip()
                story.append(Paragraph(subtitle, self.subheading_style))
                story.append(Spacer(1, 8))
                
            elif line.startswith('### '):
                if current_section:
                    self._add_section_content(story, current_section)
                    current_section = []
                subsubtitle = line[4:].strip()
                minor_heading_style = ParagraphStyle(
                    'MinorHeading',
                    parent=self.body_style,
                    fontSize=11,
                    fontName='Helvetica-Bold',
                    spaceAfter=6,
                    spaceBefore=10
                )
                story.append(Paragraph(subsubtitle, minor_heading_style))
                
            # Handle special formatting
            elif '**Funding Probability:**' in line:
                # Extract and highlight the score
                score_text = line.replace('*', '').strip()
                story.append(Paragraph(score_text, self.highlight_style))
                story.append(Spacer(1, 10))
                
            elif line.startswith('**') and line.endswith('**'):
                # Bold text
                bold_text = line[2:-2]
                bold_style = ParagraphStyle('Bold', parent=self.body_style, fontName='Helvetica-Bold')
                story.append(Paragraph(bold_text, bold_style))
                
            elif line.startswith('- ') or line.startswith('• '):
                # Bullet points
                bullet_text = line[2:].strip()
                bullet_style = ParagraphStyle(
                    'Bullet',
                    parent=self.body_style,
                    leftIndent=20,
                    bulletIndent=10,
                    bulletFontName='Symbol'
                )
                story.append(Paragraph(f"• {bullet_text}", bullet_style))
                
            elif line.startswith(('1. ', '2. ', '3. ', '4. ', '5. ')):
                # Numbered lists
                num_text = line[3:].strip()
                num_style = ParagraphStyle('Numbered', parent=self.body_style, leftIndent=20)
                story.append(Paragraph(f"{line[:2]} {num_text}", num_style))
                
            elif '|' in line and not line.startswith('Generated by'):
                # Handle table rows (simple approach)
                cells = [cell.strip() for cell in line.split('|') if cell.strip()]
                if len(cells) >= 2:
                    table_data = [[cell for cell in cells]]
                    simple_table = Table(table_data)
                    simple_table.setStyle(TableStyle([
                        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                        ('FONTSIZE', (0, 0), (-1, -1), 9),
                        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
                        ('PADDING', (0, 0), (-1, -1), 4),
                    ]))
                    story.append(simple_table)
                    story.append(Spacer(1, 6))
                
            else:
                # Regular paragraph text
                if line and not line.startswith('---') and not line.startswith('*Generated by'):
                    current_section.append(line)
        
        # Add any remaining content
        if current_section:
            self._add_section_content(story, current_section)

    def _add_section_content(self, story, section_lines):
        """Add section content as paragraphs"""
        content = ' '.join(section_lines)
        if content.strip():
            # Clean up formatting
            content = content.replace('**', '').replace('*', '')
            
            # Handle special indicators
            if '[++]' in content or '[+]' in content or '[-]' in content:
                # Format as recommendations
                recommendations = content.split('. ')
                for rec in recommendations:
                    if rec.strip():
                        # Color code based on indicator
                        if '[++]' in rec:
                            rec_style = ParagraphStyle('Excellent', parent=self.body_style, 
                                                     textColor=colors.HexColor('#27AE60'))
                        elif '[+]' in rec:
                            rec_style = ParagraphStyle('Good', parent=self.body_style, 
                                                     textColor=colors.HexColor('#3498DB'))
                        elif '[-]' in rec:
                            rec_style = ParagraphStyle('NeedsWork', parent=self.body_style, 
                                                     textColor=colors.HexColor('#E74C3C'))
                        else:
                            rec_style = self.body_style
                        
                        story.append(Paragraph(f"• {rec.strip()}", rec_style))
            else:
                # Regular paragraph
                story.append(Paragraph(content, self.body_style))
            
            story.append(Spacer(1, 8))

    def _add_footer(self, story):
        """Add footer section to PDF"""
        story.append(PageBreak())
        story.append(Spacer(1, 50))
        
        # Disclaimer
        disclaimer_text = """
        <b>DISCLAIMER:</b><br/>
        This analysis is generated by GrantCraft AI and should be used as a guidance tool only. 
        Final funding decisions depend on multiple factors including funder-specific criteria, 
        competition levels, and review panel preferences. Users should conduct additional 
        research and seek expert advice before submitting proposals.
        """
        
        disclaimer_style = ParagraphStyle(
            'Disclaimer',
            parent=self.body_style,
            fontSize=8,
            textColor=colors.HexColor('#7F8C8D'),
            alignment=TA_JUSTIFY,
            borderWidth=1,
            borderColor=colors.HexColor('#BDC3C7'),
            borderPadding=10,
            backColor=colors.HexColor('#F8F9FA')
        )
        
        story.append(Paragraph(disclaimer_text, disclaimer_style))
        story.append(Spacer(1, 20))
        
        # Contact information
        contact_info = """
        <b>University of Jos (UNIJOS) - GrantCraft AI</b><br/>
        For technical support or questions about this analysis:<br/>
        Email: grantcraft@unijos.edu.ng<br/>
        Web: www.unijos.edu.ng/grantcraft
        """
        
        contact_style = ParagraphStyle(
            'Contact',
            parent=self.body_style,
            fontSize=9,
            alignment=TA_CENTER,
            textColor=colors.HexColor('#2C3E50')
        )
        
        story.append(Paragraph(contact_info, contact_style))

    def create_feature_summary_table(self, features_dict):
        """Create a formatted table of features for inclusion in PDF"""
        
        # Select key features for display
        key_features = [
            ('Methodology Strength', f"{features_dict.get('methodology_density', 0):.2f}"),
            ('Impact Clarity', f"{features_dict.get('impact_density', 0):.2f}"),
            ('Funder Alignment', f"{features_dict.get('funder_alignment_score', 0):.1f}/10"),
            ('Readability Score', f"{features_dict.get('flesch_reading_ease', 0):.0f}/100"),
            ('Structure Quality', f"{features_dict.get('overall_structure_score', 0):.2f}"),
            ('Risk Level', f"{features_dict.get('risk_indicator_ratio', 0):.2f}"),
            ('Confidence Score', f"{features_dict.get('confidence_score', 0):.2f}"),
            ('Innovation Score', f"{features_dict.get('innovation_score', 0):.2f}"),
        ]
        
        # Create table
        table = Table(key_features, colWidths=[3*inch, 2*inch])
        table.setStyle(TableStyle([
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
            ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#ECF0F1')),
            ('BACKGROUND', (1, 0), (1, -1), colors.white),
            ('PADDING', (0, 0), (-1, -1), 8),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ]))
        
        return table

# Convenience function for backward compatibility
def create_pdf_report(report_text, dashboard_image_path=None, output_path="outputs/grant_analysis_report.pdf"):
    """
    Create PDF report from analysis results
    
    Args:
        report_text (str): The analysis report text
        dashboard_image_path (str): Path to dashboard image (optional)
        output_path (str): Output file path
        
    Returns:
        str: Path to generated PDF file or None if failed
    """
    generator = GrantReportPDFGenerator()
    return generator.create_pdf_report(report_text, dashboard_image_path, output_path)

# Test function
if __name__ == "__main__":
    # Test PDF generation
    sample_report = """
# 🎯 GrantCraft AI - Enhanced Analysis Report

## 📄 PROPOSAL OVERVIEW
**Title:** Sample Proposal for Testing
**Target Funder:** TETFUND
**Document Length:** 2,500 words
**Analysis Depth:** Comprehensive

## 📊 AI-POWERED FUNDING PREDICTION
**Funding Probability:** 75%
**Prediction Confidence:** High

### 🤖 Machine Learning Insights:
[+] Strong methodology section → +20%
[+] Clear impact statements → +15%
[+] Good funder alignment → +15%
[-] Timeline needs more detail → -10%

## 🔍 LANGUAGE & WRITING FEEDBACK
1. Consider strengthening the literature review section
2. Add more quantitative metrics to support claims
3. Improve budget justification details

## 🎯 STRATEGIC RECOMMENDATIONS
1. Address timeline detail gaps
2. Enhance stakeholder engagement section
3. Add more pilot data evidence
"""
    
    try:
        pdf_path = create_pdf_report(sample_report, output_path="test_report.pdf")
        if pdf_path:
            print(f"Test PDF generated successfully: {pdf_path}")
        else:
            print("PDF generation failed")
    except Exception as e:
        print(f"Error during PDF generation test: {e}")