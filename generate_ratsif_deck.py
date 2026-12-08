import os
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt


def create_exact_ratsif_deck(output_filename="ratsif_presentation.pptx"):
  prs = Presentation()
  # 4:3 Standard Slide Size required by TSI guidelines
  prs.slide_width = Inches(10.0)
  prs.slide_height = Inches(7.5)
  blank_layout = prs.slide_layouts[6]

  # Exact Color Palette matching the sample
  COLOR_NAVY = RGBColor(26, 54, 93)  # Main Title text
  COLOR_DARK = RGBColor(30, 41, 59)  # Body text
  COLOR_MUTED = RGBColor(100, 116, 139)  # Header kickers & Footer text
  COLOR_BLUE = RGBColor(14, 116, 144)  # Accent highlights
  COLOR_BORDER = RGBColor(226, 232, 240)  # Subtle divider borders
  COLOR_LIGHT_BG = RGBColor(248, 250, 252)  # Card background
  COLOR_HEADER_BG = RGBColor(241, 245, 249)  # Table header background
  COLOR_WHITE = RGBColor(255, 255, 255)

  PAPER_SHORT_TITLE = "Dynamic & Cost-Aware TCP in CI/CD Pipelines"
  PRESENTER = "Jeena George"
  CONF_TAG = "RaTSIF, Riga, Latvia"
  DATE_STR = "15-Apr-26"

  def add_chrome(slide, title_text, slide_number):
    """Generates the exact header and footer matching RatSif_presentation_St86899."""
    # --- HEADER BLOCK ---
    header_box = slide.shapes.add_textbox(
        Inches(0.8), Inches(0.4), Inches(8.4), Inches(1.1)
    )
    htf = header_box.text_frame
    htf.word_wrap = True
    htf.margin_left = (
        htf.margin_top
    ) = htf.margin_right = htf.margin_bottom = 0

    # Line 1: Kicker (Slide Subject)
    p1 = htf.paragraphs[0]
    p1.text = title_text
    p1.font.name = "Calibri"
    p1.font.size = Pt(13)
    p1.font.color.rgb = COLOR_MUTED

    # Line 2: Paper Short Title
    p2 = htf.add_paragraph()
    p2.text = PAPER_SHORT_TITLE
    p2.font.name = "Calibri"
    p2.font.size = Pt(13)
    p2.font.color.rgb = COLOR_MUTED
    p2.space_before = Pt(1)

    # Line 3: Main Slide Heading
    p3 = htf.add_paragraph()
    p3.text = title_text
    p3.font.name = "Calibri"
    p3.font.size = Pt(26)
    p3.font.bold = True
    p3.font.color.rgb = COLOR_NAVY
    p3.space_before = Pt(3)

    # --- FOOTER BLOCK ---
    # Bottom Left: Date
    d_box = slide.shapes.add_textbox(
        Inches(0.8), Inches(6.85), Inches(2.2), Inches(0.35)
    )
    dtf = d_box.text_frame
    dtf.margin_left = (
        dtf.margin_top
    ) = dtf.margin_right = dtf.margin_bottom = 0
    pd = dtf.paragraphs[0]
    pd.text = DATE_STR
    pd.font.name = "Calibri"
    pd.font.size = Pt(11)
    pd.font.color.rgb = COLOR_MUTED

    # Bottom Center: Presenter Name
    p_box = slide.shapes.add_textbox(
        Inches(3.2), Inches(6.85), Inches(3.6), Inches(0.35)
    )
    ptf = p_box.text_frame
    ptf.margin_left = (
        ptf.margin_top
    ) = ptf.margin_right = ptf.margin_bottom = 0
    pp = ptf.paragraphs[0]
    pp.text = PRESENTER
    pp.alignment = PP_ALIGN.CENTER
    pp.font.name = "Calibri"
    pp.font.size = Pt(11)
    pp.font.color.rgb = COLOR_MUTED

    # Bottom Right: Location & Slide Number
    r_box = slide.shapes.add_textbox(
        Inches(6.8), Inches(6.85), Inches(2.4), Inches(0.35)
    )
    rtf = r_box.text_frame
    rtf.margin_left = (
        rtf.margin_top
    ) = rtf.margin_right = rtf.margin_bottom = 0
    pr = rtf.paragraphs[0]
    pr.text = f"{CONF_TAG}        {slide_number}"
    pr.alignment = PP_ALIGN.RIGHT
    pr.font.name = "Calibri"
    pr.font.size = Pt(11)
    pr.font.color.rgb = COLOR_MUTED

  # =========================================================================
  # SLIDE 1: Title Slide (Exact Format of Reference)
  # =========================================================================
  s1 = prs.slides.add_slide(blank_layout)

  t_box1 = s1.shapes.add_textbox(
      Inches(0.9), Inches(1.1), Inches(8.2), Inches(3.0)
  )
  ttf1 = t_box1.text_frame
  ttf1.word_wrap = True
  p1 = ttf1.paragraphs[0]
  p1.text = (
      "DYNAMIC AND COST-AWARE\nMACHINE LEARNING MODEL FOR\nREGRESSION TEST"
      " CASE PRIORITIZATION"
  )
  p1.font.name = "Calibri"
  p1.font.size = Pt(32)
  p1.font.bold = True
  p1.font.color.rgb = COLOR_NAVY

  p_sub = ttf1.add_paragraph()
  p_sub.text = (
      "A Lightweight Learning-to-Rank Architecture with TreeSHAP and Zero-Shot"
      " Transfer"
  )
  p_sub.font.name = "Calibri"
  p_sub.font.size = Pt(16)
  p_sub.font.color.rgb = COLOR_BLUE
  p_sub.space_before = Pt(12)

  meta_box1 = s1.shapes.add_textbox(
      Inches(0.9), Inches(4.3), Inches(8.2), Inches(2.5)
  )
  mtf1 = meta_box1.text_frame
  mtf1.word_wrap = True

  p = mtf1.paragraphs[0]
  p.text = f"Student: {PRESENTER}"
  p.font.name = "Calibri"
  p.font.size = Pt(18)
  p.font.bold = True
  p.font.color.rgb = COLOR_DARK

  p = mtf1.add_paragraph()
  p.text = "Supervisor: Professor, Dr.sc.ing. [Supervisor Name]"
  p.font.name = "Calibri"
  p.font.size = Pt(16)
  p.font.color.rgb = COLOR_DARK
  p.space_before = Pt(8)

  p = mtf1.add_paragraph()
  p.text = DATE_STR
  p.font.name = "Calibri"
  p.font.size = Pt(14)
  p.font.color.rgb = COLOR_MUTED
  p.space_before = Pt(14)

  p = mtf1.add_paragraph()
  p.text = "Riga, Latvia"
  p.font.name = "Calibri"
  p.font.size = Pt(14)
  p.font.color.rgb = COLOR_MUTED
  p.space_before = Pt(4)

  p = mtf1.add_paragraph()
  p.text = "Research and Technology - Step into the Future"
  p.font.name = "Calibri"
  p.font.size = Pt(14)
  p.font.color.rgb = COLOR_MUTED
  p.space_before = Pt(4)

  # =========================================================================
  # SLIDE 2: What is Regression Test Prioritization?
  # =========================================================================
  s2 = prs.slides.add_slide(blank_layout)
  add_chrome(s2, "What is Regression Test Prioritization?", 2)

  box2 = s2.shapes.add_textbox(
      Inches(0.8), Inches(1.75), Inches(8.4), Inches(4.8)
  )
  tf2 = box2.text_frame
  tf2.word_wrap = True

  p = tf2.paragraphs[0]
  p.text = (
      "Continuous Integration (CI) regression testing is a core software"
      " quality assurance mechanism where automated test suites execute on"
      " every code commit to identify newly introduced defects early."
  )
  p.font.size = Pt(20)
  p.font.color.rgb = COLOR_DARK

  p = tf2.add_paragraph()
  p.text = (
      "This research proposes a lightweight, cost-aware Learning-to-Rank (LTR)"
      " framework that dynamically schedules test execution based on"
      " historical metadata, maximizing fault detection velocity without code"
      " instrumentation overhead."
  )
  p.font.size = Pt(20)
  p.font.color.rgb = COLOR_DARK
  p.space_before = Pt(14)

  # Comparison Cards
  c1 = s2.shapes.add_shape(
      MSO_SHAPE.ROUNDED_RECTANGLE,
      Inches(0.8),
      Inches(3.85),
      Inches(4.0),
      Inches(2.6),
  )
  c1.fill.solid()
  c1.fill.fore_color.rgb = COLOR_LIGHT_BG
  c1.line.color.rgb = COLOR_BORDER
  ct1 = c1.text_frame
  ct1.word_wrap = True
  p = ct1.paragraphs[0]
  p.text = "Standard Unordered Testing"
  p.font.size = Pt(18)
  p.font.bold = True
  p.font.color.rgb = RGBColor(225, 29, 72)
  p.space_before = Pt(6)
  for item in [
      "Executes tests in arbitrary order",
      "Defects discovered late in the build cycle",
      "Wastes developer & compute infrastructure",
      "Average baseline APFD: ~0.40–0.45",
  ]:
    p = ct1.add_paragraph()
    p.text = f"• {item}"
    p.font.size = Pt(15)
    p.font.color.rgb = COLOR_DARK
    p.space_before = Pt(4)

  c2 = s2.shapes.add_shape(
      MSO_SHAPE.ROUNDED_RECTANGLE,
      Inches(5.2),
      Inches(3.85),
      Inches(4.0),
      Inches(2.6),
  )
  c2.fill.solid()
  c2.fill.fore_color.rgb = RGBColor(236, 254, 255)
  c2.line.color.rgb = COLOR_BLUE
  ct2 = c2.text_frame
  ct2.word_wrap = True
  p = ct2.paragraphs[0]
  p.text = "Proposed Cost-Aware LTR"
  p.font.size = Pt(18)
  p.font.bold = True
  p.font.color.rgb = COLOR_BLUE
  p.space_before = Pt(6)
  for item in [
      "Prioritizes by defect likelihood / runtime",
      "Exposes bugs in the first 10–20% of tests",
      "Zero bytecode instrumentation",
      "Empirical APFD: 0.8339 (+83% gain)",
  ]:
    p = ct2.add_paragraph()
    p.text = f"• {item}"
    p.font.size = Pt(15)
    p.font.color.rgb = COLOR_DARK
    p.space_before = Pt(4)

  # =========================================================================
  # SLIDE 3: Object of the Study
  # =========================================================================
  s3 = prs.slides.add_slide(blank_layout)
  add_chrome(s3, "Object of the Study", 3)

  box3 = s3.shapes.add_textbox(
      Inches(0.8), Inches(1.8), Inches(8.4), Inches(4.8)
  )
  tf3 = box3.text_frame
  tf3.word_wrap = True

  p = tf3.paragraphs[0]
  p.text = (
      "The object in question is the automated Continuous Integration (CI)"
      " regression testing pipeline—specifically the software artefact"
      " consisting of:"
  )
  p.font.size = Pt(21)
  p.font.color.rgb = COLOR_DARK

  obj_items = [
      (
          "Dynamic historical feature extraction pipeline:",
          (
              "Tracks pass streaks, moving average durations, and failure"
              " recency with zero data leakage."
          ),
      ),
      (
          "Learning-to-Rank (LTR) pairwise ranking model:",
          (
              "LightGBM LambdaMART ranker optimized for pairwise defect"
              " ordering within each build."
          ),
      ),
      (
          "Cost-cognizant scheduling engine:",
          (
              "Ranks test cases by failure probability penalized by expected"
              " runtime to maximize APFDc."
          ),
      ),
      (
          "Model interpretability and domain transfer framework:",
          (
              "TreeSHAP explainability engine and within-build duration scaling"
              " for cross-project generalization."
          ),
      ),
  ]
  for title, desc in obj_items:
    p = tf3.add_paragraph()
    p.text = f"• {title} {desc}"
    p.font.size = Pt(18)
    p.font.color.rgb = COLOR_DARK
    p.space_before = Pt(12)

  # =========================================================================
  # SLIDE 4: Goals of the Research
  # =========================================================================
  s4 = prs.slides.add_slide(blank_layout)
  add_chrome(s4, "Goals of the Research", 4)

  box4 = s4.shapes.add_textbox(
      Inches(0.8), Inches(1.75), Inches(8.4), Inches(5.0)
  )
  tf4 = box4.text_frame
  tf4.word_wrap = True

  p = tf4.paragraphs[0]
  p.text = (
      "The main objective is to create a lightweight, cost-aware, and"
      " explainable regression test prioritization system that accelerates"
      " fault detection in continuous integration workflows."
  )
  p.font.size = Pt(20)
  p.font.bold = True
  p.font.color.rgb = COLOR_NAVY

  p = tf4.add_paragraph()
  p.text = "Specific goals:"
  p.font.size = Pt(19)
  p.font.bold = True
  p.font.color.rgb = COLOR_BLUE
  p.space_before = Pt(10)

  goals = [
      (
          "1. Formulate test case prioritization as a pairwise Learning-to-Rank"
          " problem rather than binary classification to resolve extreme"
          " failure sparsity."
      ),
      (
          "2. Construct a leak-free dynamic feature extractor using only"
          " execution metadata (zero source code or bytecode instrumentation)."
      ),
      (
          "3. Incorporate test runtime directly into the prioritization"
          " objective to maximize Cost-Cognizant APFD (APFDc)."
      ),
      (
          "4. Achieve sub-5ms prioritization latency per CI build on commodity"
          " hardware."
      ),
      (
          "5. Apply TreeSHAP to provide verifiable transparency and evaluate"
          " zero-shot cross-project generalization across distinct software"
          " repositories."
      ),
  ]
  for g in goals:
    p = tf4.add_paragraph()
    p.text = g
    p.font.size = Pt(17)
    p.font.color.rgb = COLOR_DARK
    p.space_before = Pt(8)

  # =========================================================================
  # SLIDE 5: Study Object & Defect Sparsity
  # =========================================================================
  s5 = prs.slides.add_slide(blank_layout)
  add_chrome(s5, "Study Object", 5)

  box5 = s5.shapes.add_textbox(
      Inches(0.8), Inches(1.75), Inches(8.4), Inches(5.0)
  )
  tf5 = box5.text_frame
  tf5.word_wrap = True

  p = tf5.paragraphs[0]
  p.text = (
      "The study topic is Regression Test Prioritization (TCP) under extreme"
      " class imbalance in large-scale enterprise Java systems."
  )
  p.font.size = Pt(21)
  p.font.color.rgb = COLOR_DARK

  p = tf5.add_paragraph()
  p.text = "Specifically:"
  p.font.size = Pt(19)
  p.font.bold = True
  p.font.color.rgb = COLOR_NAVY
  p.space_before = Pt(10)

  sub_items = [
      (
          "Cloudify Benchmark:",
          (
              "295,132 test executions across 5,206 sequential CI builds. Total"
              " failures: 701 (Failure rate: 0.24%)."
          ),
      ),
      (
          "Graylog2 Benchmark:",
          (
              "1,373,749 test executions across 10,622 sequential CI builds."
              " Total failures: 431 (Failure rate: 0.03%)."
          ),
      ),
      (
          "The Class Imbalance Dilemma:",
          (
              "Because > 99.7% of all test executions pass, binary classifiers"
              " suffer severe precision collapse. Pairwise ranking is mandatory"
              " to model relative test order."
          ),
      ),
  ]
  for head, txt in sub_items:
    p = tf5.add_paragraph()
    p.text = f"• {head} {txt}"
    p.font.size = Pt(18)
    p.font.color.rgb = COLOR_DARK
    p.space_before = Pt(10)

  # =========================================================================
  # SLIDE 6: Existing Approaches
  # =========================================================================
  s6 = prs.slides.add_slide(blank_layout)
  add_chrome(s6, "Existing Approaches", 6)

  t_shape6 = s6.shapes.add_table(
      5, 3, Inches(0.8), Inches(1.75), Inches(8.4), Inches(4.2)
  )
  tbl6 = t_shape6.table
  tbl6.columns[0].width = Inches(2.3)
  tbl6.columns[1].width = Inches(3.1)
  tbl6.columns[2].width = Inches(3.0)

  headers = ["Approach", "Description", "Limitations"]
  for j, h in enumerate(headers):
    c = tbl6.cell(0, j)
    c.fill.solid()
    c.fill.fore_color.rgb = COLOR_HEADER_BG
    p = c.text_frame.paragraphs[0]
    p.text = h
    p.font.name = "Calibri"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = COLOR_NAVY

  rows_s6 = [
      (
          "Code Coverage-Based\n(JaCoCo, Cobertura)",
          (
              "Prioritizes tests based on total or additional statement/branch"
              " coverage."
          ),
          (
              "High computational instrumentation overhead; delays CI"
              " throughput."
          ),
      ),
      (
          "Naive Heuristics\n(Fastest-First, RFF)",
          (
              "Sorts tests purely by shortest duration or recent historical"
              " failure."
          ),
          (
              "Fails under defect sparsity; delays detection of complex"
              " integration bugs."
          ),
      ),
      (
          "Reinforcement Learning\n(DQN, Policy Gradients)",
          "Explores test permutations dynamically via reward functions.",
          (
              "Cold-start training latency; black-box opacity; unstable"
              " convergence."
          ),
      ),
      (
          "ML with Dynamic Metadata\n(Chosen Methodology)",
          (
              "Extracts 5 leak-free execution features into LightGBM LambdaMART"
              " ranker."
          ),
          (
              "Chosen methodology - lightweight (<5ms), zero-instrumentation,"
              " cost-aware."
          ),
      ),
  ]

  for i, r in enumerate(rows_s6):
    for j, val in enumerate(r):
      c = tbl6.cell(i + 1, j)
      c.fill.solid()
      c.fill.fore_color.rgb = (
          RGBColor(240, 249, 255) if i == 3 else COLOR_WHITE
      )
      p = c.text_frame.paragraphs[0]
      p.text = val
      p.font.name = "Calibri"
      p.font.size = Pt(14)
      p.font.bold = True if i == 3 and j == 0 else False
      p.font.color.rgb = (
          COLOR_BLUE if i == 3 and j == 0 else RGBColor(51, 65, 85)
      )

  sum_box = s6.shapes.add_textbox(
      Inches(0.8), Inches(6.05), Inches(8.4), Inches(0.7)
  )
  stf = sum_box.text_frame
  stf.word_wrap = True
  p = stf.paragraphs[0]
  p.text = (
      "Why metadata-based LTR? It is language-agnostic, requires no source"
      " code modification, executes in under 5 ms, and directly optimizes"
      " fault detection rate per second."
  )
  p.font.size = Pt(14)
  p.font.italic = True
  p.font.color.rgb = COLOR_NAVY

  # =========================================================================
  # SLIDE 7: Proposed Framework
  # =========================================================================
  s7 = prs.slides.add_slide(blank_layout)
  add_chrome(s7, "Proposed Framework", 7)

  stages = [
      (
          "1. CI Build Input",
          "Commit pushed\nBuild triggered\nTest suite identified",
      ),
      (
          "2. Leak-Free Features",
          "5 metadata signals\nStrictly builds < B\nZero code tracing",
      ),
      (
          "3. LambdaMART LTR",
          "Pairwise LightGBM\nDirect NDCG target\nSub-5ms inference",
      ),
      (
          "4. Cost Normalization",
          "Score / Duration\nRelative build scaling\nAPFDc optimization",
      ),
      (
          "5. Prioritized Execution",
          "Optimal test queue\nEarliest defect catch\nCI runner feedback",
      ),
  ]
  for idx, (head, desc) in enumerate(stages):
    x = Inches(0.8 + idx * 1.72)
    card = s7.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        x,
        Inches(2.0),
        Inches(1.58),
        Inches(4.3),
    )
    card.fill.solid()
    card.fill.fore_color.rgb = (
        RGBColor(240, 249, 255) if idx == 2 else COLOR_LIGHT_BG
    )
    card.line.color.rgb = COLOR_BLUE if idx == 2 else COLOR_BORDER
    card.line.width = Pt(2) if idx == 2 else Pt(1)

    ctf = card.text_frame
    ctf.word_wrap = True
    p = ctf.paragraphs[0]
    p.text = head
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = COLOR_NAVY
    p.space_before = Pt(8)

    p2 = ctf.add_paragraph()
    p2.text = desc
    p2.font.size = Pt(14)
    p2.font.color.rgb = COLOR_DARK
    p2.space_before = Pt(12)

  # =========================================================================
  # SLIDE 8: Project Details (Feature Architecture)
  # =========================================================================
  s8 = prs.slides.add_slide(blank_layout)
  add_chrome(s8, "Project Details (Feature Architecture)", 8)

  box8 = s8.shapes.add_textbox(
      Inches(0.8), Inches(1.75), Inches(8.4), Inches(5.0)
  )
  tf8 = box8.text_frame
  tf8.word_wrap = True

  feats = [
      (
          "consecutive_passes:",
          (
              "Count of uninterrupted successful builds since the last failure."
              " Identifies stable test behavior; streak breaks flag defect"
              " risk."
          ),
      ),
      (
          "mean_duration_last5:",
          (
              "Rolling 5-build execution duration (in seconds). Quantifies test"
              " execution cost to directly penalize long-running test suites."
          ),
      ),
      (
          "recency:",
          (
              "Number of CI builds elapsed since the test was last scheduled."
              " Mitigates test starvation and detects changes in neglected"
              " code."
          ),
      ),
      (
          "hist_fail_rate_last5:",
          (
              "Failure rate across the preceding 5 executions. Flags immediate"
              " short-term instability."
          ),
      ),
      (
          "hist_fail_rate_last10:",
          (
              "Failure rate across the preceding 10 executions. Captures"
              " recurring regression defect hotspots."
          ),
      ),
  ]
  for i, (fname, fdesc) in enumerate(feats):
    p = tf8.paragraphs[0] if i == 0 else tf8.add_paragraph()
    p.text = f"• {fname} {fdesc}"
    p.font.size = Pt(18)
    p.font.color.rgb = COLOR_DARK
    p.space_before = Pt(12)

  inv_card = s8.shapes.add_shape(
      MSO_SHAPE.ROUNDED_RECTANGLE,
      Inches(0.8),
      Inches(5.7),
      Inches(8.4),
      Inches(1.0),
  )
  inv_card.fill.solid()
  inv_card.fill.fore_color.rgb = RGBColor(254, 242, 242)
  inv_card.line.color.rgb = RGBColor(248, 113, 113)
  itf = inv_card.text_frame
  itf.word_wrap = True
  p = itf.paragraphs[0]
  p.text = (
      "Strict Temporal Invariant: For any build B, all features are calculated"
      " strictly from builds < B. Zero data leakage is mathematically"
      " guaranteed."
  )
  p.font.size = Pt(15)
  p.font.bold = True
  p.font.color.rgb = RGBColor(185, 28, 28)

  # =========================================================================
  # SLIDE 9: Evaluation Metrics
  # =========================================================================
  s9 = prs.slides.add_slide(blank_layout)
  add_chrome(s9, "Evaluation Metrics", 9)

  box9_1 = s9.shapes.add_shape(
      MSO_SHAPE.ROUNDED_RECTANGLE,
      Inches(0.8),
      Inches(1.8),
      Inches(4.0),
      Inches(4.8),
  )
  box9_1.fill.solid()
  box9_1.fill.fore_color.rgb = COLOR_LIGHT_BG
  box9_1.line.color.rgb = COLOR_BORDER
  t9_1 = box9_1.text_frame
  t9_1.word_wrap = True

  p = t9_1.paragraphs[0]
  p.text = "Standard APFD Metric"
  p.font.size = Pt(20)
  p.font.bold = True
  p.font.color.rgb = COLOR_NAVY
  p.space_before = Pt(8)

  p = t9_1.add_paragraph()
  p.text = "APFD = 1 - (Σ TF_i / (n × m)) + 1 / (2n)"
  p.font.size = Pt(17)
  p.font.bold = True
  p.font.color.rgb = COLOR_BLUE
  p.space_before = Pt(12)

  for it in [
      "n: Total number of test cases in build",
      "m: Total number of faults detected",
      "TF_i: Position of first test detecting fault i",
      "Measures fault detection position",
      "Unweighted by test execution time",
  ]:
    p = t9_1.add_paragraph()
    p.text = f"• {it}"
    p.font.size = Pt(15)
    p.font.color.rgb = COLOR_DARK
    p.space_before = Pt(6)

  box9_2 = s9.shapes.add_shape(
      MSO_SHAPE.ROUNDED_RECTANGLE,
      Inches(5.2),
      Inches(1.8),
      Inches(4.0),
      Inches(4.8),
  )
  box9_2.fill.solid()
  box9_2.fill.fore_color.rgb = RGBColor(240, 249, 255)
  box9_2.line.color.rgb = COLOR_BLUE
  t9_2 = box9_2.text_frame
  t9_2.word_wrap = True

  p = t9_2.paragraphs[0]
  p.text = "Cost-Cognizant APFDc Metric"
  p.font.size = Pt(20)
  p.font.bold = True
  p.font.color.rgb = COLOR_BLUE
  p.space_before = Pt(8)

  p = t9_2.add_paragraph()
  p.text = "APFDc = Σ [ Σ_j=TF_i^n t_j - 0.5 t_TF_i ] / [ m × Σ_j=1^n t_j ]"
  p.font.size = Pt(16)
  p.font.bold = True
  p.font.color.rgb = COLOR_NAVY
  p.space_before = Pt(12)

  for it in [
      "t_j: Execution runtime of test case j",
      "Weights each test by actual duration",
      "Penalizes long-running, slow test suites",
      "Directly targets wall-clock time saved",
      "Essential metric for continuous delivery",
  ]:
    p = t9_2.add_paragraph()
    p.text = f"• {it}"
    p.font.size = Pt(15)
    p.font.color.rgb = COLOR_DARK
    p.space_before = Pt(6)

  # =========================================================================
  # SLIDE 10: Datasets & Implementation
  # =========================================================================
  s10 = prs.slides.add_slide(blank_layout)
  add_chrome(s10, "Datasets & Implementation", 10)

  t_shape10 = s10.shapes.add_table(
      5, 3, Inches(0.8), Inches(1.8), Inches(8.4), Inches(3.4)
  )
  tbl10 = t_shape10.table
  tbl10.columns[0].width = Inches(2.8)
  tbl10.columns[1].width = Inches(2.8)
  tbl10.columns[2].width = Inches(2.8)

  headers10 = [
      "Metric / Characteristic",
      "Cloudify Benchmark",
      "Graylog2 Benchmark",
  ]
  for j, h in enumerate(headers10):
    c = tbl10.cell(0, j)
    c.fill.solid()
    c.fill.fore_color.rgb = COLOR_HEADER_BG
    p = c.text_frame.paragraphs[0]
    p.text = h
    p.font.name = "Calibri"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = COLOR_NAVY

  d_rows = [
      (
          "Total CI Builds",
          "5,206 sequential builds",
          "10,622 sequential builds",
      ),
      (
          "Total Test Executions",
          "295,132 runs",
          "1,373,749 runs (~1.37M)",
      ),
      (
          "Total Defect Events",
          "701 failed executions",
          "431 failed executions",
      ),
      (
          "Failure Sparsity Rate",
          "0.24% (Extremely sparse)",
          "0.03% (Ultra sparse)",
      ),
  ]
  for i, r in enumerate(d_rows):
    for j, val in enumerate(r):
      c = tbl10.cell(i + 1, j)
      c.fill.solid()
      c.fill.fore_color.rgb = COLOR_WHITE
      p = c.text_frame.paragraphs[0]
      p.text = val
      p.font.name = "Calibri"
      p.font.size = Pt(14)

  prs.save(output_filename)
  print(
      f'Presentation created successfully at: {os.path.abspath(output_filename)}'
  )


if __name__ == '__main__':
  create_exact_ratsif_deck()