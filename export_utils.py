"""
Export utilities for generating Word documents from dashboard tabs.
"""
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from pathlib import Path
import io
import os


def create_styled_document():
    """Create a new Word document with professional styling."""
    doc = Document()
    
    # Set up default styles
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Calibri'
    font.size = Pt(11)
    
    return doc


def add_heading(doc, text, level=1):
    """Add a styled heading to the document."""
    heading = doc.add_heading(text, level=level)
    return heading


def add_paragraph(doc, text, bold=False, italic=False):
    """Add a styled paragraph to the document."""
    para = doc.add_paragraph(text)
    if bold:
        para.runs[0].bold = True
    if italic:
        para.runs[0].italic = True
    return para


def add_chart_image(doc, chart_name, subfolder=""):
    """
    Embed a chart image from the figures/ directory.
    
    Args:
        doc: Document object
        chart_name: Name of the chart file (without extension)
        subfolder: Subfolder within figures/ (e.g., 'tab1', 'tab2')
    
    Returns:
        True if image was added, False if not found
    """
    figures_dir = Path(__file__).parent / "figures"
    
    if subfolder:
        img_path = figures_dir / subfolder / f"{chart_name}.png"
    else:
        img_path = figures_dir / f"{chart_name}.png"
    
    if img_path.exists():
        try:
            doc.add_picture(str(img_path), width=Inches(6.0))
            last_paragraph = doc.paragraphs[-1]
            last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            return True
        except Exception as e:
            print(f"Error adding image {img_path}: {e}")
            add_paragraph(doc, f"[Chart image not available: {chart_name}]", italic=True)
            return False
    else:
        add_paragraph(doc, f"[Chart image not found: {chart_name}.png in {subfolder or 'figures/'}]", italic=True)
        return False


def export_combined_tabs_to_word(df_bench, df_curr, selected_cities):
    """
    Export tabs 0, 1, 2, and 3 to a single combined Word document.
    
    Args:
        df_bench: Benchmark dataframe
        df_curr: Current filtered dataframe
        selected_cities: List of selected city names
    
    Returns:
        BytesIO object containing the Word document
    """
    doc = create_styled_document()
    
    # Title page
    title = doc.add_heading('Digital Innovation Ecosystems Analysis', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    subtitle = doc.add_heading('Comparative Study: Tallinn, Barcelona, Lisbon, and Athens', level=2)
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()
    add_paragraph(doc, f"Cities analyzed: {', '.join(selected_cities)}", italic=True).alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_page_break()
    
    # ========================================================================
    # TAB 0: DEMOGRAPHICS & GEOGRAPHY
    # ========================================================================
    add_heading(doc, 'Part 0: Metropolitan Demographics & Geographic Context', level=1)
    
    add_paragraph(doc, """This section establishes the demographic and geographic foundations for all subsequent 
per-capita comparisons. Understanding population scale, density, and geographic positioning is essential for 
interpreting ecosystem performance metrics.""")
    
    doc.add_paragraph()
    
    # Section 1: Population Comparison
    add_heading(doc, '1. Population Scale: Metropolitan vs City Proper', level=2)
    
    add_paragraph(doc, """Metropolitan areas include the urban core plus integrated suburbs and commuter zones, 
reflecting true economic catchment areas. We use metro population for all per-capita calculations.""")
    
    doc.add_paragraph()
    add_paragraph(doc, "1.1 Metropolitan Area Population", bold=True)
    add_chart_image(doc, "metropolitan_population_comparison", "tab0")
    add_paragraph(doc, """Barcelona's metro population (5.6M) is 12.4× larger than Tallinn's (0.45M). 
This dramatic scale difference is why per-capita analysis is essential.""")
    
    doc.add_paragraph()
    add_paragraph(doc, "1.2 Population Scale Comparison", bold=True)
    add_chart_image(doc, "population_ratio_comparison", "tab0")
    add_paragraph(doc, "Tallinn: Baseline (1.0×) | Barcelona: 12.4× larger | Lisbon & Athens: ~6.7× larger each")
    
    doc.add_paragraph()
    
    # Section 2: Population Density
    add_heading(doc, '2. Urban Density: Population per Square Kilometer', level=2)
    add_chart_image(doc, "population_density_comparison", "tab0")
    add_paragraph(doc, """Athens' exceptional density (17k/km²) creates network effects, yet Tallinn's lower density 
(2.8k/km²) doesn't prevent ecosystem success—suggesting density is neither necessary nor sufficient for innovation.""")
    
    doc.add_paragraph()
    
    # Section 3: Geographic Context
    add_heading(doc, '3. Geographic Location & EU Integration', level=2)
    add_chart_image(doc, "geographic_location_map", "tab0")
    add_paragraph(doc, """Geographic diversity: Nordic (Tallinn, Baltic Sea), Mediterranean (Barcelona, Lisbon, Athens), 
Atlantic (Lisbon), Eastern (Tallinn - newest EU member 2004).  Estonia adopted Euro fastest (7 years vs 13+ years for others).""")
    
    doc.add_paragraph()
    
    # Section 4: Capital Concentration
    add_heading(doc, '4. National Context: Capital City Concentration', level=2)
    add_chart_image(doc, "capital_concentration_ratio", "tab0")
    add_paragraph(doc, """Tallinn's 33% concentration means innovation policy has outsized national impact. 
Barcelona's 11.5% reflects Spain's polycentric structure (Madrid, Valencia, Bilbao also significant).""")
    
    add_paragraph(doc, """Methodological Note: All subsequent sections use metropolitan area population for per-capita 
calculations, ensuring consistent comparisons across ecosystem metrics that span entire metropolitan economic zones.""", 
                   italic=True)
    
    doc.add_page_break()
    
    # ========================================================================
    # TAB 1: ECOSYSTEM OUTPUTS & EVALUATION
    # ========================================================================
    add_heading(doc, 'Part 1: Ecosystem Outputs & Evaluation', level=1)
    
    add_paragraph(doc, """This section evaluates the outcomes and effectiveness of each digital innovation ecosystem, 
measuring success through unicorn creation, startup density, and overall performance across multiple dimensions.""")
    
    doc.add_paragraph()
    
    # Section 1: Ecosystem Overview
    add_heading(doc, '1. Ecosystem Overview: Global Positioning & Success Stories', level=2)
    
    add_paragraph(doc, """Academic Context: Ecosystem rankings aggregate multiple performance dimensions including startup 
quantity, quality (funding raised, exits), business environment, and infrastructure. The StartupBlink Global Ecosystem 
Index synthesizes over 100 variables across 1,000+ cities, providing comparative benchmarking validated through 
correlation with VC investment flows (r > 0.75).""")
    
    doc.add_paragraph()
    add_paragraph(doc, "1.1 Global Ecosystem Ranking", bold=True)
    add_chart_image(doc, "ecosystem_rankings_by_global_position", "tab1")
    
    doc.add_paragraph()
    add_paragraph(doc, "1.2 Major Success Stories (Unicorns)", bold=True)
    add_chart_image(doc, "unicorn_count_and_density_comparison", "tab1")
    
    add_paragraph(doc, """Analysis: Tallinn's 7 unicorns from 1.3M population yields 5.4 unicorns per million inhabitants—
exceeding Barcelona (2.1/M), Lisbon (1.3/M), and Athens (0.8/M) by 2.5-6.7×. This density advantage suggests 
institutional rather than demographic determinants, consistent with new institutional economics emphasizing regulatory 
quality over market size (North, 1990; Acemoglu & Robinson, 2012).""")
    
    doc.add_paragraph()
    
    # Section 2: Startup Ecosystem Density
    add_heading(doc, '2. Startup Ecosystem Density & Scale', level=2)
    add_chart_image(doc, "startup_density_per_capita_comparison", "tab1")
    
    add_paragraph(doc, """Interpretation: Tallinn demonstrates exceptional density (~1,650 startups/million) - 2.4x higher 
than Barcelona (~700/million). While Barcelona has larger absolute numbers (~2,300 total startups), Tallinn's per-capita 
efficiency reveals a more vibrant entrepreneurial culture relative to population size.""")
    
    doc.add_paragraph()
    
    # Section 3: The Innovation Paradox (6 Acts)
    add_heading(doc, '3. The Innovation Paradox: A Six-Act Analysis', level=2)
    
    # Act 1: The Paradox
    add_heading(doc, 'Act 1: The Paradox - Patents Tell Only Half the Story', level=3)
    add_chart_image(doc, "patent_applications_innovation_output", "tab1")
    add_paragraph(doc, """Barcelona leads in patents per capita (435 vs Tallinn's 37). Traditional metrics suggest 
Barcelona has 10x more innovation. Is this the full story?""")
    
    doc.add_paragraph()
    
    # Act 2: The Counter-Evidence
    add_heading(doc, 'Act 2: The Counter-Evidence - Software Dominance', level=3)
    add_chart_image(doc, "ict_specialists_human_capital", "tab1")
    add_paragraph(doc, """Tallinn generates €5,400 per person from software. That's 3x more than Lisbon (€1,800) despite 
having far fewer patents!""")
    
    doc.add_paragraph()
    
    # Act 4: Quality Proof (skipping Act 3 for brevity)
    add_heading(doc, 'Act 4: The Quality Proof - Unicorn Success Rates', level=3)
    add_chart_image(doc, "success_stories_acquisitions_ipos", "tab1")
    add_paragraph(doc, """Your odds of building a billion-dollar company are: Tallinn 0.78% (1 in 128), 
Lisbon 0.23% (1 in 440), Barcelona 0.08% (1 in 1,200). Tallinn is 10x better than Barcelona at creating unicorns.""")
    
    doc.add_paragraph()
    
    # Act 5: Financial Results
    add_heading(doc, 'Act 5: The Financial Results - Wealth Creation', level=3)
    add_chart_image(doc, "ecosystem_valuation_total_value_billions", "tab1")
    add_chart_image(doc, "ecosystem_value_efficiency_per_startup", "tab1")
    add_paragraph(doc, """Barcelona wins on absolute scale (€58B total value from large market), but Tallinn wins on 
efficiency (€72k/person vs €7k in Lisbon).""")
    
    doc.add_paragraph()
    
    # Act 6: The Mechanism
    add_heading(doc, 'Act 6: The Mechanism - Scaling vs Starting', level=3)
    add_chart_image(doc, "ecosystem_maturity_by_average_startup_age", "tab1")
    add_paragraph(doc, """Mature ecosystems (Tallinn 85%, Barcelona 60%) focus capital on scaling existing winners. 
Emerging ecosystems (Lisbon 30%, Athens 10%) spread capital thin across many new startups. Quality beats quantity.""")
    
    doc.add_paragraph()
    
    # Section 4: R&D Investment
    add_heading(doc, '4. R&D Investment Intensity: Old vs New Economy', level=2)
    add_chart_image(doc, "sector_composition_diversity_breakdown", "tab1")
    add_paragraph(doc, """Official statistics (grey bars) show Lisbon with high R&D intensity (~1.95% GDP), but this 
reflects public university spending. The digital economy (green bars) tells a different story: Tallinn and Barcelona 
dominate at ~2.5-2.8%, while Lisbon lags at ~1.2%.""")
    
    doc.add_paragraph()
    
    # Section 5: Digital Talent
    add_heading(doc, '5. Digital Talent Density & Human Capital', level=2)
    add_chart_image(doc, "employment_impact_jobs_created", "tab1")
    add_paragraph(doc, """Tallinn leads with ~65,000 tech specialists per million inhabitants - double Barcelona's 
~32,000/million. This high-density tech talent pool enables rapid scaling and knowledge spillovers.""")
    
    doc.add_paragraph()
    
    # Section 6: Capital Efficiency
    add_heading(doc, '6. Cumulative Capital Efficiency (2015-2024)', level=2)
    add_chart_image(doc, "roi_comparison_ecosystem_value_per_eur_invested", "tab1")
    add_paragraph(doc, """Tallinn achieves 8.0x ROI - every euro invested generated €8 of ecosystem value. Barcelona shows 
strong 5.8x ROI as a mature hub. Lisbon's 3.0x ROI reveals capital inefficiency despite growing investment.""")
    
    doc.add_paragraph()
    
    # Section 7: Holistic Performance
    add_heading(doc, '7. Holistic Ecosystem Performance: Six-Dimensional Radar Analysis', level=2)
    add_chart_image(doc, "ecosystem_performance_radar_multidimensional", "tab1")
    add_paragraph(doc, """Tallinn demonstrates best-in-class performance across all dimensions (largest radar area). 
Barcelona shows balanced strength (70-85 scores) as an established European hub with diversified capabilities. 
Lisbon and Athens display smaller, uneven polygons revealing nascent development.""")
    
    doc.add_page_break()
    
    # ========================================================================
    # TAB 2: FUNDING SOURCES & INVESTMENT
    # ========================================================================
    add_heading(doc, 'Part 2: Funding Sources & Investment', level=1)
    
    add_paragraph(doc, """This section analyzes funding sources across ecosystems, comparing EU competitive grants 
(Horizon 2020/Europe), total public R&D investment, and private venture capital to understand funding dynamics 
and policy effectiveness.""")
    
    doc.add_paragraph()
    
    # Funding Comparison
    add_heading(doc, 'Funding Sources Comparison', level=2)
    
    add_paragraph(doc, "EU Horizon Grants per Capita", bold=True)
    add_chart_image(doc, "eu_horizon_funding_per_capita_comparison", "tab2")
    add_paragraph(doc, """All four cities show comparable EU Horizon funding per capita in the €16-41 range. 
EU funding access is relatively balanced—ecosystem success depends on how effectively cities convert this support 
into commercial outcomes.""")
    
    doc.add_paragraph()
    
    add_paragraph(doc, "Public R&D Expenditure per Capita", bold=True)
    add_chart_image(doc, "public_rd_expenditure_per_capita", "tab2")
    add_paragraph(doc, """Tallinn (€1,488) and Barcelona (€804) invest more per capita in public R&D due to strong 
national commitments. Lisbon (€433) and Athens (€465) invest less.""")
    
    doc.add_paragraph()
    
    add_paragraph(doc, "Private VC Investment per Capita", bold=True)
    add_chart_image(doc, "private_vc_investment_per_capita", "tab2")
    add_paragraph(doc, """The Policy Dividend is stark: Tallinn (€950/capita) attracts 19x more VC than Athens (€50) 
and 6x more than Barcelona (€450). Private markets vote decisively for Tallinn's startup-friendly policies.""")
    
    doc.add_paragraph()
    
    # Funding Composition
    add_heading(doc, 'Funding Composition Mix', level=2)
    add_chart_image(doc, "funding_composition_public_vs_private_mix", "tab2")
    add_paragraph(doc, """Tallinn and Barcelona show healthier public-private balances (~35-38% VC), while Athens' 
87% public funding reveals an ecosystem overly dependent on government support with minimal private validation.""")
    
    doc.add_paragraph()
    
    # Public Funding Efficiency
    add_heading(doc, 'Public Funding Efficiency: The Policy Multiplier', level=2)
    add_chart_image(doc, "funding_efficiency_ecosystem_value_per_eur100", "tab2")
    add_paragraph(doc, """Despite similar public funding levels, Tallinn's startup-friendly policies (0% capital gains, 
e-Residency, streamlined regulations) create a significant multiplier effect. Public funding enables innovation, 
but local policy determines the commercial ROI.""")
    
    doc.add_page_break()
    
    # ========================================================================
    # TAB 3: POLICY FRAMEWORK & CORRELATION
    # ========================================================================
    add_heading(doc, 'Part 3: Policy Framework & Funding-Output Correlation', level=1)
    
    add_paragraph(doc, """This section integrates quantitative analysis with qualitative policy framework assessment 
to explain why similar public funding produces vastly different ecosystem outcomes. Through systematic document 
analysis, we score each city across 7 policy dimensions and correlate these scores with funding efficiency.""")
    
    doc.add_paragraph()
    
    # Policy Framework Scorecard
    add_heading(doc, 'Policy Framework Scorecard', level=2)
    add_chart_image(doc, "policy_framework_heatmap_7_dimensions", "tab3")
    add_paragraph(doc, """Systematic review of national innovation strategies, regulatory frameworks, and EU operational 
programs. Each dimension scored 0-5 based on policy quality and implementation effectiveness.""")
    
    doc.add_paragraph()
    
    # Correlation Analysis
    add_heading(doc, 'Policy Quality vs. Funding Efficiency', level=2)
    add_chart_image(doc, "policy_score_vs_funding_efficiency_correlation", "tab3")
    add_paragraph(doc, """Strong positive correlation between overall policy score and funding efficiency demonstrates 
that institutional quality explains substantially more variance in ecosystem performance than funding quantity alone.""")
    
    doc.add_paragraph()
    
    # Overall composite analysis
    add_heading(doc, 'Composite Policy Performance', level=2)
    add_chart_image(doc, "composite_policy_quality_score_ranking", "tab3")
    add_paragraph(doc, """Tallinn and Barcelona emerge as policy leaders with comprehensive, well-implemented frameworks. 
Lisbon and Athens show progress but lag in key dimensions such as regulatory environment and talent attraction policies.""")
    
    doc.add_paragraph()
    
    # Conclusion
    add_heading(doc, 'Key Findings', level=2)
    add_paragraph(doc, """
1. Ecosystem success depends more on institutional quality than absolute funding levels or market size.

2. Private capital concentration correlates with ecosystem performance, suggesting market-driven allocation 
   outperforms public subsidy in generating sustainable innovation outcomes.

3. Policy framework quality (especially tax incentives, regulatory environment, and talent policies) explains 
   substantially more variance in funding efficiency than public investment quantity.

4. Tallinn demonstrates that small economies can achieve world-class ecosystem performance through strategic 
   policy design and implementation excellence.

5. Barcelona's balanced approach combining strong public R&D with supportive private market policies creates 
   a sustainable, diversified innovation ecosystem.
""")
    
    # Save to BytesIO
    doc_io = io.BytesIO()
    doc.save(doc_io)
    doc_io.seek(0)
    
    return doc_io.getvalue()
