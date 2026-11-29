# ==============================================================================
# KREIS 2026 Multi-Source Extractor (PDF, YouTube, Website, Notes) -> 100 MCQs
# Covers Paper-1 (General Studies - 100M), Paper-2 (Mathematics - 100M) &
# Paper-2 (Computer Science - 100M) with 2-Hour Timer & -0.25 Negative Marking.
# ==============================================================================

import html
from IPython.display import display, HTML

html_content = r"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>KREIS 2026 Multi-Source (PDF, YouTube, Web, Notes) 100-Mark MCQ Studio</title>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
  <script src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js"></script>
  <style>
    :root {
      --bg: #f1f5f9;
      --surface: #ffffff;
      --border: #cbd5e1;
      --primary: #1e3a8a;
      --accent: #2563eb;
      --primary-light: #eff6ff;
      --text: #0f172a;
      --muted: #475569;
      --ok-bg: #dcfce7;
      --ok-text: #166534;
      --err-bg: #fee2e2;
      --err-text: #991b1b;
      --radius: 10px;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Noto Sans Kannada", sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.5;
    }
    header {
      background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 100%);
      color: #fff;
      padding: 0.95rem 1.4rem;
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 0.8rem;
    }
    header h1 { margin: 0; font-size: 1.12rem; }
    header p { margin: 0.2rem 0 0; font-size: 0.78rem; color: #cbd5e1; }
    .paper-switcher { display: flex; gap: 0.45rem; align-items: center; flex-wrap: wrap; }
    .paper-pill {
      padding: 0.42rem 0.82rem;
      border-radius: 20px;
      border: 1px solid rgba(255,255,255,0.3);
      background: rgba(255,255,255,0.1);
      color: #fff;
      font-weight: 700;
      font-size: 0.78rem;
      cursor: pointer;
    }
    .paper-pill.active {
      background: #22c55e;
      color: #052e16;
      border-color: #22c55e;
    }

    .nav-tabs {
      background: var(--surface);
      border-bottom: 2px solid var(--border);
      display: flex;
      flex-wrap: wrap;
      padding: 0 0.8rem;
      gap: 0.2rem;
    }
    .tab-btn {
      padding: 0.72rem 0.92rem;
      border: none;
      background: transparent;
      font-weight: 600;
      font-size: 0.83rem;
      color: var(--muted);
      cursor: pointer;
      border-bottom: 3px solid transparent;
      margin-bottom: -2px;
    }
    .tab-btn.active {
      color: var(--primary);
      border-bottom-color: var(--primary);
      background: var(--primary-light);
    }

    .container { max-width: 1280px; margin: 1.1rem auto 2.5rem; padding: 0 0.9rem; }
    .panel { display: none; }
    .panel.active { display: block; }

    .grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 1.1rem; }
    .grid-exam { display: grid; grid-template-columns: 1fr 330px; gap: 1.1rem; }
    @media (max-width: 920px) { .grid-2, .grid-exam { grid-template-columns: 1fr; } }

    .card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 1.15rem;
      margin-bottom: 1.1rem;
    }
    .card h3 {
      margin: 0 0 0.75rem;
      font-size: 0.96rem;
      border-bottom: 1px solid #e2e8f0;
      padding-bottom: 0.45rem;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 0.4rem;
    }

    label { display: block; font-size: 0.81rem; font-weight: 600; margin-bottom: 0.25rem; color: #334155; }
    input, select, textarea {
      width: 100%;
      padding: 0.48rem 0.65rem;
      border: 1px solid var(--border);
      border-radius: 6px;
      font-size: 0.86rem;
      margin-bottom: 0.65rem;
      font-family: inherit;
    }

    .btn {
      background: var(--primary);
      color: #fff;
      border: none;
      padding: 0.52rem 0.9rem;
      border-radius: 6px;
      font-weight: 600;
      cursor: pointer;
      font-size: 0.82rem;
    }
    .btn:hover { background: var(--accent); }
    .btn-success { background: #15803d; }
    .btn-warn { background: #b45309; }
    .btn-danger { background: #b91c1c; }
    .btn-secondary { background: #334155; }
    .btn-purple { background: #6d28d9; }
    .btn-row { display: flex; flex-wrap: wrap; gap: 0.45rem; }

    .source-box {
      border: 1px solid #cbd5e1;
      background: #f8fafc;
      border-radius: 8px;
      padding: 0.85rem;
      margin-bottom: 0.85rem;
    }

    .opt-card {
      border: 1.5px solid var(--border);
      border-radius: 8px;
      padding: 0.68rem 0.9rem;
      margin-bottom: 0.55rem;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 0.65rem;
      background: #fff;
      transition: 0.15s;
    }
    .opt-card:hover { border-color: var(--accent); background: #f8fafc; }
    .opt-card.selected { border-color: var(--primary); background: var(--primary-light); font-weight: 600; }

    .palette-grid {
      display: grid;
      grid-template-columns: repeat(10, 1fr);
      gap: 0.32rem;
    }
    .pal-btn {
      padding: 0.38rem 0;
      font-size: 0.75rem;
      font-weight: 700;
      border: 1px solid var(--border);
      border-radius: 5px;
      background: #f8fafc;
      cursor: pointer;
    }
    .pal-btn.answered { background: #16a34a; color: #fff; border-color: #15803d; }
    .pal-btn.review { background: #f59e0b; color: #fff; border-color: #d97706; }
    .pal-btn.current { outline: 2px solid #1e3a8a; }

    .q-list-item {
      border: 1px solid #e2e8f0;
      border-left: 4px solid var(--primary);
      border-radius: 6px;
      padding: 0.7rem 0.85rem;
      margin-bottom: 0.6rem;
      background: #f8fafc;
    }
    .sec-tag {
      display: inline-block;
      background: #dbeafe;
      color: #1e40af;
      font-size: 0.73rem;
      font-weight: 700;
      padding: 0.15rem 0.5rem;
      border-radius: 4px;
    }

    @media print {
      header, .nav-tabs, .no-print { display: none !important; }
      .panel { display: block !important; }
      #tab-extract, #tab-exam, #tab-frame, #tab-review { display: none !important; }
      #tab-print { display: block !important; }
      .card { border: none; box-shadow: none; padding: 0; }
    }
  </style>
</head>
<body>

  <header>
    <div>
      <h1>🎓 KREIS 2026 Multi-Source (PDF • YouTube • Website • Notes) → 100-Mark MCQ Studio</h1>
      <p id="activePaperSubtitle">Active Paper: Paper-1 General Studies (100 Marks • 2 Hours • -0.25 Negative Marking)</p>
    </div>
    <div class="paper-switcher">
      <button class="paper-pill active" id="pillP1" onclick="selectPaper('P1')">Paper-1: General Studies (100M)</button>
      <button class="paper-pill" id="pillP2M" onclick="selectPaper('P2_MATH')">Paper-2: Mathematics (100M)</button>
      <button class="paper-pill" id="pillP2CS" onclick="selectPaper('P2_CS')">Paper-2: Computer Science (100M)</button>
    </div>
  </header>

  <nav class="nav-tabs">
    <button class="tab-btn active" data-tab="extract" onclick="switchTab('extract', this)">1. Extract from PDF / YouTube / Web / Notes</button>
    <button class="tab-btn" data-tab="exam" onclick="switchTab('exam', this)">2. Attempt 100-Mark CBT Test</button>
    <button class="tab-btn" data-tab="frame" onclick="switchTab('frame', this)">3. Edit 100-MCQ Bank (<span id="tabCountBadge">100</span>/100)</button>
    <button class="tab-btn" data-tab="review" onclick="switchTab('review', this)">4. Score &amp; Answer Key</button>
    <button class="tab-btn" data-tab="print" onclick="switchTab('print', this)">5. Print 100-Mark QP &amp; JSON</button>
  </nav>

  <div class="container">

    <!-- ========================================================= -->
    <!-- TAB 1: MULTI-SOURCE EXTRACTOR (PDF, YOUTUBE, WEB, NOTES)  -->
    <!-- ========================================================= -->
    <div id="tab-extract" class="panel active">
      <div class="grid-2">
        <div class="card">
          <h3>📥 Step 1: Load Data from PDF, YouTube, Website or Notes</h3>

          <div class="source-box">
            <label>📄 1. Upload Question Paper / Study Notes PDF (.pdf / .txt)</label>
            <input type="file" id="pdfFileInput" accept=".pdf,.txt" onchange="handleFileUpload(event)" />
          </div>

          <div class="source-box">
            <label>📺 2. YouTube Video Link or Transcript / Captions</label>
            <div style="display:flex; gap:0.45rem;">
              <input type="text" id="ytUrlInput" placeholder="https://www.youtube.com/watch?v=..." style="margin:0;" />
              <button class="btn btn-danger" onclick="fetchYouTubeMeta()">Fetch Video Info</button>
            </div>
            <div id="ytMetaBox" style="font-size:0.8rem; color:#334155; margin-top:0.35rem;"></div>
          </div>

          <div class="source-box">
            <label>🌐 3. Website URL (Syllabus / Current Affairs / Study Article)</label>
            <div style="display:flex; gap:0.45rem;">
              <input type="text" id="webUrlInput" placeholder="https://example.com/kreis-2026-notes" style="margin:0;" />
              <button class="btn btn-secondary" onclick="fetchWebsiteText()">Extract Web Text</button>
            </div>
          </div>

          <div class="source-box" style="margin-bottom:0;">
            <label>🔑 Optional: Gemini API Key (For AI Generation from Raw Study Notes)</label>
            <input type="password" id="geminiKeyInput" placeholder="Paste Gemini API Key (or leave blank for built-in parser)" style="margin:0;" />
          </div>
        </div>

        <div class="card">
          <h3>⚡ Step 2: Extracted Corpus → Convert to 100 Marks (100 MCQs)</h3>
          <label>Extracted / Combined Text (PDF + YouTube + Website + Your Notes)</label>
          <textarea id="combinedCorpusBox" rows="12" placeholder="Upload a PDF, fetch a YouTube/Website link, or paste study notes / 2026 QP text here..."></textarea>

          <div class="btn-row">
            <button class="btn btn-purple" onclick="generate100FromCorpus(true)">🚀 Build Full 100-Mark Test from Extracted Data</button>
            <button class="btn btn-success" onclick="generate100FromCorpus(false)">➕ Append Extracted MCQs to Active Bank</button>
            <button class="btn btn-secondary" onclick="document.getElementById('combinedCorpusBox').value=''">Clear</button>
          </div>
          <div id="extractStatus" style="margin-top:0.75rem; font-size:0.86rem; font-weight:600; color:#1e3a8a;"></div>
        </div>
      </div>
    </div>

    <!-- ========================================================= -->
    <!-- TAB 2: ATTEMPT 100-MARK LIVE CBT TEST                     -->
    <!-- ========================================================= -->
    <div id="tab-exam" class="panel">
      <div class="grid-exam">
        <div class="card">
          <h3>
            <span>Question <span id="curQNum">1</span> of <span id="totQNum">100</span> &nbsp; <span class="sec-tag" id="curQSec">Unit</span></span>
            <span style="color:#b91c1c; font-weight:800;" id="timerDisplay">⏱ 120:00</span>
          </h3>

          <div id="examQuestionBox" style="font-size:1.03rem; font-weight:600; margin:0.8rem 0 1rem;"></div>
          <div id="examOptionsBox"></div>

          <div class="btn-row" style="margin-top:1rem; justify-content:space-between;">
            <div class="btn-row">
              <button class="btn btn-secondary" onclick="navQuestion(-1)">← Previous</button>
              <button class="btn btn-warn" onclick="toggleReview()">🚩 Mark Review</button>
              <button class="btn btn-secondary" onclick="clearResponse()">Clear</button>
              <button class="btn" onclick="navQuestion(1)">Save &amp; Next →</button>
            </div>
            <button class="btn btn-success" onclick="submitExam()">✅ Submit 100-Mark Exam</button>
          </div>
        </div>

        <div class="card">
          <h3>100-Question OMR Palette</h3>
          <label style="display:flex; align-items:center; gap:0.4rem; margin-bottom:0.6rem; cursor:pointer;">
            <input type="checkbox" id="negMarkingChk" checked style="width:auto; margin:0;" />
            KEA / KREIS Negative Marking (-0.25 / wrong)
          </label>
          <div style="font-size:0.76rem; color:var(--muted); margin-bottom:0.6rem;">
            🟩 Answered &nbsp; 🟧 Review &nbsp; ⬜ Unanswered
          </div>
          <div class="palette-grid" id="paletteGrid"></div>
        </div>
      </div>
    </div>

    <!-- ========================================================= -->
    <!-- TAB 3: VIEW / EDIT 100-MCQ BANK                           -->
    <!-- ========================================================= -->
    <div id="tab-frame" class="panel">
      <div class="grid-2">
        <div class="card">
          <h3>
            <span id="formHeading">Edit or Add MCQ (1 Mark)</span>
            <span class="sec-tag" id="activePaperTag">Paper-1 General</span>
          </h3>

          <div style="display:grid; grid-template-columns:1fr 1fr; gap:0.7rem;">
            <div>
              <label>Subject / Topic Unit</label>
              <select id="qSection"></select>
            </div>
            <div>
              <label>Correct Option</label>
              <select id="qCorrect">
                <option value="0">Option A</option>
                <option value="1">Option B</option>
                <option value="2">Option C</option>
                <option value="3">Option D</option>
              </select>
            </div>
          </div>

          <label>Question Statement (Supports LaTeX \(...\) &amp; ಕನ್ನಡ)</label>
          <textarea id="qText" rows="2"></textarea>

          <div style="display:grid; grid-template-columns:1fr 1fr; gap:0.7rem;">
            <div><label>Option A</label><input type="text" id="optA" /></div>
            <div><label>Option B</label><input type="text" id="optB" /></div>
            <div><label>Option C</label><input type="text" id="optC" /></div>
            <div><label>Option D</label><input type="text" id="optD" /></div>
          </div>

          <label>Solution / Explanation Note</label>
          <input type="text" id="qExp" />

          <div class="btn-row">
            <button class="btn" onclick="saveQuestion()">💾 Update / Save MCQ</button>
            <button class="btn btn-secondary" onclick="clearForm()">Clear</button>
          </div>
        </div>

        <div class="card">
          <h3>
            <span>Complete 100-MCQ Bank (<span id="bankCount">100</span> / 100)</span>
            <select id="filterSection" onchange="renderBankList()" style="width:auto; margin:0; padding:0.25rem 0.5rem; font-size:0.8rem;">
              <option value="ALL">All Units (100 MCQs)</option>
            </select>
          </h3>
          <div id="questionBankList" style="max-height:530px; overflow-y:auto;"></div>
        </div>
      </div>
    </div>

    <!-- ========================================================= -->
    <!-- TAB 4: SCORE ANALYSIS & ANSWER KEY                        -->
    <!-- ========================================================= -->
    <div id="tab-review" class="panel">
      <div class="card">
        <h3>📊 100-Mark Score Summary &amp; Performance Breakdown</h3>
        <div id="scoreSummaryBox">Click <strong>Submit 100-Mark Exam</strong> in Tab 2 to compute your net score and view all 100 solutions.</div>
      </div>
      <div class="card">
        <h3>Complete 100-Question Answer Key &amp; Explanations</h3>
        <div id="detailedReviewList"></div>
      </div>
    </div>

    <!-- ========================================================= -->
    <!-- TAB 5: PRINTABLE 100-MARK PAPER & JSON EXPORT             -->
    <!-- ========================================================= -->
    <div id="tab-print" class="panel">
      <div class="card no-print">
        <h3>Export &amp; Print 100-Mark Question Paper</h3>
        <div class="btn-row">
          <button class="btn" onclick="window.print()">🖨️ Print / Save 100-Mark PDF</button>
          <button class="btn btn-success" onclick="downloadJSON()">⬇️ Download Active 100-MCQ JSON</button>
          <button class="btn btn-secondary" onclick="resetActivePaper()">🔄 Restore Default 100 MCQs</button>
        </div>
      </div>
      <div class="card" id="printableSheet"></div>
    </div>

  </div>

  <script>
    if (window.pdfjsLib) {
      pdfjsLib.GlobalWorkerOptions.workerSrc = "https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js";
    }

    // =========================================================================
    // KREIS 2026 SYLLABUS-ALIGNED 100-MCQ BANKS (PAPER-1, PAPER-2 MATH, PAPER-2 CS)
    // =========================================================================
    const P1_GK = [
      ["Under which department of the Government of Karnataka does KREIS function?", ["Higher Education Department", "Social Welfare Department", "Rural Development Department", "Revenue Department"], 1, "KREIS functions under the Social Welfare Department, Govt. of Karnataka."],
      ["Which Article of the Indian Constitution provides for the Right to Education (6–14 years)?", ["Article 19", "Article 21A", "Article 32", "Article 45"], 1, "Added by the 86th Constitutional Amendment Act, 2002."],
      ["Who presided over the historic 1924 Belagavi Session of the Indian National Congress?", ["Sarojini Naidu", "Mahatma Gandhi", "Jawaharlal Nehru", "Subhas Chandra Bose"], 1, "Mahatma Gandhi presided over the 1924 Belagavi Congress Session."],
      ["Across which river is the Almatti Dam (Lal Bahadur Shastri Sagar) constructed?", ["Cauvery", "Krishna", "Tungabhadra", "Malaprabha"], 1, "Almatti Dam is built across the Krishna River."],
      ["NEP 2020 replaces the 10+2 school structure with which new curricular structure?", ["5+3+3+4", "5+4+3+3", "6+3+3+3", "4+4+4+3"], 0, "NEP 2020 establishes the 5+3+3+4 structure."],
      ["Which UNESCO World Heritage site in Bagalkote district is known as the 'Cradle of Indian Temple Architecture'?", ["Hampi", "Aihole", "Belur", "Somanathapura"], 1, "Aihole is renowned as the cradle of Indian temple architecture."],
      ["Who was the founder of the Vijayanagara Empire in 1336 CE?", ["Krishnadevaraya", "Harihara I and Bukka Raya I", "Devaraya II", "Rama Raya"], 1, "Founded by Harihara I and Bukka Raya I in 1336 CE."],
      ["Which Constitutional Amendment gave constitutional status to Panchayat Raj Institutions in India?", ["42nd Amendment", "44th Amendment", "73rd Amendment", "74th Amendment"], 2, "The 73rd Constitutional Amendment Act, 1992 institutionalized Panchayat Raj."],
      ["What is the minimum age required to become a member of the Rajya Sabha in India?", ["21 years", "25 years", "30 years", "35 years"], 2, "Article 84 specifies 30 years for Rajya Sabha."],
      ["Which blood group is universally known as the 'Universal Donor'?", ["AB+", "O-", "O+", "A-"], 1, "O-negative lacks A, B, and Rh antigens."],
      ["Where is the headquarters of the Indian Space Research Organisation (ISRO) located?", ["Sriharikota", "Thiruvananthapuram", "Bengaluru", "Hyderabad"], 2, "ISRO headquarters is at Antariksh Bhavan, Bengaluru."],
      ["Which Fundamental Right was removed by the 44th Amendment Act, 1978?", ["Right to Equality", "Right to Property", "Right to Freedom of Religion", "Right against Exploitation"], 1, "Right to Property became a legal right under Article 300A."],
      ["Who composed 'Vande Mataram' in the novel Anandamath?", ["Rabindranath Tagore", "Bankim Chandra Chattopadhyay", "Sarojini Naidu", "Sri Aurobindo"], 1, "Written by Bankim Chandra Chattopadhyay."],
      ["Which vitamin is synthesized in human skin upon exposure to sunlight?", ["Vitamin A", "Vitamin B12", "Vitamin C", "Vitamin D"], 3, "UV-B rays trigger Vitamin D synthesis."],
      ["Bandipur National Park is located in which district of Karnataka?", ["Kodagu", "Chamarajanagar", "Shivamogga", "Uttara Kannada"], 1, "Bandipur National Park is in Chamarajanagar district."],
      ["Who is the ex-officio Chairman of the Rajya Sabha?", ["President of India", "Vice-President of India", "Prime Minister", "Speaker of Lok Sabha"], 1, "The Vice-President of India is the ex-officio Chairman."],
      ["Which gas is predominantly used in electric bulbs to prevent oxidation of the tungsten filament?", ["Oxygen", "Nitrogen / Argon", "Carbon Dioxide", "Hydrogen"], 1, "Inert Argon and Nitrogen prevent tungsten oxidation."],
      ["In which year was the State of Mysore renamed as 'Karnataka'?", ["1956", "1971", "1973", "1975"], 2, "Renamed Karnataka on 1 November 1973 under CM D. Devaraj Urs."],
      ["Which Karnataka Land Reforms Act landmark amendment abolished absentee landlordism under D. Devaraj Urs?", ["1961 Act", "1974 Amendment Act", "1985 Act", "1993 Act"], 1, "The 1974 Karnataka Land Reforms Amendment granted 'Tiller is the Owner' rights."],
      ["What is the SI unit of electric current?", ["Volt", "Ohm", "Ampere", "Coulomb"], 2, "Ampere (A) is the SI base unit of electric current."],
      ["Which waterfall in Karnataka is formed by the Sharavathi River?", ["Gokak Falls", "Jog Falls", "Shivanasamudra Falls", "Abbey Falls"], 1, "Jog Falls is created by the Sharavathi River."],
      ["Who wrote the book 'Discovery of India'?", ["Mahatma Gandhi", "Jawaharlal Nehru", "B. R. Ambedkar", "Sardar Patel"], 1, "Written by Jawaharlal Nehru during imprisonment at Ahmednagar Fort."],
      ["Which organ in the human body purifies blood by filtering nitrogenous waste?", ["Liver", "Kidney", "Lungs", "Pancreas"], 1, "Kidneys filter urea and metabolic wastes via nephrons."],
      ["The Reserve Bank of India (RBI) was nationalized in which year?", ["1935", "1947", "1949", "1955"], 2, "RBI was established in 1935 and nationalized on 1 January 1949."],
      ["Which soil type is most suitable for cotton cultivation in North Karnataka?", ["Laterite soil", "Alluvial soil", "Black cotton soil (Regur)", "Red sandy soil"], 2, "Black soil retains moisture and is ideal for cotton."]
    ];

    const P1_ENG = [
      ["Choose the correct passive voice: 'The teacher praised the diligent student.'", ["The diligent student was praised by the teacher.", "The diligent student is praised by the teacher.", "The diligent student had praised by the teacher.", "The diligent student were praised by the teacher."], 0, "Simple past passive uses 'was + past participle'."],
      ["Identify the synonym of 'METICULOUS':", ["Careless", "Thorough and precise", "Hasty", "Vague"], 1, "Meticulous means showing great attention to detail."],
      ["Identify the antonym of 'BENEVOLENT':", ["Kind", "Generous", "Malevolent", "Charitable"], 2, "Malevolent means wishing evil to others."],
      ["Fill in the blank: 'She has been teaching in this school _____ 2018.'", ["for", "since", "from", "by"], 1, "'Since' is used with a specific point in time."],
      ["Choose the correctly spelt word:", ["Accomodation", "Acommodation", "Accommodation", "Acomodation"], 2, "Double 'c' and double 'm'."],
      ["One-word substitution for 'A person who knows many languages':", ["Polyglot", "Stoic", "Altruist", "Cynic"], 0, "Polyglot refers to a multilingual person."],
      ["Fill in the blank: 'Neither the principal nor the teachers _____ present at the meeting.'", ["was", "were", "is", "has"], 1, "With 'neither...nor', the verb agrees with the nearer plural subject 'teachers'."],
      ["Identify the meaning of the idiom 'To burn the midnight oil':", ["To waste resources", "To work or study late into the night", "To cause a fire", "To sleep early"], 1, "Means studying or working late at night."],
      ["Change into indirect speech: He said, 'I am preparing for the KREIS exam.'", ["He said that he was preparing for the KREIS exam.", "He said that I am preparing for the KREIS exam.", "He says he was preparing for the KREIS exam.", "He told that he is preparing for the KREIS exam."], 0, "Present continuous shifts to past continuous in reported speech."],
      ["Fill in the blank: 'He is senior _____ me by three years.'", ["than", "to", "from", "over"], 1, "Adjectives ending in '-ior' (senior, junior) take 'to'."],
      ["Identify the synonym of 'EPHEMERAL':", ["Permanent", "Short-lived", "Ancient", "Rigid"], 1, "Ephemeral means lasting for a very short time."],
      ["Identify the antonym of 'MITIGATE':", ["Alleviate", "Aggravate", "Reduce", "Soothe"], 1, "Mitigate means to lessen; aggravate means to worsen."],
      ["Spot the correct sentence:", ["One of my friend is a doctor.", "One of my friends is a doctor.", "One of my friends are a doctor.", "One of my friend are doctors."], 1, "'One of + plural noun' takes a singular verb."],
      ["Fill in the blank: 'The train had left before we _____ the station.'", ["reach", "reached", "had reached", "reaching"], 1, "Simple past is used for the later action when past perfect is used for the earlier action."],
      ["One-word substitution for 'A speech delivered without previous preparation':", ["Extempore", "Soliloquy", "Monologue", "Epilogue"], 0, "Extempore means spoken without preparation."],
      ["Choose the correctly spelt word:", ["Entrepreneur", "Entreprenuer", "Enterpreneur", "Entreprener"], 0, "Correct spelling is Entrepreneur."],
      ["Identify the meaning of the idiom 'A blessing in disguise':", ["A cursed event", "An apparent misfortune that eventually has good results", "A religious ceremony", "A hidden enemy"], 1, "Something good that initially seemed bad."],
      ["Fill in the blank: 'She prefers coffee _____ tea.'", ["than", "to", "over", "from"], 1, "'Prefer' takes the preposition 'to'."],
      ["Identify the synonym of 'CANDID':", ["Secretive", "Frank and honest", "Deceptive", "Timid"], 1, "Candid means truthful and straightforward."],
      ["Identify the antonym of 'OBSOLETE':", ["Outdated", "Modern / Current", "Archaic", "Extinct"], 1, "Obsolete means out of date."],
      ["Fill in the blank: 'Hardly had he arrived _____ it started raining.'", ["than", "when", "then", "while"], 1, "'Hardly...when' is the standard correlative conjunction."],
      ["One-word substitution for 'That which cannot be read':", ["Illegible", "Ineligible", "Corrigible", "Audible"], 0, "Illegible means unreadable handwriting or print."],
      ["Choose the correct question tag: 'Let us go for a walk, _____?'", ["shall we", "will we", "don't we", "aren't we"], 0, "Imperatives starting with 'Let us' take 'shall we?'."],
      ["Identify the synonym of 'UBIQUITOUS':", ["Rare", "Present everywhere", "Hidden", "Temporary"], 1, "Ubiquitous means omnipresent."],
      ["Fill in the blank: 'Honesty is _____ best policy.'", ["a", "an", "the", "no article"], 2, "Superlative degree 'best' takes definite article 'the'."]
    ];

    const P1_KAN = [
      ["'ಜ್ಞಾನಪೀಠ ಪ್ರಶಸ್ತಿ' ಪಡೆದ ಮೊದಲ ಕನ್ನಡ ಸಾಹಿತಿ ಯಾರು?", ["ದ.ರಾ. ಬೇಂದ್ರೆ", "ಕುವೆಂಪು (ಕೆ.ವಿ. ಪುಟ್ಟಪ್ಪ)", "ಶಿವರಾಮ ಕಾರಂತ", "ಮಾಸ್ತಿ ವೆಂಕಟೇಶ ಅಯ್ಯಂಗಾರ್"], 1, "1967ರಲ್ಲಿ 'ಶ್ರೀ ರಾಮಾಯಣ ದರ್ಶನಂ' ಕೃತಿಗೆ ಕುವೆಂಪು ಅವರಿಗೆ ಲಭಿಸಿತು."],
      ["'ಮಹಾತ್ಮ' ಪದವು ಯಾವ ಸಂಧಿಗೆ ಉದಾಹರಣೆಯಾಗಿದೆ?", ["ಗುಣ ಸಂಧಿ", "ಸವರ್ಣದೀರ್ಘ ಸಂಧಿ", "ವೃದ್ಧಿ ಸಂಧಿ", "ಯಣ್ ಸಂಧಿ"], 1, "ಮಹಾ + ಆತ್ಮ = ಮಹಾತ್ಮ (ಆ + ಆ = ಆ) ಸವರ್ಣದೀರ್ಘ ಸಂಧಿ."],
      ["ಕನ್ನಡ ವರ್ಣಮಾಲೆಯಲ್ಲಿರುವ ಒಟ್ಟು ಅಕ್ಷರಗಳ ಸಂಖ್ಯೆ ಎಷ್ಟು?", ["47", "49", "50", "52"], 1, "ಸಾಂಪ್ರದಾಯಿಕ ಕನ್ನಡ ವರ್ಣಮಾಲೆಯಲ್ಲಿ 49 ಅಕ್ಷರಗಳಿವೆ."],
      ["'ಕವಿರಾಜಮಾರ್ಗ' ಕೃತಿಯನ್ನು ರಚಿಸಿದವರು ಯಾರು?", ["ಪಂಪ", "ರನ್ನ", "ಶ್ರೀವಿಜಯ", "ಜನ್ನ"], 2, "ಶ್ರೀವಿಜಯನು 'ಕವಿರಾಜಮಾರ್ಗ'ವನ್ನು ರಚಿಸಿದನು."],
      ["'ನವರಾತ್ರಿ' ಪದವು ಯಾವ ಸಮಾಸಕ್ಕೆ ಉದಾಹರಣೆಯಾಗಿದೆ?", ["ತತ್ಪುರುಷ ಸಮಾಸ", "ದ್ವಿಗು ಸಮಾಸ", "ದ್ವಂದ್ವ ಸಮಾಸ", "ಬಹುವ್ರೀಹಿ ಸಮಾಸ"], 1, "ಸಂಖ್ಯಾವಾಚಕ ಪೂರ್ವಪದವಿದ್ದರೆ ದ್ವಿಗು ಸಮಾಸ."],
      ["'ಬೆಳಗು' ಪದದ ವಿರುದ್ಧಾರ್ಥಕ ಪದ ಯಾವುದು?", ["ಹಗಲು", "ಮುಂಜಾನೆ", "ಇರುಳು", "ಸೂರ್ಯ"], 2, "'ಬೆಳಗು' ಪದದ ವಿರುದ್ಧಾರ್ಥಕ ಪದ 'ಇರುಳು'."],
      ["'ಆಕಾಶ' ಪದದ ತದ್ಭವ ರೂಪ ಯಾವುದು?", ["ಆಗಸ", "ಗಗನ", "ನಭ", "ಬಾನು"], 0, "ಆಕಾಶ (ತತ್ಸಮ) -> ಆಗಸ (ತದ್ಭವ)."],
      ["ಕನ್ನಡದ 'ಆದಿಕವಿ' ಎಂದು ಯಾರನ್ನು ಕರೆಯಲಾಗುತ್ತದೆ?", ["ರನ್ನ", "ಪಂಪ", "ಪೊನ್ನ", "ಕುಮಾರವ್ಯಾಸ"], 1, "ಪಂಪನನ್ನು ಕನ್ನಡದ ಆದಿಕವಿ ಎಂದು ಕರೆಯುತ್ತಾರೆ."],
      ["'ಮರದಿಂದ' ಪದದಲ್ಲಿರುವ ವಿಭಕ್ತಿ ಪ್ರತ್ಯಯ ಯಾವುದು?", ["ತೃತೀಯಾ", "ಚತುರ್ಥಿ", "ಪಂಚಮಿ", "ಸಪ್ತಮಿ"], 2, "'ದೆಸೆಯಿಂದ' ಎಂಬುದು ಪಂಚಮಿ ವಿಭಕ್ತಿ ಪ್ರತ್ಯಯ."],
      ["'ವಚನ ಸಾಹಿತ್ಯದ ಪಿತಾಮಹ' ಎಂದು ಯಾರನ್ನು ಕರೆಯುತ್ತಾರೆ?", ["ಬಸವಣ್ಣ", "ಫ.ಗು. ಹಳಕಟ್ಟಿ", "ಅಲ್ಲಮಪ್ರಭು", "ಅಕ್ಕಮಹಾದೇವಿ"], 1, "ಡಾ. ಫ.ಗು. ಹಳಕಟ್ಟಿ ಅವರನ್ನು ವಚನ ಸಾಹಿತ್ಯದ ಪಿತಾಮಹ ಎನ್ನುತ್ತಾರೆ."],
      ["'ದೇವೇಂದ್ರ' ಪದವು ಯಾವ ಸಂಧಿಗೆ ಉದಾಹರಣೆಯಾಗಿದೆ?", ["ಸವರ್ಣದೀರ್ಘ ಸಂಧಿ", "ಗುಣ ಸಂಧಿ", "ವೃದ್ಧಿ ಸಂಧಿ", "ಲೋಪ ಸಂಧಿ"], 1, "ದೇವ + ಇಂದ್ರ = ದೇವೇಂದ್ರ (ಅ + ಇ = ಏ) ಗುಣ ಸಂಧಿ."],
      ["'ಕೈಕಾಲು' ಪದವು ಯಾವ ಸಮಾಸಕ್ಕೆ ಉದಾಹರಣೆಯಾಗಿದೆ?", ["ದ್ವಂದ್ವ ಸಮಾಸ", "ದ್ವಿಗು ಸಮಾಸ", "ಕರ್ಮಧಾರೆಯ ಸಮಾಸ", "ಅಂಶಿ ಸಮಾಸ"], 0, "ಕೈಯೂ + ಕಾಲೂ = ಕೈಕಾಲು (ದ್ವಂದ್ವ ಸಮಾಸ)."],
      ["'ಮಲೆಗಳಲ್ಲಿ ಮದುಮಗಳು' ಕಾದಂಬರಿಯ ಕರ್ತೃ ಯಾರು?", ["ಎಸ್.ಎಲ್. ಭೈರಪ್ಪ", "ಕುವೆಂಪು", "ಯು.ಆರ್. ಅನಂತಮೂರ್ತಿ", "ಪೂರ್ಣಚಂದ್ರ ತೇಜಸ್ವಿ"], 1, "ಕುವೆಂಪು ಅವರ ಪ್ರಸಿದ್ಧ ಕಾದಂಬರಿ."],
      ["'ಚಂದ್ರ' ಪದದ ಸಮಾನಾರ್ಥಕ ಪದವಲ್ಲದ್ದು ಯಾವುದು?", ["ಶಶಿ", "ಇಂದು", "ದಿನಕರ", "ಸೋಮ"], 2, "ದಿನಕರ ಎಂದರೆ ಸೂರ್ಯ; ಉಳಿದವು ಚಂದ್ರನ ಸಮಾನಾರ್ಥಕಗಳು."],
      ["'ಗದಾಯುದ್ಧ' (ಸಾಹಸಭೀಮ ವಿಜಯ) ಕೃತಿಯನ್ನು ಬರೆದವರು ಯಾರು?", ["ಪಂಪ", "ರನ್ನ", "ಜನ್ನ", "ಹರಿಹರ"], 1, "ಮಹಾಕವಿ ರನ್ನನು ಗದಾಯುದ್ಧವನ್ನು ರಚಿಸಿದನು."],
      ["'ಅತ್ಯಂತ' ಪದವು ಯಾವ ಸಂಧಿಗೆ ಉದಾಹರಣೆಯಾಗಿದೆ?", ["ಯಣ್ ಸಂಧಿ", "ಗುಣ ಸಂಧಿ", "ವೃದ್ಧಿ ಸಂಧಿ", "ಆಗಮ ಸಂಧಿ"], 0, "ಅತಿ + ಅಂತ = ಅತ್ಯಂತ (ಇ + ಅ = ಯ) ಯಣ್ ಸಂಧಿ."],
      ["'ಮುಕ್ಕಣ್ಣ' ಪದವು ಯಾವ ಸಮಾಸಕ್ಕೆ ಉದಾಹರಣೆಯಾಗಿದೆ?", ["ದ್ವಿಗು ಸಮಾಸ", "ಬಹುವ್ರೀಹಿ ಸಮಾಸ", "ತತ್ಪುರುಷ ಸಮಾಸ", "ಗಮಕ ಸಮಾಸ"], 1, "ಮೂರು ಕಣ್ಣು ಉಳ್ಳವನು ಯಾರೋ ಅವನು (ಶಿವ) - ಬಹುವ್ರೀಹಿ ಸಮಾಸ."],
      ["'ಪಕ್ಷಿ' ಪದದ ತದ್ಭವ ರೂಪ ಯಾವುದು?", ["ಹಕ್ಕಿ", "ಖಗ", "ವಿಹಗ", "ಪತಂಗ"], 0, "ಪಕ್ಷಿ (ತತ್ಸಮ) -> ಹಕ್ಕಿ (ತದ್ಭವ)."],
      ["ಕರ್ನಾಟಕದ ರಾಜ್ಯ ಗೀತೆ 'ಜಯ ಭಾರತ ಜನನಿಯ ತನುಜಾತೆ' ರಚಿಸಿದವರು ಯಾರು?", ["ದ.ರಾ. ಬೇಂದ್ರೆ", "ಕುವೆಂಪು", "ಗೋವಿಂದ ಪೈ", "ಕಯ್ಯಾರ ಕಿಞ್ಞಣ್ಣ ರೈ"], 1, "ರಾಷ್ಟ್ರಕವಿ ಕುವೆಂಪು ರಚಿಸಿದ್ದಾರೆ."],
      ["'ಮನೆಯಲಿ' ಪದದಲ್ಲಿರುವ ವಿಭಕ್ತಿ ಪ್ರತ್ಯಯ ಯಾವುದು?", ["ಷಷ್ಠಿ", "ಸಪ್ತಮಿ", "ಪ್ರಥಮಾ", "ದ್ವಿತೀಯಾ"], 1, "'ಅಲ್ಲಿ' ಎಂಬುದು ಸಪ್ತಮಿ ವಿಭಕ್ತಿ ಪ್ರತ್ಯಯ."],
      ["'ಕರ್ನಾಟಕ ಭಾರತ ಕಥಾಮಂಜರಿ' (ಗದುಗಿನ ಭಾರತ) ಬರೆದವರು ಯಾರು?", ["ಕುಮಾರವ್ಯಾಸ", "ಲಕ್ಷ್ಮೀಶ", "ಚಾಮರಸ", "ರಾಘವಾಂಕ"], 0, "ಗದುಗಿನ ನಾರಣಪ್ಪ (ಕುಮಾರವ್ಯಾಸ) ರಚಿಸಿದ್ದಾರೆ."],
      ["'ಅಂಗೈ' ಪದವು ಯಾವ ಸಮಾಸಕ್ಕೆ ಉದಾಹರಣೆಯಾಗಿದೆ?", ["ಅಂಶಿ ಸಮಾಸ", "ದ್ವಿಗು ಸಮಾಸ", "ಕ್ರಿಯಾ ಸಮಾಸ", "ದ್ವಂದ್ವ ಸಮಾಸ"], 0, "ಕೈಯ + ಅಂಗ = ಅಂಗೈ (ಅಂಶಿ ಸಮಾಸ)."],
      ["ಕನ್ನಡದ ಮೊದಲ ಶಾಸನ ಯಾವುದು?", ["ಹಲ್ಮಿಡಿ ಶಾಸನ", "ಐಹೊಳೆ ಶಾಸನ", "ಬಾದಾಮಿ ಶಾಸನ", "ತಾಳಗುಂದ ಶಾಸನ"], 0, "ಕ್ರಿ.ಶ. 450ರ ಹಲ್ಮಿಡಿ ಶಾಸನ ಕನ್ನಡದ ಮೊದಲ ಶಾಸನ."],
      ["'ವಿದ್ಯಾಭ್ಯಾಸ' ಪದವು ಯಾವ ಸಂಧಿಗೆ ಉದಾಹರಣೆಯಾಗಿದೆ?", ["ಸವರ್ಣದೀರ್ಘ ಸಂಧಿ", "ಗುಣ ಸಂಧಿ", "ಆದೇಶ ಸಂಧಿ", "ಲೋಪ ಸಂಧಿ"], 0, "ವಿದ್ಯಾ + ಅಭ್ಯಾಸ = ವಿದ್ಯಾಭ್ಯಾಸ (ಸವರ್ಣದೀರ್ಘ ಸಂಧಿ)."],
      ["'ನಾಕುತಂತಿ' ಕವನ ಸಂಕಲನಕ್ಕೆ ಜ್ಞಾನಪೀಠ ಪ್ರಶಸ್ತಿ ಪಡೆದವರು ಯಾರು?", ["ಕುವೆಂಪು", "ದ.ರಾ. ಬೇಂದ್ರೆ", "ವಿ.ಕೃ. ಗೋಕಾಕ", "ಚಂದ್ರಶೇಖರ ಕಂಬಾರ"], 1, "1973ರಲ್ಲಿ ದ.ರಾ. ಬೇಂದ್ರೆ ಅವರಿಗೆ 'ನಾಕುತಂತಿ' ಕೃತಿಗೆ ಜ್ಞಾನಪೀಠ ಲಭಿಸಿತು."]
    ];

    const P1_COMP = [
      ["Which memory is volatile and loses its contents when power is turned off?", ["ROM", "RAM", "SSD", "Flash Drive"], 1, "RAM is volatile primary memory."],
      ["In MS Excel, which function calculates the arithmetic average of selected cells?", ["=MEAN()", "=AVG()", "=AVERAGE()", "=SUM()"], 2, "=AVERAGE() computes the arithmetic mean."],
      ["What does 'URL' stand for?", ["Uniform Resource Locator", "Universal Routing Link", "Unified Resource List", "Uniform Retrieval Layer"], 0, "Uniform Resource Locator."],
      ["Which shortcut key undoes the last action in Windows?", ["Ctrl + Y", "Ctrl + Z", "Ctrl + X", "Ctrl + U"], 1, "Ctrl + Z undoes the last action."],
      ["Which protocol is used to send emails from a client to a mail server?", ["POP3", "IMAP", "SMTP", "HTTP"], 2, "SMTP (Simple Mail Transfer Protocol) sends emails."],
      ["1 Terabyte (TB) is equal to how many Gigabytes (GB) in binary standard?", ["512 GB", "1000 GB", "1024 GB", "2048 GB"], 2, "1 TB = 2^10 GB = 1024 GB."],
      ["Which key is used to start a slideshow from the current slide in MS PowerPoint?", ["F5", "Shift + F5", "Ctrl + F5", "Alt + F5"], 1, "Shift + F5 starts from the current slide; F5 starts from slide 1."],
      ["What is the brain of the computer system?", ["RAM", "CPU", "Hard Disk", "Motherboard"], 1, "Central Processing Unit (CPU)."],
      ["Which type of software is Linux?", ["Application Software", "Open-Source Operating System", "Firmware", "Database"], 1, "Linux is an open-source OS kernel."],
      ["What does 'PDF' stand for?", ["Portable Document Format", "Printable Data File", "Public Document Folder", "Programmed Data Format"], 0, "Portable Document Format."],
      ["Which device converts digital signals into analog signals for telephone lines?", ["Router", "Switch", "Modem", "Hub"], 2, "Modem (Modulator-Demodulator)."],
      ["In MS Word, what is the shortcut key for 'Find and Replace'?", ["Ctrl + F", "Ctrl + H", "Ctrl + R", "Ctrl + G"], 1, "Ctrl + H opens Find and Replace."],
      ["Which of the following is an input device?", ["Monitor", "Plotter", "Barcode Reader", "Speaker"], 2, "Barcode reader captures input data."],
      ["What is phishing in cybersecurity?", ["Hardware failure", "Fraudulent attempt to steal sensitive credentials via fake messages", "Data compression", "Disk defragmentation"], 1, "Phishing tricks users into revealing passwords or bank details."],
      ["Which generation of computers introduced microprocessors?", ["First", "Second", "Third", "Fourth"], 3, "Fourth generation computers use VLSI microprocessors."]
    ];

    const P1_APT = [
      ["Find the next number in the series: 3, 7, 15, 31, 63, ?", ["95", "125", "127", "131"], 2, "2(63) + 1 = 127."],
      ["A train 150 m long passes a pole in 15 seconds. What is its speed in km/h?", ["30 km/h", "36 km/h", "40 km/h", "45 km/h"], 1, "(150/15) × (18/5) = 36 km/h."],
      ["An article bought for ₹800 is sold for ₹920. Find the profit percentage.", ["12%", "15%", "18%", "20%"], 1, "(120/800) × 100 = 15%."],
      ["If 12 workers complete a task in 10 days, how many days will 15 workers take?", ["6 days", "8 days", "9 days", "12 days"], 1, "(12 × 10) / 15 = 8 days."],
      ["Find the Simple Interest on ₹5000 at 8% per annum for 3 years.", ["₹1000", "₹1200", "₹1500", "₹800"], 1, "SI = (5000 × 8 × 3)/100 = ₹1200."],
      ["What is the average of the first five prime numbers?", ["5.0", "5.2", "5.6", "6.0"], 2, "(2 + 3 + 5 + 7 + 11)/5 = 28/5 = 5.6."],
      ["If CAT is coded as 24 and DOG is coded as 26, how is BAT coded?", ["21", "23", "25", "27"], 1, "B(2) + A(1) + T(20) = 23."],
      ["The ratio of two numbers is 3:4 and their HCF is 5. What is their LCM?", ["40", "60", "80", "120"], 1, "Numbers are 15 and 20; LCM = 60."],
      ["A man walks 4 km North, then turns right and walks 3 km East. How far is he from the starting point?", ["5 km", "6 km", "7 km", "1 km"], 0, "sqrt(4² + 3²) = 5 km."],
      ["What is 35% of 400?", ["120", "140", "150", "160"], 1, "0.35 × 400 = 140."]
    ];

    function buildPaper1_100() {
      const list = [];
      P1_GK.forEach(x => list.push({ sec: "General Knowledge & Current Affairs", q: x[0], opts: x[1], ans: x[2], exp: x[3] }));
      P1_ENG.forEach(x => list.push({ sec: "General English", q: x[0], opts: x[1], ans: x[2], exp: x[3] }));
      P1_KAN.forEach(x => list.push({ sec: "General Kannada", q: x[0], opts: x[1], ans: x[2], exp: x[3] }));
      P1_COMP.forEach(x => list.push({ sec: "Computer Knowledge", q: x[0], opts: x[1], ans: x[2], exp: x[3] }));
      P1_APT.forEach(x => list.push({ sec: "Mental Ability & Aptitude", q: x[0], opts: x[1], ans: x[2], exp: x[3] }));
      return list;
    }

    function buildPaper2Math_100() {
      const list = [];
      const u1 = [
        ["If \\(A\\) is a \\(3\\times 3\\) real skew-symmetric matrix, then \\(\\det(A)\\) is:", ["1", "-1", "0", "3"], 2, "Determinant of any odd-order skew-symmetric matrix is 0."],
        ["If eigenvalues of \\(A\\) are 2 and 5, the eigenvalues of \\(A^2 + 3I\\) are:", ["7 and 28", "4 and 25", "5 and 8", "10 and 15"], 0, "Eigenvalues of f(A) are f(λ): 2²+3=7, 5²+3=28."],
        ["The rank of a \\(4\\times 4\\) identity matrix \\(I_4\\) is:", ["1", "2", "3", "4"], 3, "All 4 rows are linearly independent."],
        ["A square matrix \\(A\\) is orthogonal if:", ["\\(A^T = A\\)", "\\(A^T = -A\\)", "\\(A^T A = I\\)", "\\(A^2 = I\\)"], 2, "Orthogonal matrices satisfy A^T A = I."],
        ["The trace of the matrix \\(\\begin{pmatrix} 4 & -2 \\\\ 7 & 9 \\end{pmatrix}\\) is:", ["13", "5", "50", "-14"], 0, "Trace = sum of diagonal entries = 4 + 9 = 13."],
        ["By Cayley-Hamilton theorem, every square matrix satisfies its own:", ["Adjoint equation", "Characteristic equation", "Normal equation", "Auxiliary equation"], 1, "Every square matrix satisfies its characteristic polynomial."],
        ["If \\(\\det(A) = 5\\) for a \\(3\\times 3\\) matrix \\(A\\), then \\(\\det(2A)\\) equals:", ["10", "20", "40", "80"], 2, "det(kA) = k^n det(A) = 2³ × 5 = 40."],
        ["The eigenvalues of a Hermitian matrix are always:", ["Purely imaginary", "Real", "Zero", "Complex conjugates"], 1, "Hermitian matrices have strictly real eigenvalues."],
        ["For what value of \\(k\\) is the matrix \\(\\begin{pmatrix} 2 & 4 \\\\ 3 & k \\end{pmatrix}\\) singular?", ["4", "5", "6", "8"], 2, "det = 2k - 12 = 0 => k = 6."],
        ["The dimension of the vector space \\(\\mathbb{R}^5\\) over \\(\\mathbb{R}\\) is:", ["1", "4", "5", "25"], 2, "Standard basis has 5 linearly independent vectors."],
        ["If \\(A\\) and \\(B\\) are invertible matrices of same order, then \\((AB)^{-1}\\) equals:", ["\\(A^{-1}B^{-1}\\)", "\\(B^{-1}A^{-1}\\)", "\\(AB\\)", "\\(B^T A^T\\)"], 1, "Reversal law for matrix inverses."],
        ["The sum of the eigenvalues of a square matrix equals its:", ["Determinant", "Rank", "Trace", "Nullity"], 2, "Sum of eigenvalues = Trace(A)."],
        ["The product of the eigenvalues of a square matrix equals its:", ["Trace", "Determinant", "Rank", "Norm"], 1, "Product of eigenvalues = det(A)."],
        ["If rank of augmented matrix \\([A|B]\\) equals rank of \\(A\\) and is less than number of unknowns \\(n\\), the system has:", ["No solution", "Unique solution", "Infinitely many solutions", "Trivial solution only"], 2, "Consistent system with r < n has infinitely many solutions."],
        ["A matrix \\(A\\) satisfying \\(A^2 = A\\) is called:", ["Nilpotent", "Idempotent", "Involutory", "Unitary"], 1, "A² = A defines an idempotent matrix."],
        ["The eigenvalues of an idempotent matrix can only be:", ["0 and 1", "-1 and 1", "0 and -1", "1 and 2"], 0, "λ² = λ => λ ∈ {0, 1}."],
        ["Which of the following sets of vectors in \\(\\mathbb{R}^2\\) is linearly dependent?", ["{(1,0), (0,1)}", "{(1,2), (2,4)}", "{(1,1), (1,-1)}", "{(2,3), (3,2)}"], 1, "(2,4) = 2(1,2), so they are scalar multiples."],
        ["The nullity of a \\(5\\times 5\\) matrix of rank 3 is:", ["1", "2", "3", "5"], 1, "By Rank-Nullity Theorem: 3 + nullity = 5 => nullity = 2."],
        ["If \\(A\\) is a unitary matrix, then \\(|\\det(A)|\\) equals:", ["0", "1", "2", "-1"], 1, "Unitary matrices preserve norm so |det(A)| = 1."],
        ["The quadratic form \\(x^2 + 4xy + y^2\\) corresponds to the symmetric matrix:", ["\\(\\begin{pmatrix} 1 & 4 \\\\ 4 & 1 \\end{pmatrix}\\)", "\\(\\begin{pmatrix} 1 & 2 \\\\ 2 & 1 \\end{pmatrix}\\)", "\\(\\begin{pmatrix} 2 & 1 \\\\ 1 & 2 \\end{pmatrix}\\)", "\\(\\begin{pmatrix} 1 & -2 \\\\ -2 & 1 \\end{pmatrix}\\)"], 1, "Off-diagonal entries are half the xy-coefficient: 4/2 = 2."]
      ];
      u1.forEach(x => list.push({ sec: "Linear Algebra & Matrices", q: x[0], opts: x[1], ans: x[2], exp: x[3] }));

      const u2 = [
        ["Evaluate \\(\\lim_{x\\to 0} \\frac{\\sin 7x}{\\tan 2x}\\):", ["2/7", "7/2", "1", "0"], 1, "7/2 by standard trigonometric limits."],
        ["If \\(u(x,y) = x^3 + y^3 + 3xy^2\\), then \\(x\\frac{\\partial u}{\\partial x} + y\\frac{\\partial u}{\\partial y}\\) equals:", ["u", "2u", "3u", "0"], 2, "Homogeneous function of degree n = 3 => 3u by Euler's theorem."],
        ["The radius of curvature of the curve \\(y = e^x\\) at \\((0,1)\\) is:", ["\\(\\sqrt{2}\\)", "\\(2\\sqrt{2}\\)", "1", "2"], 1, "y'=1, y''=1 at x=0; ρ = (1+1)^(3/2)/1 = 2√2."],
        ["The value of the Beta function \\(B(1, 1)\\) is:", ["0", "1/2", "1", "2"], 2, "B(1,1) = Γ(1)Γ(1)/Γ(2) = 1/1 = 1."],
        ["The value of \\(\\Gamma(1/2)\\) is:", ["\\(\\pi\\)", "\\(\\sqrt{\\pi}\\)", "\\(\\pi/2\\)", "1"], 1, "Standard Gamma identity Γ(1/2) = √π."],
        ["The series \\(\\sum_{n=1}^{\\infty} \\frac{1}{n^p}\\) converges if and only if:", ["\\(p < 1\\)", "\\(p \\le 1\\)", "\\(p > 1\\)", "\\(p = 1\\)"], 2, "p-series test: converges iff p > 1."],
        ["Rolle's theorem is NOT applicable to \\(f(x) = |x|\\) on \\([-1, 1]\\) because:", ["f is not continuous", "f is not differentiable at x = 0", "f(-1) ≠ f(1)", "f is unbounded"], 1, "|x| has a sharp corner at x = 0."],
        ["The Maclaurin series expansion of \\(e^x\\) is:", ["\\(\\sum_{n=0}^\\infty \\frac{x^n}{n!}\\)", "\\(\\sum_{n=0}^\\infty (-1)^n \\frac{x^n}{n!}\\)", "\\(\\sum_{n=1}^\\infty \\frac{x^n}{n}\\)", "\\(\\sum_{n=0}^\\infty x^n\\)"], 0, "Standard exponential Taylor series at x = 0."],
        ["Evaluate \\(\\int_0^{\\pi/2} \\sin^2 x \\, dx\\):", ["\\(\\pi/2\\)", "\\(\\pi/4\\)", "\\(\\pi\\)", "1"], 1, "By Wallis formula: (1/2)*(π/2) = π/4."],
        ["The Jacobian \\(\\frac{\\partial(x,y)}{\\partial(r,\\theta)}\\) for polar coordinates \\(x = r\\cos\\theta, y = r\\sin\\theta\\) is:", ["1", "r", "\\(r^2\\)", "\\(\\cos\\theta\\)"], 1, "Determinant of Jacobian matrix = r(cos²θ + sin²θ) = r."],
        ["A function \\(f(x)\\) has a local minimum at \\(x = c\\) if \\(f'(c) = 0\\) and:", ["\\(f''(c) < 0\\)", "\\(f''(c) > 0\\)", "\\(f''(c) = 0\\)", "\\(f'(c) > 0\\)"], 1, "Positive second derivative indicates concave up (local minimum)."],
        ["The divergence of the position vector \\(\\mathbf{r} = x\\hat{i} + y\\hat{j} + z\\hat{k}\\) is:", ["0", "1", "2", "3"], 3, "∂x/∂x + ∂y/∂y + ∂z/∂z = 1 + 1 + 1 = 3."],
        ["The curl of any conservative (gradient) vector field \\(\\nabla \\phi\\) is always:", ["1", "\\(\\phi\\)", "\\(\\mathbf{0}\\)", "Undefined"], 2, "curl(grad φ) = 0 identically."],
        ["By Gauss Divergence Theorem, \\(\\iint_S \\mathbf{F}\\cdot \\hat{n}\\, dS\\) equals:", ["\\(\\iiint_V (\\nabla \\cdot \\mathbf{F})\\, dV\\)", "\\(\\iiint_V (\\nabla \\times \\mathbf{F})\\, dV\\)", "\\(\\oint_C \\mathbf{F}\\cdot d\\mathbf{r}\\)", "0"], 0, "Converts closed surface flux integral into volume integral of divergence."],
        ["The sequence \\(a_n = \\left(1 + \\frac{1}{n}\\right)^n\\) converges as \\(n \\to \\infty\\) to:", ["1", "0", "e", "\\(\\infty\\)"], 2, "Classic limit definition of Euler's number e."],
        ["Every bounded monotonic sequence of real numbers is:", ["Divergent", "Oscillatory", "Convergent", "Unbounded"], 2, "Monotone Convergence Theorem."],
        ["Evaluate \\(\\int_0^\\infty e^{-x} x^4 \\, dx\\):", ["4", "12", "24", "120"], 2, "Equals Γ(5) = 4! = 24."],
        ["The directional derivative of \\(\\phi(x,y,z)\\) is maximum in the direction of:", ["\\(-\\nabla\\phi\\)", "\\(\\nabla\\phi\\)", "Normal to \\(\\nabla\\phi\\)", "\\(\\mathbf{r}\\)"], 1, "Maximum rate of change occurs along the gradient vector."],
        ["If \\(u = \\sin^{-1}(x/y)\\), the degree of homogeneity of \\(u\\) is:", ["1", "-1", "0", "2"], 2, "u(tx, ty) = t^0 u(x,y), so degree n = 0."],
        ["Stokes' theorem relates a surface integral of curl to a:", ["Volume integral", "Line integral around the boundary curve", "Double integral", "Triple integral"], 1, "∬_S (∇ × F)·n dS = ∮_C F·dr."]
      ];
      u2.forEach(x => list.push({ sec: "Calculus & Real Analysis", q: x[0], opts: x[1], ans: x[2], exp: x[3] }));

      const u3 = [
        ["The order and degree of the ODE \\(\\left(\\frac{d^2y}{dx^2}\\right)^3 + \\left(\\frac{dy}{dx}\\right)^4 + y = 0\\) are:", ["Order 2, Degree 3", "Order 3, Degree 2", "Order 2, Degree 4", "Order 4, Degree 2"], 0, "Highest derivative is d²y/dx² (order 2) raised to power 3 (degree 3)."],
        ["The integrating factor of \\(\\frac{dy}{dx} + \\frac{3}{x}y = x^2\\) is:", ["\\(3\\ln x\\)", "\\(x^3\\)", "\\(e^{3x}\\)", "\\(1/x^3\\)"], 1, "exp(∫ 3/x dx) = x³."],
        ["The complementary function of \\((D^2 - 5D + 6)y = 0\\) is:", ["\\(c_1 e^{2x} + c_2 e^{3x}\\)", "\\(c_1 e^{-2x} + c_2 e^{-3x}\\)", "\\((c_1 + c_2 x)e^{2x}\\)", "\\(c_1 \\cos 2x + c_2 \\sin 3x\\)"], 0, "Roots of m² - 5m + 6 = 0 are m = 2, 3."],
        ["The particular integral of \\((D^2 + 4)y = \\sin 2x\\) is:", ["\\(-\\frac{x}{4}\\cos 2x\\)", "\\(\\frac{x}{4}\\sin 2x\\)", "\\(\\frac{1}{8}\\sin 2x\\)", "\\(-\\frac{1}{4}\\cos 2x\\)"], 0, "Case of failure: x / (2D) sin 2x = -(x/4) cos 2x."],
        ["The Wronskian of \\(e^x\\) and \\(e^{2x}\\) is:", ["\\(e^{3x}\\)", "\\(-e^{3x}\\)", "\\(2e^{3x}\\)", "0"], 0, "W = e^x(2e^{2x}) - e^{2x}(e^x) = e^{3x}."],
        ["The PDE \\(u_{xx} + 4u_{xy} + 4u_{yy} = 0\\) is:", ["Elliptic", "Parabolic", "Hyperbolic", "Linear first-order"], 1, "B² - 4AC = 16 - 16 = 0 => Parabolic."],
        ["The 1D wave equation \\(u_{tt} = c^2 u_{xx}\\) is classified as:", ["Elliptic", "Parabolic", "Hyperbolic", "Degenerate"], 2, "B² - 4AC = 0 - 4(1)(-c²) = 4c² > 0 => Hyperbolic."],
        ["The 2D Laplace equation \\(u_{xx} + u_{yy} = 0\\) is:", ["Elliptic", "Parabolic", "Hyperbolic", "Nonlinear"], 0, "B² - 4AC = 0 - 4(1)(1) = -4 < 0 => Elliptic."],
        ["The Laplace transform of \\(t^n\\) (for integer \\(n \\ge 0\\)) is:", ["\\(\\frac{n!}{s^{n+1}}\\)", "\\(\\frac{n!}{s^n}\\)", "\\(\\frac{(n-1)!}{s^{n+1}}\\)", "\\(\\frac{1}{s^{n+1}}\\)"], 0, "L{t^n} = n! / s^(n+1)."],
        ["The inverse Laplace transform of \\(\\frac{1}{s^2 + a^2}\\) is:", ["\\(\\cos at\\)", "\\(\\frac{1}{a}\\sin at\\)", "\\(\\sinh at\\)", "\\(e^{-at}\\)"], 1, "L{sin at} = a/(s²+a²)."],
        ["An exact differential equation \\(M\\,dx + N\\,dy = 0\\) satisfies:", ["\\(\\frac{\\partial M}{\\partial x} = \\frac{\\partial N}{\\partial y}\\)", "\\(\\frac{\\partial M}{\\partial y} = \\frac{\\partial N}{\\partial x}\\)", "\\(M + N = 0\\)", "\\(MN = 1\\)"], 1, "Necessary and sufficient condition for exactness."],
        ["Charpit's method is used to solve:", ["Linear ODEs", "First-order nonlinear PDEs", "Second-order linear PDEs", "Integral equations"], 1, "Charpit's method finds complete integrals of nonlinear 1st-order PDEs."],
        ["The Legendre polynomial \\(P_2(x)\\) is equal to:", ["x", "\\(\\frac{1}{2}(3x^2 - 1)\\)", "\\(\\frac{1}{2}(5x^3 - 3x)\\)", "\\(x^2 - 1\\)"], 1, "Standard second-degree Legendre polynomial."],
        ["The orthogonality property of Legendre polynomials on \\([-1, 1]\\) states that for \\(m \\neq n\\), \\(\\int_{-1}^1 P_m(x)P_n(x)\\,dx\\) equals:", ["1", "2/(2n+1)", "0", "-1"], 2, "Legendre polynomials are mutually orthogonal on [-1,1]."],
        ["Bessel's function \\(J_0(0)\\) equals:", ["0", "1", "-1", "\\(\\infty\\)"], 1, "J_0(0) = 1 while J_n(0) = 0 for n ≥ 1."],
        ["The general solution of Clairaut's equation \\(y = px + f(p)\\) is obtained by:", ["Setting p = 0", "Replacing p by an arbitrary constant c", "Integrating twice", "Substituting y = vx"], 1, "y = cx + f(c) is the general solution."],
        ["In boundary layer theory, the Blasius equation is a third-order nonlinear ODE of the form:", ["\\(f''' + f f'' = 0\\)", "\\(2f''' + f f'' = 0\\)", "\\(f''' - (f')^2 = 0\\)", "\\(f'' + f f' = 0\\)"], 1, "2f''' + ff'' = 0 is the classical Blasius flat-plate equation."],
        ["The Laplace transform of \\(e^{at} f(t)\\) is given by:", ["\\(F(s+a)\\)", "\\(F(s-a)\\)", "\\(e^{-as}F(s)\\)", "\\(aF(s)\\)"], 1, "First shifting theorem: L{e^{at}f(t)} = F(s-a)."],
        ["Lagrange's linear PDE has the standard form:", ["\\(Pp + Qq = R\\)", "\\(p^2 + q^2 = 1\\)", "\\(r + s + t = 0\\)", "\\(pq = z\\)"], 0, "Pp + Qq = R where p = ∂z/∂x, q = ∂z/∂y."],
        ["The Fourier sine transform of \\(f(x) = e^{-ax}\\) (\\(a > 0\\)) is:", ["\\(\\frac{s}{s^2 + a^2}\\)", "\\(\\frac{a}{s^2 + a^2}\\)", "\\(\\frac{1}{s+a}\\)", "\\(\\frac{2s}{s^2+a^2}\\)"], 0, "∫_0^∞ e^{-ax} sin(sx) dx = s / (s² + a²)."]
      ];
      u3.forEach(x => list.push({ sec: "Ordinary & Partial Differential Equations", q: x[0], opts: x[1], ans: x[2], exp: x[3] }));

      const u4 = [
        ["If \\(f(z) = u + iv\\) is analytic, the Cauchy-Riemann equations are:", ["\\(u_x = v_y, u_y = -v_x\\)", "\\(u_x = -v_y, u_y = v_x\\)", "\\(u_x = v_x, u_y = v_y\\)", "\\(u_x + v_y = 0\\)"], 0, "Fundamental C-R conditions."],
        ["Evaluate \\(\\oint_{|z|=3} \\frac{1}{z - 2}\\, dz\\):", ["0", "\\(\\pi i\\)", "\\(2\\pi i\\)", "\\(4\\pi i\\)"], 2, "z = 2 lies inside |z| = 3; value is 2πi."],
        ["The real and imaginary parts of an analytic function are always:", ["Linear functions", "Harmonic functions", "Exponential functions", "Constant functions"], 1, "Both u and v satisfy Laplace's equation u_xx + u_yy = 0."],
        ["The residue of \\(f(z) = \\frac{e^z}{z - 1}\\) at \\(z = 1\\) is:", ["1", "e", "0", "1/e"], 1, "Simple pole at z = 1: Res = lim (z-1)f(z) = e^1 = e."],
        ["Which of the following functions is nowhere analytic?", ["\\(f(z) = z^2\\)", "\\(f(z) = e^z\\)", "\\(f(z) = \\bar{z}\\)", "\\(f(z) = \\sin z\\)"], 2, "Conjugate function f(z) = x - iy fails C-R equations everywhere."],
        ["The singularity of \\(f(z) = \\frac{\\sin z}{z}\\) at \\(z = 0\\) is a:", ["Simple pole", "Essential singularity", "Removable singularity", "Branch point"], 2, "lim_{z->0} (sin z)/z = 1 exists finitely."],
        ["The singularity of \\(f(z) = e^{1/z}\\) at \\(z = 0\\) is:", ["Removable singularity", "Simple pole", "Pole of order 2", "Essential singularity"], 3, "Laurent series has infinitely many negative powers of z."],
        ["By Liouville's Theorem, every bounded entire function must be:", ["A polynomial of degree 1", "A constant", "Zero", "Periodic"], 1, "Bounded entire functions are constant."],
        ["The bilinear transformation \\(w = \\frac{az + b}{cz + d}\\) maps circles and lines onto:", ["Parabolas", "Ellipses", "Circles and lines", "Hyperbolas only"], 2, "Möbius transformations preserve generalized circles."],
        ["Evaluate \\(\\oint_{|z|=1} \\frac{1}{z^2}\\, dz\\):", ["\\(2\\pi i\\)", "\\(\\pi i\\)", "0", "1"], 2, "Residue of 1/z² at z = 0 is 0."],
        ["The principal value of \\(\\log(-1)\\) is:", ["0", "\\(\\pi i\\)", "\\(-\\pi i\\)", "\\(2\\pi i\\)"], 1, "ln|-1| + i·arg(-1) = 0 + iπ = πi."],
        ["The radius of convergence of the power series \\(\\sum_{n=0}^{\\infty} \\frac{z^n}{n!}\\) is:", ["0", "1", "e", "\\(\\infty\\)"], 3, "Converges for all complex z (entire function)."],
        ["A conformal mapping preserves:", ["Distances", "Areas", "Angles in both magnitude and sense", "Curvature"], 2, "Analytic functions with f'(z) ≠ 0 are conformal."],
        ["The harmonic conjugate of \\(u(x,y) = x^2 - y^2\\) is:", ["\\(2xy\\)", "\\(-2xy\\)", "\\(x^2 + y^2\\)", "\\(x + y\\)"], 0, "Since z² = (x² - y²) + i(2xy), v = 2xy."],
        ["By Cauchy's Integral Theorem, if \\(f(z)\\) is analytic inside and on a simple closed contour \\(C\\), then \\(\\oint_C f(z)\\,dz\\) is:", ["1", "\\(2\\pi i\\)", "0", "\\(\\infty\\)"], 2, "Integral of an analytic function around a closed loop is 0."],
        ["The fixed points of the mapping \\(w = \\frac{1}{z}\\) are:", ["0 and 1", "1 and -1", "i and -i", "0 and ∞"], 1, "z = 1/z => z² = 1 => z = ±1."],
        ["The cross-ratio of four distinct complex points is invariant under:", ["Translation only", "Rotation only", "Bilinear (Möbius) transformations", "Conjugation"], 2, "Cross-ratio is invariant under any Möbius transformation."],
        ["The pole of \\(f(z) = \\frac{1}{(z - 3)^4}\\) at \\(z = 3\\) has order:", ["1", "2", "3", "4"], 3, "Denominator vanishes to order 4 at z = 3."],
        ["For any complex number \\(z\\), \\(\\cos^2 z + \\sin^2 z\\) equals:", ["0", "1", "-1", "\\(e^{2iz}\\)"], 1, "Trigonometric identity holds across the complex plane."],
        ["If \\(f(z)\\) has a simple pole at \\(z = z_0\\), then \\(\\text{Res}_{z=z_0} f(z)\\) equals:", ["\\(\\lim_{z\\to z_0} (z - z_0)f(z)\\)", "\\(\\lim_{z\\to z_0} f(z)\\)", "\\(f'(z_0)\\)", "0"], 0, "Standard simple pole residue formula."]
      ];
      u4.forEach(x => list.push({ sec: "Complex Analysis", q: x[0], opts: x[1], ans: x[2], exp: x[3] }));

      const u5 = [
        ["For a Poisson distribution with parameter \\(\\lambda = 5\\), the variance is:", ["\\(\\sqrt{5}\\)", "5", "25", "1/5"], 1, "Poisson Mean = Variance = λ = 5."],
        ["For a Binomial distribution \\(B(n, p)\\), the variance is:", ["np", "npq", "p/n", "\\(\\sqrt{npq}\\)"], 1, "Variance = np(1 - p) = npq."],
        ["If \\(A\\) and \\(B\\) are independent events with \\(P(A) = 0.4\\) and \\(P(B) = 0.5\\), then \\(P(A \\cap B)\\) is:", ["0.9", "0.2", "0.1", "0.45"], 1, "P(A ∩ B) = P(A)P(B) = 0.4 × 0.5 = 0.2."],
        ["The total area under the standard normal probability density curve is:", ["0", "0.5", "1", "\\(\\pi\\)"], 2, "Total probability over (-∞, ∞) equals 1."],
        ["Correlation coefficient \\(r\\) always lies in the interval:", ["[0, 1]", "[-1, 1]", "(-∞, ∞)", "[0, ∞)"], 1, "-1 ≤ r ≤ 1."],
        ["If the two regression lines are perpendicular to each other, then the correlation coefficient \\(r\\) is:", ["1", "-1", "0", "0.5"], 2, "Perpendicular regression lines imply zero linear correlation."],
        ["Which numerical method has quadratic order of convergence for finding roots of \\(f(x) = 0\\)?", ["Bisection method", "Regula-Falsi method", "Newton-Raphson method", "Secant method"], 2, "Newton-Raphson converges quadratically (order 2)."],
        ["Simpson's 1/3 rule requires the number of sub-intervals \\(n\\) to be:", ["Any integer", "Even", "Odd", "A multiple of 3"], 1, "Simpson's 1/3 pairs subintervals into parabolas, requiring even n."],
        ["Simpson's 3/8 rule requires the number of sub-intervals \\(n\\) to be a multiple of:", ["2", "3", "4", "5"], 1, "Cubic interpolation over 3 subintervals requires n divisible by 3."],
        ["The fourth-order Runge-Kutta (RK4) method has local truncation error of order:", ["\\(O(h^2)\\)", "\\(O(h^3)\\)", "\\(O(h^4)\\)", "\\(O(h^5)\\)"], 3, "RK4 has local truncation error O(h^5) and global error O(h^4)."],
        ["In Bayes' theorem, \\(P(A_i | B)\\) represents the:", ["Prior probability", "Posterior probability", "Marginal probability", "Joint probability"], 1, "Posterior probability updated given event B."],
        ["The expectation \\(E[aX + b]\\) equals:", ["\\(aE[X]\\)", "\\(aE[X] + b\\)", "\\(a^2 E[X] + b\\)", "\\(E[X] + b\\)"], 1, "Linearity of mathematical expectation."],
        ["The variance \\(\\text{Var}(aX + b)\\) equals:", ["\\(a\\text{Var}(X)\\)", "\\(a^2\\text{Var}(X)\\)", "\\(a^2\\text{Var}(X) + b\\)", "\\(\\text{Var}(X)\\)"], 1, "Adding a constant b does not change variance; scaling by a scales variance by a²."],
        ["Which iterative method updates unknown values immediately using the latest computed components?", ["Jacobi method", "Gauss-Seidel method", "Gauss elimination", "LU decomposition"], 1, "Gauss-Seidel uses newly updated x_i immediately within the same iteration."],
        ["Lagrange's interpolation formula is used for:", ["Equal intervals only", "Unequal as well as equal intervals", "Numerical integration only", "Matrix inversion"], 1, "Lagrange polynomials work for arbitrarily spaced nodes."],
        ["For a standard normal variate \\(Z \\sim N(0, 1)\\), the mean and standard deviation are:", ["1 and 0", "0 and 1", "0 and 0", "1 and 1"], 1, "Mean μ = 0 and SD σ = 1."],
        ["The relation between forward difference operator \\(\\Delta\\) and shift operator \\(E\\) is:", ["\\(\\Delta = E + 1\\)", "\\(\\Delta = E - 1\\)", "\\(\\Delta = 1 - E\\)", "\\(\\Delta = E^2\\)"], 1, "Δf(x) = f(x+h) - f(x) = (E - 1)f(x)."],
        ["In a Chi-square goodness-of-fit test with \\(k\\) categories and no estimated parameters, degrees of freedom are:", ["k", "k - 1", "k - 2", "k + 1"], 1, "df = k - 1."],
        ["Which method converts a boundary value problem (BVP) into an initial value problem (IVP)?", ["Euler method", "Shooting method", "Trapezoidal rule", "Power method"], 1, "Shooting method guesses missing initial slopes to match far-field BCs."],
        ["The geometric mean of two regression coefficients \\(b_{yx}\\) and \\(b_{xy}\\) equals:", ["\\(r^2\\)", "\\(|r|\\) (with sign of coefficients)", "1", "0"], 1, "r² = b_{yx} · b_{xy}."]
      ];
      u5.forEach(x => list.push({ sec: "Probability, Statistics & Numerical Methods", q: x[0], opts: x[1], ans: x[2], exp: x[3] }));
      return list;
    }

    function buildPaper2CS_100() {
      const list = [];
      const cs1 = [
        ["What is the worst-case time complexity of QuickSort?", ["O(n log n)", "O(n^2)", "O(n)", "O(log n)"], 1, "Occurs when pivot selection repeatedly creates unbalanced partitions."],
        ["Which traversal of a Binary Search Tree (BST) visits nodes in ascending sorted order?", ["Preorder", "Inorder", "Postorder", "Level-order"], 1, "Inorder (Left-Root-Right) produces sorted keys."],
        ["Which data structure follows the Last-In-First-Out (LIFO) principle?", ["Queue", "Stack", "Priority Queue", "Linked List"], 1, "Stack pushes and pops from the top."],
        ["What is the time complexity of Binary Search on a sorted array of n elements?", ["O(n)", "O(log n)", "O(n log n)", "O(1)"], 1, "Halves the search space at every step."],
        ["Which algorithm finds the shortest paths from a single source in a graph with non-negative edge weights?", ["Kruskal's algorithm", "Dijkstra's algorithm", "Prim's algorithm", "Floyd-Warshall"], 1, "Dijkstra's greedy algorithm computes single-source shortest paths."],
        ["What is the maximum number of nodes in a binary tree of height h (root at height 0)?", ["2^h", "2^(h+1) - 1", "2^h - 1", "h^2"], 1, "Sum of 2^0 + 2^1 + ... + 2^h = 2^(h+1) - 1."],
        ["Which sorting algorithm has O(n log n) time complexity in best, average, and worst cases?", ["QuickSort", "Bubble Sort", "Merge Sort", "Insertion Sort"], 2, "Merge Sort guarantees O(n log n) across all cases."],
        ["A full binary tree with n internal nodes has how many leaf nodes?", ["n", "n + 1", "2n", "n - 1"], 1, "In any non-empty full binary tree, leaves = internal nodes + 1."],
        ["Which data structure is used to implement Breadth-First Search (BFS) of a graph?", ["Stack", "Queue", "Heap", "Hash Table"], 1, "BFS explores neighbors level-by-level using a FIFO queue."],
        ["What is the worst-case time complexity of inserting an element into an AVL tree of n nodes?", ["O(1)", "O(log n)", "O(n)", "O(n log n)"], 1, "AVL trees remain height-balanced at O(log n)."],
        ["Which algorithmic paradigm is used by Kruskal's and Prim's Minimum Spanning Tree algorithms?", ["Divide and Conquer", "Dynamic Programming", "Greedy Method", "Backtracking"], 2, "Both select minimum-weight safe edges greedily."],
        ["In a circular queue of size N implemented with an array, the condition for queue full is:", ["front == rear", "(rear + 1) % N == front", "rear == N - 1", "front == -1"], 1, "Standard circular wrap-around full condition."],
        ["Postfix expression of infix expression (A + B) * (C - D) is:", ["AB+CD-*", "*+AB-CD", "ABCD+-*", "AB+C*D-"], 0, "Operands precede operators: (AB+)(CD-)*."],
        ["Which hashing collision resolution technique stores colliding elements in a linked list at each bucket?", ["Linear Probing", "Quadratic Probing", "Separate Chaining", "Double Hashing"], 2, "Separate chaining maintains linked lists per hash slot."],
        ["The Bellman-Ford algorithm can detect:", ["Minimum spanning trees", "Negative weight cycles", "Topological ordering", "Articulation points"], 1, "Relaxing edges V times reveals negative-weight cycles."],
        ["What is the time complexity to build a binary heap of n elements from an unsorted array?", ["O(n log n)", "O(n)", "O(log n)", "O(n^2)"], 1, "Bottom-up heapify runs in linear O(n) time."],
        ["Which data structure is ideal for implementing recursion?", ["Queue", "Stack", "Graph", "Tree"], 1, "Call stack stores activation records."],
        ["Dynamic programming requires two key properties: optimal substructure and:", ["Greedy choice", "Overlapping subproblems", "Randomization", "Backtracking"], 1, "Memoization/tabulation avoids recomputing overlapping subproblems."],
        ["The number of edges in a complete undirected graph K_n with n vertices is:", ["n(n - 1)", "n(n - 1) / 2", "n^2", "2n - 1"], 1, "nC2 = n(n-1)/2."],
        ["Which string matching algorithm uses a prefix function (LPS array) to achieve O(n + m) time?", ["Naive search", "Knuth-Morris-Pratt (KMP)", "Rabin-Karp worst case", "Boyer-Moore worst case"], 1, "KMP avoids re-examining matched characters using the LPS table."]
      ];
      cs1.forEach(x => list.push({ sec: "Data Structures & Algorithms", q: x[0], opts: x[1], ans: x[2], exp: x[3] }));

      const cs2 = [
        ["Which of the following is NOT one of the four necessary Coffman conditions for deadlock?", ["Mutual Exclusion", "Hold and Wait", "Preemption", "Circular Wait"], 2, "No Preemption is required; Preemption prevents deadlock."],
        ["Belady's Anomaly occurs in which page replacement algorithm?", ["LRU", "Optimal", "FIFO", "LFU"], 2, "FIFO can suffer more page faults with more frames."],
        ["Which CPU scheduling algorithm can cause starvation of long processes?", ["FCFS", "Round Robin", "Shortest Job First (SJF)", "FIFO"], 2, "Continuous arrival of short jobs starves long jobs in SJF."],
        ["A semaphore whose integer value can range over an unrestricted domain is called a:", ["Binary semaphore", "Counting semaphore", "Mutex lock", "Spinlock"], 1, "Counting semaphores manage multiple identical resources."],
        ["Thrashing in virtual memory occurs when:", ["CPU utilization is 100%", "The system spends more time paging than executing instructions", "Disk cache is disabled", "Too few processes are in memory"], 1, "Excessive page faults collapse CPU throughput."],
        ["Which memory allocation strategy suffers from external fragmentation?", ["Paging", "Contiguous variable-size partitioning (Segmentation)", "Demand paging", "Virtual caching"], 1, "Variable-sized contiguous blocks leave unusable holes."],
        ["The Translation Lookaside Buffer (TLB) is a hardware cache used to speed up:", ["Disk I/O", "Virtual-to-physical address translation", "Context switching", "Interrupt handling"], 1, "TLB caches recent page table entries."],
        ["In Unix/Linux, which system call creates a new child process?", ["exec()", "fork()", "wait()", "exit()"], 1, "fork() duplicates the calling process."],
        ["Banker's Algorithm is used for:", ["Deadlock detection", "Deadlock avoidance", "Deadlock recovery", "Page replacement"], 1, "Checks whether granting a resource leaves the system in a safe state."],
        ["Which disk scheduling algorithm moves the head from one end to the other servicing requests, then immediately returns to the beginning without servicing on the return trip?", ["SCAN", "C-SCAN", "SSTF", "FCFS"], 1, "Circular SCAN (C-SCAN) provides uniform wait times."],
        ["Round Robin CPU scheduling is specifically designed for:", ["Batch systems", "Time-sharing systems", "Real-time embedded control", "Single-user DOS"], 1, "Time quantum ensures responsive time-sharing."],
        ["A process in the 'Ready' state is waiting for:", ["An I/O operation to complete", "CPU allocation by the scheduler", "User keyboard input", "Termination"], 1, "Ready processes reside in main memory awaiting CPU dispatch."],
        ["Internal fragmentation occurs in:", ["Segmentation", "Fixed-size partitioning / Paging", "Dynamic linking", "Spooling"], 1, "Unused space inside an allocated fixed-size page/block."],
        ["Which register holds the base physical address of the current process's page table?", ["Program Counter", "Page Table Base Register (PTBR)", "Instruction Register", "Stack Pointer"], 1, "PTBR points to the page table in memory."],
        ["The critical section problem requires Mutual Exclusion, Progress, and:", ["Deadlock", "Bounded Waiting", "Starvation", "Preemption"], 1, "Bounded waiting limits how many times others enter before a waiting process."],
        ["Which file allocation method supports direct (random) access efficiently without external fragmentation?", ["Contiguous allocation", "Linked allocation", "Indexed allocation", "Sequential tape"], 2, "Indexed allocation gathers all block pointers into an index block."],
        ["A zombie process in Unix is a process that:", ["Is currently running in kernel mode", "Has completed execution but still has an entry in the process table", "Is blocked on I/O", "Has lost its parent"], 1, "Awaits parent process calling wait() to read its exit status."],
        ["Dirty bit in a page table entry indicates that:", ["The page is corrupted", "The page has been modified since it was loaded into memory", "The page is locked", "The page is read-only"], 1, "Dirty pages must be written back to disk upon eviction."],
        ["Which RAID level uses block-level striping with distributed parity?", ["RAID 0", "RAID 1", "RAID 5", "RAID 10"], 2, "RAID 5 distributes parity across all drives."],
        ["Interrupt vector table stores:", ["Process IDs", "Starting addresses of Interrupt Service Routines (ISRs)", "File descriptors", "Virtual page numbers"], 1, "Maps interrupt numbers to ISR handler addresses."]
      ];
      cs2.forEach(x => list.push({ sec: "Operating Systems", q: x[0], opts: x[1], ans: x[2], exp: x[3] }));

      const cs3 = [
        ["A relation is in Boyce-Codd Normal Form (BCNF) if for every non-trivial FD X → Y:", ["Y is a prime attribute", "X is a superkey", "X is non-prime", "No transitive dependency exists"], 1, "Every determinant X must be a superkey in BCNF."],
        ["Which SQL command removes all rows from a table rapidly without logging individual row deletions?", ["DELETE", "TRUNCATE", "DROP", "REMOVE"], 1, "TRUNCATE deallocates table data pages."],
        ["The ACID properties of a database transaction stand for:", ["Atomicity, Consistency, Isolation, Durability", "Accuracy, Concurrency, Integrity, Durability", "Atomicity, Concurrency, Isolation, Dependency", "Availability, Consistency, Isolation, Durability"], 0, "Standard transaction guarantees."],
        ["Second Normal Form (2NF) eliminates:", ["Multivalued dependencies", "Partial functional dependencies on a composite primary key", "Transitive dependencies", "Join dependencies"], 1, "Non-prime attributes must depend on the whole candidate key."],
        ["Third Normal Form (3NF) eliminates:", ["Partial dependencies", "Transitive dependencies of non-prime attributes on candidate keys", "Candidate keys", "Foreign keys"], 1, "No non-prime attribute transitively dependent on a key."],
        ["Which SQL clause is used to filter grouped rows after aggregation?", ["WHERE", "HAVING", "ORDER BY", "GROUP BY"], 1, "HAVING filters aggregate groups; WHERE filters individual rows."],
        ["A foreign key in a relational table enforces:", ["Entity integrity", "Referential integrity", "Domain integrity", "User-defined integrity"], 1, "Ensures foreign key values match existing primary key values."],
        ["Which relational algebra operation selects specific columns from a relation?", ["Selection (σ)", "Projection (π)", "Cartesian Product (×)", "Union (∪)"], 1, "Projection (π) extracts specified attributes."],
        ["In ER modeling, a double rectangle represents a:", ["Strong entity", "Weak entity", "Associative entity", "Derived attribute"], 1, "Weak entities depend on an identifying owner entity."],
        ["Two-Phase Locking (2PL) protocol guarantees:", ["Deadlock freedom", "Conflict serializability", "Starvation freedom", "Cascadeless rollback"], 1, "Growing and shrinking lock phases ensure conflict serializability."],
        ["Which index structure is most widely used in relational DBMS for range queries?", ["Hash index", "B+ Tree index", "Bitmap index", "Heap file"], 1, "B+ trees keep all data pointers in linked leaf nodes."],
        ["Which SQL operator returns rows present in the first query result but not in the second?", ["UNION", "INTERSECT", "EXCEPT / MINUS", "JOIN"], 2, "Set difference operator."],
        ["If R(A, B, C, D) has FDs {A → B, B → C, C → D}, the candidate key of R is:", ["A", "AB", "BC", "ABCD"], 0, "Closure A+ = {A, B, C, D} covers all attributes."],
        ["Lossless-join decomposition of R into R1 and R2 is guaranteed if:", ["R1 ∩ R2 = ∅", "(R1 ∩ R2) → R1 or (R1 ∩ R2) → R2", "R1 ∪ R2 = R only", "R1 and R2 have equal size"], 1, "Common attributes must form a superkey for at least one decomposed relation."],
        ["Which isolation level prevents dirty reads, non-repeatable reads, and phantom reads?", ["Read Uncommitted", "Read Committed", "Repeatable Read", "Serializable"], 3, "Serializable is the highest SQL isolation level."],
        ["In SQL, COUNT(*) counts:", ["Only non-null values in the first column", "All rows including rows with NULL values", "Distinct values only", "Numeric columns only"], 1, "COUNT(*) counts every row in the table."],
        ["A superkey for which no proper subset is a superkey is called a:", ["Foreign key", "Candidate key", "Secondary key", "Surrogate key"], 1, "Minimal superkey = Candidate key."],
        ["Which NoSQL database category stores data as JSON/BSON documents (e.g., MongoDB)?", ["Key-Value store", "Document store", "Column-family store", "Graph database"], 1, "MongoDB is a document-oriented NoSQL database."],
        ["Functional dependency X → Y is trivial if:", ["X ∩ Y = ∅", "Y ⊆ X", "X ⊆ Y", "X is a key"], 1, "If Y is a subset of X, X → Y always holds trivially."],
        ["Which command revokes previously granted privileges from a database user?", ["DENY", "REVOKE", "DROP USER", "ROLLBACK"], 1, "REVOKE removes DCL permissions."]
      ];
      cs3.forEach(x => list.push({ sec: "DBMS & SQL", q: x[0], opts: x[1], ans: x[2], exp: x[3] }));

      const cs4 = [
        ["Which layer of the OSI model handles logical IP addressing and packet routing?", ["Data Link Layer", "Network Layer", "Transport Layer", "Session Layer"], 1, "Layer 3 (Network Layer)."],
        ["What is the default port number for HTTPS?", ["21", "25", "80", "443"], 3, "HTTPS runs over port 443."],
        ["Which protocol translates domain names (e.g., www.karnataka.gov.in) into IP addresses?", ["DHCP", "ARP", "DNS", "ICMP"], 2, "Domain Name System (DNS)."],
        ["What is the length of an IPv6 address?", ["32 bits", "64 bits", "128 bits", "256 bits"], 2, "IPv6 uses 128-bit hexadecimal addresses."],
        ["Which transport layer protocol is connection-oriented and guarantees reliable ordered delivery?", ["UDP", "TCP", "IP", "ICMP"], 1, "Transmission Control Protocol (TCP)."],
        ["ARP (Address Resolution Protocol) maps:", ["MAC address to IP address", "IP address to MAC address", "Domain name to IP", "Port number to IP"], 1, "Resolves 32-bit IPv4 address to 48-bit physical MAC address."],
        ["Which network device operates at Layer 2 (Data Link Layer) and forwards frames using MAC addresses?", ["Hub", "Repeater", "Switch", "Router"], 2, "Switches learn and forward based on MAC address tables."],
        ["In a Class C IPv4 address, the default subnet mask is:", ["255.0.0.0", "255.255.0.0", "255.255.255.0", "255.255.255.255"], 2, "/24 mask: 255.255.255.0."],
        ["CSMA/CD is used as the media access control method in:", ["Wi-Fi (IEEE 802.11)", "Traditional Wired Ethernet (IEEE 802.3)", "Bluetooth", "Token Ring"], 1, "Wired Ethernet uses CSMA/CD; Wi-Fi uses CSMA/CA."],
        ["Which protocol dynamically assigns IP addresses to hosts on a network?", ["DNS", "DHCP", "SNMP", "FTP"], 1, "Dynamic Host Configuration Protocol (DHCP)."],
        ["TCP uses which mechanism to establish a reliable connection?", ["Two-way handshake", "Three-way handshake (SYN, SYN-ACK, ACK)", "Four-way handshake", "Token passing"], 1, "SYN -> SYN-ACK -> ACK."],
        ["The ping utility uses which protocol to test host reachability?", ["IGMP", "ICMP", "ARP", "RARP"], 1, "ICMP Echo Request and Echo Reply."],
        ["CRC (Cyclic Redundancy Check) is used at the Data Link Layer for:", ["Encryption", "Error detection", "Routing", "Flow control"], 1, "CRC detects burst errors in transmitted frames."],
        ["Which routing algorithm is used by OSPF (Open Shortest Path First)?", ["Distance Vector", "Link State (Dijkstra)", "Path Vector", "Flooding"], 1, "OSPF is a Link-State interior gateway protocol."],
        ["What is the maximum payload size of a standard Ethernet frame?", ["512 bytes", "1024 bytes", "1500 bytes", "4096 bytes"], 2, "Standard Ethernet MTU is 1500 bytes."],
        ["Which layer of the OSI model handles data encryption, compression, and translation?", ["Application Layer", "Presentation Layer", "Session Layer", "Transport Layer"], 1, "Layer 6 (Presentation Layer)."],
        ["In CIDR notation, how many usable host addresses exist in a /26 subnet?", ["30", "62", "64", "126"], 1, "2^(32-26) - 2 = 2^6 - 2 = 62 usable hosts."],
        ["BGP (Border Gateway Protocol) is primarily used for:", ["Intra-LAN switching", "Inter-Autonomous System routing on the Internet", "Wireless authentication", "Email retrieval"], 1, "BGP is the core inter-domain routing protocol of the Internet."],
        ["Stop-and-Wait ARQ has a sender window size of:", ["1", "2", "N", "2^m - 1"], 0, "Sends 1 frame and waits for ACK before sending next."],
        ["Which port number is used by SSH (Secure Shell)?", ["21", "22", "23", "25"], 1, "SSH uses TCP port 22 (Telnet uses 23, FTP uses 21)."]
      ];
      cs4.forEach(x => list.push({ sec: "Computer Networks", q: x[0], opts: x[1], ans: x[2], exp: x[3] }));

      const cs5 = [
        ["How many 2-to-1 multiplexers are required to build an 8-to-1 multiplexer?", ["4", "6", "7", "8"], 2, "n - 1 = 8 - 1 = 7."],
        ["Which logic gates are called 'Universal Gates'?", ["AND and OR", "NAND and NOR", "XOR and XNOR", "NOT and BUFFER"], 1, "Any Boolean function can be built using only NAND or only NOR gates."],
        ["What is the 2's complement representation of -6 in 4-bit binary?", ["0110", "1001", "1010", "1110"], 2, "+6 = 0110 -> 1's comp = 1001 -> +1 = 1010."],
        ["A JK flip-flop toggles its output state when:", ["J = 0, K = 0", "J = 0, K = 1", "J = 1, K = 0", "J = 1, K = 1"], 3, "J=1, K=1 toggles Q_next = Q'."],
        ["How many flip-flops are required to construct a Mod-16 counter?", ["2", "3", "4", "8"], 2, "2^4 = 16 states require 4 flip-flops."],
        ["By De Morgan's theorem, (A + B)' is equivalent to:", ["A' + B'", "A' · B'", "A · B", "(A · B)'"], 1, "Complement of OR equals AND of complements."],
        ["Which addressing mode specifies the operand value directly inside the instruction?", ["Direct addressing", "Indirect addressing", "Immediate addressing", "Indexed addressing"], 2, "Immediate mode embeds the constant directly in the instruction."],
        ["Cache memory operates on the principle of:", ["Virtualization", "Locality of reference (temporal and spatial)", "Spooling", "Pipelining"], 1, "Exploits spatial and temporal locality."],
        ["In C programming, what is the size of a pointer variable on a 64-bit architecture?", ["2 bytes", "4 bytes", "8 bytes", "16 bytes"], 2, "64-bit memory addresses occupy 8 bytes."],
        ["Which OOP feature allows a subclass to provide a specific implementation of a method defined in its superclass?", ["Encapsulation", "Method Overriding (Runtime Polymorphism)", "Abstraction", "Operator Overloading"], 1, "Runtime polymorphism via method overriding."],
        ["In Python, which data type is immutable?", ["list", "dict", "set", "tuple"], 3, "Tuples cannot be modified after creation."],
        ["What is the output of 5 & 3 (bitwise AND) in C/Java/Python?", ["0", "1", "3", "7"], 1, "0101 & 0011 = 0001 = 1."],
        ["A 4-variable Karnaugh Map (K-map) contains how many cells?", ["8", "12", "16", "32"], 2, "2^4 = 16 cells."],
        ["Which circuit adds three single-bit binary numbers (A, B, and Carry-in)?", ["Half Adder", "Full Adder", "Decoder", "Encoder"], 1, "Full adder sums 3 bits and produces Sum and Carry-out."],
        ["DMA (Direct Memory Access) allows peripherals to transfer data to/from RAM without:", ["Using the system bus", "Continuous CPU intervention", "Memory addresses", "Power supply"], 1, "DMA controller transfers blocks directly bypassing CPU registers."],
        ["Which stage of an instruction pipeline decodes the opcode and fetches register operands?", ["IF (Instruction Fetch)", "ID (Instruction Decode)", "EX (Execute)", "WB (Write Back)"], 1, "ID stage decodes instructions."],
        ["In Java, which keyword prevents a class from being inherited?", ["static", "final", "abstract", "private"], 1, "A final class cannot be subclassed."],
        ["What is the hexadecimal equivalent of binary 11011010?", ["CA", "DA", "DB", "EA"], 1, "1101 = D (13), 1010 = A (10) -> DA."],
        ["Which logic gate outputs 1 only when its two inputs are different?", ["AND", "OR", "XOR", "XNOR"], 2, "Exclusive-OR outputs 1 for unequal inputs."],
        ["What does 'ALU' stand for in computer architecture?", ["Advanced Logic Unit", "Arithmetic Logic Unit", "Array Logic Unit", "Analog Logic Unit"], 1, "Arithmetic Logic Unit."]
      ];
      cs5.forEach(x => list.push({ sec: "Digital Logic, Architecture & Programming", q: x[0], opts: x[1], ans: x[2], exp: x[3] }));
      return list;
    }

    const PAPER_CONFIG = {
      P1: {
        title: "Paper-1: General Studies (100 Marks / 100 MCQs)",
        durationMin: 120,
        sections: [
          "General Knowledge & Current Affairs",
          "General English",
          "General Kannada",
          "Computer Knowledge",
          "Mental Ability & Aptitude"
        ],
        builder: buildPaper1_100
      },
      P2_MATH: {
        title: "Paper-2: Mathematics Specific Paper (100 Marks / 100 MCQs)",
        durationMin: 120,
        sections: [
          "Linear Algebra & Matrices",
          "Calculus & Real Analysis",
          "Ordinary & Partial Differential Equations",
          "Complex Analysis",
          "Probability, Statistics & Numerical Methods"
        ],
        builder: buildPaper2Math_100
      },
      P2_CS: {
        title: "Paper-2: Computer Science Specific Paper (100 Marks / 100 MCQs)",
        durationMin: 120,
        sections: [
          "Data Structures & Algorithms",
          "Operating Systems",
          "DBMS & SQL",
          "Computer Networks",
          "Digital Logic, Architecture & Programming"
        ],
        builder: buildPaper2CS_100
      }
    };

    let activePaperKey = "P1";
    let banks = {
      P1: buildPaper1_100(),
      P2_MATH: buildPaper2Math_100(),
      P2_CS: buildPaper2CS_100()
    };

    let editIndex = -1;
    let currentIdx = 0;
    let userAnswers = {};
    let markedReview = {};
    let secondsLeft = 120 * 60;
    let timerInterval = null;

    function getActiveQuestions() { return banks[activePaperKey]; }

    function updateCounters() {
      const qs = getActiveQuestions();
      document.getElementById("tabCountBadge").textContent = qs.length;
      document.getElementById("bankCount").textContent = qs.length;
    }

    function safeRenderMath() {
      try {
        if (typeof renderMathInElement === "function") {
          renderMathInElement(document.body, {
            delimiters: [
              { left: "$$", right: "$$", display: true },
              { left: "\\(", right: "\\)", display: false }
            ],
            throwOnError: false
          });
        }
      } catch (e) {}
    }

    // =========================================================================
    // MULTI-SOURCE EXTRACTORS (PDF, YOUTUBE, WEBSITE, NOTES -> 100 MCQS)
    // =========================================================================
    async function handleFileUpload(event) {
      const file = event.target.files[0];
      if (!file) return;
      const status = document.getElementById("extractStatus");
      status.textContent = `Reading "${file.name}"...`;

      if (file.name.toLowerCase().endsWith(".txt")) {
        const text = await file.text();
        appendCorpus(text);
        status.textContent = `✅ Loaded text from ${file.name}. Click "Build Full 100-Mark Test" below.`;
        return;
      }

      try {
        const arrayBuffer = await file.arrayBuffer();
        const pdf = await pdfjsLib.getDocument({ data: arrayBuffer }).promise;
        let fullText = "";
        for (let p = 1; p <= pdf.numPages; p++) {
          const page = await pdf.getPage(p);
          const content = await page.getTextContent();
          fullText += content.items.map(i => i.str).join(" ") + "\n\n";
        }
        appendCorpus(fullText);
        status.textContent = `✅ Extracted ${pdf.numPages} page(s) from "${file.name}". Ready to convert into 100 MCQs!`;
      } catch (err) {
        status.textContent = "⚠ Could not parse PDF binary directly. Paste the PDF text into the box on the right.";
      }
    }

    async function fetchYouTubeMeta() {
      const url = document.getElementById("ytUrlInput").value.trim();
      const box = document.getElementById("ytMetaBox");
      if (!url) return;
      box.textContent = "Fetching YouTube video metadata...";
      try {
        const res = await fetch("https://noembed.com/embed?url=" + encodeURIComponent(url));
        const data = await res.json();
        if (data && data.title) {
          box.innerHTML = `✔ Video Found: <strong>${data.title}</strong> (${data.author_name || "YouTube"})`;
          appendCorpus(`[YouTube Video Topic]: ${data.title} by ${data.author_name || "Educator"}\n`);
        } else {
          throw new Error("No metadata");
        }
      } catch (e) {
        box.textContent = "⚠ Video link recorded. Paste the video transcript or description into the Extracted Corpus box on the right.";
        appendCorpus(`[YouTube Reference]: ${url}\n`);
      }
    }

    async function fetchWebsiteText() {
      const url = document.getElementById("webUrlInput").value.trim();
      const status = document.getElementById("extractStatus");
      if (!url) return;
      status.textContent = "Fetching website text...";
      try {
        const readerUrl = "https://r.jina.ai/" + url;
        const res = await fetch(readerUrl);
        if (!res.ok) throw new Error("Fetch blocked");
        const txt = await res.text();
        appendCorpus(txt.slice(0, 18000));
        status.textContent = "✅ Extracted text from website! Click 'Build Full 100-Mark Test' to generate 100 MCQs.";
      } catch (e) {
        status.textContent = "⚠ Website blocked cross-origin fetch; copy-paste the article text into the box on the right.";
      }
    }

    function appendCorpus(txt) {
      const box = document.getElementById("combinedCorpusBox");
      box.value = (box.value ? box.value + "\n\n" : "") + txt.trim();
    }

    async function generate100FromCorpus(replaceAll) {
      const raw = document.getElementById("combinedCorpusBox").value.trim();
      const status = document.getElementById("extractStatus");
      const apiKey = document.getElementById("geminiKeyInput").value.trim();
      const defaultSec = PAPER_CONFIG[activePaperKey].sections[0];

      if (!raw) {
        status.textContent = "⚠ Please upload a PDF, fetch a URL/YouTube video, or paste notes first.";
        return;
      }

      status.textContent = "Extracting & framing 100-Mark MCQ set...";

      // 1. First check if raw text already contains numbered MCQs
      const blocks = raw.split(/\n(?=\d+[\.\)]\s)/);
      const parsed = [];
      blocks.forEach(block => {
        const lines = block.split("\n").map(l => l.trim()).filter(Boolean);
        if (lines.length < 5) return;
        const qLine = lines[0].replace(/^\d+[\.\)]\s*/, "");
        const optLines = lines.filter(l => /^[\(\[]?[A-Da-d][\)\.\]]\s*/.test(l));
        if (optLines.length >= 4) {
          const opts = optLines.slice(0, 4).map(o => o.replace(/^[\(\[]?[A-Da-d][\)\.\]]\s*/, ""));
          const ansLine = lines.find(l => /^(Ans|Answer|Key)\s*[:\-]/i.test(l));
          let ansIdx = 0;
          if (ansLine) {
            const m = ansLine.match(/([A-Da-d])/i);
            if (m) ansIdx = "ABCD".indexOf(m[1].toUpperCase());
          }
          parsed.push({ sec: defaultSec, q: qLine, opts, ans: Math.max(0, ansIdx), exp: "Extracted from uploaded source." });
        }
      });

      // 2. If Gemini API Key is provided and we have study notes/transcript, synthesize additional MCQs
      if (apiKey && parsed.length < 100) {
        try {
          const prompt = `Extract and frame 25 high-yield KREIS 2026 exam MCQs in strict JSON array format [{"sec":"${defaultSec}","q":"...","opts":["...","...","...","..."],"ans":0,"exp":"..."}] from this source material:\n\n${raw.slice(0, 12000)}`;
          const res = await fetch("https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key=" + encodeURIComponent(apiKey), {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ contents: [{ parts: [{ text: prompt }] }] })
          });
          const data = await res.json();
          const txt = data?.candidates?.[0]?.content?.parts?.[0]?.text || "";
          const jsonMatch = txt.match(/\[[\s\S]*\]/);
          if (jsonMatch) {
            const aiItems = JSON.parse(jsonMatch[0]);
            aiItems.forEach(it => {
              if (it.q && Array.isArray(it.opts) && it.opts.length === 4) {
                parsed.push({ sec: it.sec || defaultSec, q: it.q, opts: it.opts, ans: Number(it.ans) || 0, exp: it.exp || "AI-extracted from source." });
              }
            });
          }
        } catch (e) {}
      }

      // 3. Offline factual sentence-to-MCQ converter if plain prose notes/transcript were pasted
      if (parsed.length === 0) {
        const sentences = raw.split(/[\.\?\n]+/).map(s => s.trim()).filter(s => s.length > 35 && s.length < 220);
        sentences.slice(0, 40).forEach((sent, idx) => {
          const words = sent.split(/\s+/).filter(w => w.length > 5 && /^[A-Za-z]+$/.test(w));
          const target = words[words.length - 1] || "Concept";
          const blanked = sent.replace(new RegExp("\\b" + target + "\\b"), "_______");
          parsed.push({
            sec: defaultSec,
            q: `[Source Note Q${idx + 1}] Complete the statement: "${blanked}"`,
            opts: [target, "None of the above", "All of the above", "Not applicable"],
            ans: 0,
            exp: `Directly extracted from your uploaded notes/transcript: "${sent}"`
          });
        });
      }

      // 4. Pad remaining slots up to 100 MCQs using the active KREIS 2026 syllabus bank so total = 100 Marks
      const syllabusPool = PAPER_CONFIG[activePaperKey].builder();
      let poolIdx = 0;
      const finalBank = replaceAll ? [...parsed] : [...banks[activePaperKey], ...parsed];
      while (finalBank.length < 100) {
        finalBank.push(syllabusPool[poolIdx % syllabusPool.length]);
        poolIdx++;
      }

      banks[activePaperKey] = finalBank.slice(0, 100);
      currentIdx = 0;
      userAnswers = {};
      markedReview = {};
      updateCounters();
      renderBankList();
      startExamMode();
      status.textContent = `✅ Ready! Built a complete 100-Mark (100-MCQ) test (${parsed.length} extracted from your sources + syllabus coverage). Switch to Tab 2 to attempt!`;
    }

    function selectPaper(key) {
      activePaperKey = key;
      editIndex = -1;
      currentIdx = 0;
      userAnswers = {};
      markedReview = {};
      secondsLeft = PAPER_CONFIG[key].durationMin * 60;

      document.querySelectorAll(".paper-pill").forEach(p => p.classList.remove("active"));
      if (key === "P1") document.getElementById("pillP1").classList.add("active");
      if (key === "P2_MATH") document.getElementById("pillP2M").classList.add("active");
      if (key === "P2_CS") document.getElementById("pillP2CS").classList.add("active");

      document.getElementById("activePaperSubtitle").textContent = `Active Paper: ${PAPER_CONFIG[key].title}`;
      document.getElementById("activePaperTag").textContent = PAPER_CONFIG[key].title.split(":")[0];

      populateSectionDropdowns();
      clearForm();
      updateCounters();
      startExamMode();
      renderBankList();
      renderPrintablePaper();
    }

    function populateSectionDropdowns() {
      const secs = PAPER_CONFIG[activePaperKey].sections;
      document.getElementById("qSection").innerHTML = secs.map(s => `<option value="${s}">${s}</option>`).join("");
      document.getElementById("filterSection").innerHTML =
        `<option value="ALL">All Units (100 MCQs)</option>` + secs.map(s => `<option value="${s}">${s}</option>`).join("");
    }

    function switchTab(id, btn) {
      document.querySelectorAll(".panel").forEach(p => p.classList.remove("active"));
      document.querySelectorAll(".tab-btn").forEach(b => b.classList.remove("active"));
      document.getElementById("tab-" + id).classList.add("active");
      if (btn) btn.classList.add("active");

      if (id === "frame") renderBankList();
      if (id === "exam") startExamMode();
      if (id === "print") renderPrintablePaper();
      safeRenderMath();
    }

    function saveQuestion() {
      const qs = getActiveQuestions();
      const sec = document.getElementById("qSection").value;
      const q = document.getElementById("qText").value.trim();
      const opts = [
        document.getElementById("optA").value.trim(),
        document.getElementById("optB").value.trim(),
        document.getElementById("optC").value.trim(),
        document.getElementById("optD").value.trim()
      ];
      const ans = parseInt(document.getElementById("qCorrect").value, 10);
      const exp = document.getElementById("qExp").value.trim() || "Verified Answer Key.";

      if (!q || opts.some(o => !o)) {
        alert("Please enter the question and all four options (A, B, C, D).");
        return;
      }

      const item = { sec, q, opts, ans, exp };
      if (editIndex >= 0) {
        qs[editIndex] = item;
        editIndex = -1;
        document.getElementById("formHeading").textContent = "Edit or Add MCQ (1 Mark)";
      } else {
        qs.push(item);
      }

      clearForm();
      updateCounters();
      renderBankList();
    }

    function clearForm() {
      editIndex = -1;
      document.getElementById("formHeading").textContent = "Edit or Add MCQ (1 Mark)";
      document.getElementById("qText").value = "";
      document.getElementById("optA").value = "";
      document.getElementById("optB").value = "";
      document.getElementById("optC").value = "";
      document.getElementById("optD").value = "";
      document.getElementById("qExp").value = "";
    }

    function editQuestion(idx) {
      const item = getActiveQuestions()[idx];
      editIndex = idx;
      document.getElementById("formHeading").textContent = `Editing Q#${idx + 1}`;
      document.getElementById("qSection").value = item.sec;
      document.getElementById("qText").value = item.q;
      document.getElementById("optA").value = item.opts[0];
      document.getElementById("optB").value = item.opts[1];
      document.getElementById("optC").value = item.opts[2];
      document.getElementById("optD").value = item.opts[3];
      document.getElementById("qCorrect").value = item.ans.toString();
      document.getElementById("qExp").value = item.exp || "";
    }

    function deleteQuestion(idx) {
      getActiveQuestions().splice(idx, 1);
      updateCounters();
      renderBankList();
    }

    function renderBankList() {
      updateCounters();
      const qs = getActiveQuestions();
      const filter = document.getElementById("filterSection").value;
      const box = document.getElementById("questionBankList");
      const letters = ["A", "B", "C", "D"];

      box.innerHTML = qs.map((item, idx) => {
        if (filter !== "ALL" && item.sec !== filter) return "";
        return `
          <div class="q-list-item">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:0.3rem;">
              <span><strong>Q${idx + 1}.</strong> <span class="sec-tag">${item.sec}</span></span>
              <div>
                <button class="btn btn-secondary" style="padding:0.2rem 0.5rem; font-size:0.75rem;" onclick="editQuestion(${idx})">Edit</button>
                <button class="btn btn-danger" style="padding:0.2rem 0.5rem; font-size:0.75rem;" onclick="deleteQuestion(${idx})">Del</button>
              </div>
            </div>
            <div style="font-size:0.88rem; margin-bottom:0.3rem;">${item.q}</div>
            <div style="font-size:0.8rem; color:#166534; font-weight:600;">✔ Ans: (${letters[item.ans]}) ${item.opts[item.ans]}</div>
          </div>
        `;
      }).join("");
      safeRenderMath();
    }

    function startExamMode() {
      const qs = getActiveQuestions();
      if (!qs.length) return;
      if (currentIdx >= qs.length) currentIdx = 0;
      renderExamQuestion();
      renderPalette();
      if (!timerInterval) {
        timerInterval = setInterval(() => {
          if (secondsLeft > 0) {
            secondsLeft--;
            const m = String(Math.floor(secondsLeft / 60)).padStart(2, "0");
            const s = String(secondsLeft % 60).padStart(2, "0");
            document.getElementById("timerDisplay").textContent = `⏱ ${m}:${s}`;
          }
        }, 1000);
      }
    }

    function renderExamQuestion() {
      const qs = getActiveQuestions();
      const item = qs[currentIdx];
      const letters = ["A", "B", "C", "D"];
      document.getElementById("curQNum").textContent = currentIdx + 1;
      document.getElementById("totQNum").textContent = qs.length;
      document.getElementById("curQSec").textContent = item.sec;
      document.getElementById("examQuestionBox").innerHTML = `Q${currentIdx + 1}. ${item.q}`;

      document.getElementById("examOptionsBox").innerHTML = item.opts.map((opt, idx) => {
        const sel = userAnswers[currentIdx] === idx ? "selected" : "";
        return `
          <div class="opt-card ${sel}" onclick="selectOption(${idx})">
            <strong>(${letters[idx]})</strong> <span>${opt}</span>
          </div>
        `;
      }).join("");
      safeRenderMath();
    }

    function selectOption(optIdx) {
      userAnswers[currentIdx] = optIdx;
      renderExamQuestion();
      renderPalette();
    }

    function clearResponse() {
      delete userAnswers[currentIdx];
      renderExamQuestion();
      renderPalette();
    }

    function toggleReview() {
      markedReview[currentIdx] = !markedReview[currentIdx];
      renderPalette();
    }

    function navQuestion(delta) {
      const qs = getActiveQuestions();
      const next = currentIdx + delta;
      if (next >= 0 && next < qs.length) {
        currentIdx = next;
        renderExamQuestion();
        renderPalette();
      }
    }

    function renderPalette() {
      const qs = getActiveQuestions();
      document.getElementById("paletteGrid").innerHTML = qs.map((_, idx) => {
        let cls = "pal-btn";
        if (markedReview[idx]) cls += " review";
        else if (userAnswers[idx] !== undefined) cls += " answered";
        if (idx === currentIdx) cls += " current";
        return `<button class="${cls}" onclick="jumpTo(${idx})">${idx + 1}</button>`;
      }).join("");
    }

    function jumpTo(idx) {
      currentIdx = idx;
      renderExamQuestion();
      renderPalette();
    }

    function submitExam() {
      const qs = getActiveQuestions();
      const negEnabled = document.getElementById("negMarkingChk").checked;
      let correct = 0, wrong = 0, unattempted = 0;
      const letters = ["A", "B", "C", "D"];

      const reviewHtml = qs.map((item, idx) => {
        const u = userAnswers[idx];
        let statusTag = "";
        if (u === undefined) {
          unattempted++;
          statusTag = `<span style="color:#64748b; font-weight:700;">⚪ Unattempted</span>`;
        } else if (u === item.ans) {
          correct++;
          statusTag = `<span style="color:#15803d; font-weight:700;">✔ Correct (+1.00)</span>`;
        } else {
          wrong++;
          statusTag = `<span style="color:#b91c1c; font-weight:700;">✖ Wrong (${negEnabled ? "-0.25" : "0.00"})</span>`;
        }

        return `
          <div class="q-list-item">
            <div style="display:flex; justify-content:space-between; margin-bottom:0.25rem;">
              <span><strong>Q${idx + 1}.</strong> <span class="sec-tag">${item.sec}</span></span>
              ${statusTag}
            </div>
            <div style="font-weight:600; margin-bottom:0.3rem;">${item.q}</div>
            <div style="font-size:0.84rem;">
              Your Answer: <strong>${u !== undefined ? `(${letters[u]}) ${item.opts[u]}` : "None"}</strong> &nbsp;|&nbsp;
              Correct Key: <strong style="color:#15803d;">(${letters[item.ans]}) ${item.opts[item.ans]}</strong>
            </div>
            <div style="font-size:0.8rem; color:#475569; margin-top:0.25rem;">💡 ${item.exp}</div>
          </div>
        `;
      }).join("");

      const netScore = correct * 1.0 - (negEnabled ? wrong * 0.25 : 0);
      document.getElementById("scoreSummaryBox").innerHTML = `
        <div style="display:grid; grid-template-columns:repeat(4, 1fr); gap:0.8rem; text-align:center;">
          <div style="background:#eff6ff; padding:0.8rem; border-radius:8px; border:1px solid #bfdbfe;">
            <div style="font-size:0.8rem; color:#1e40af;">NET SCORE</div>
            <div style="font-size:1.45rem; font-weight:800; color:#1e3a8a;">${netScore.toFixed(2)} / ${qs.length}</div>
          </div>
          <div style="background:#dcfce7; padding:0.8rem; border-radius:8px;">
            <div style="font-size:0.8rem; color:#166534;">CORRECT</div>
            <div style="font-size:1.45rem; font-weight:800; color:#15803d;">${correct}</div>
          </div>
          <div style="background:#fee2e2; padding:0.8rem; border-radius:8px;">
            <div style="font-size:0.8rem; color:#991b1b;">WRONG</div>
            <div style="font-size:1.45rem; font-weight:800; color:#b91c1c;">${wrong}</div>
          </div>
          <div style="background:#f1f5f9; padding:0.8rem; border-radius:8px;">
            <div style="font-size:0.8rem; color:#475569;">UNATTEMPTED</div>
            <div style="font-size:1.45rem; font-weight:800; color:#334155;">${unattempted}</div>
          </div>
        </div>
      `;
      document.getElementById("detailedReviewList").innerHTML = reviewHtml;
      switchTab("review", document.querySelector('[data-tab=review]'));
    }

    function renderPrintablePaper() {
      const qs = getActiveQuestions();
      const letters = ["A", "B", "C", "D"];
      let qHtml = `<h2 style="text-align:center; margin-bottom:0.2rem;">KREIS RECRUITMENT 2026 — ${PAPER_CONFIG[activePaperKey].title.toUpperCase()}</h2>
        <p style="text-align:center; margin-top:0; color:#475569;">Total Questions: ${qs.length} | Maximum Marks: ${qs.length} | Duration: ${PAPER_CONFIG[activePaperKey].durationMin} Minutes</p><hr>`;

      qHtml += qs.map((item, idx) => `
        <div style="margin-bottom:0.85rem; page-break-inside:avoid;">
          <div><strong>Q${idx + 1}.</strong> ${item.q} <span style="font-size:0.78rem; color:#64748b;">[${item.sec}]</span></div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:0.25rem; margin-top:0.2rem; font-size:0.9rem;">
            <div>(A) ${item.opts[0]}</div>
            <div>(B) ${item.opts[1]}</div>
            <div>(C) ${item.opts[2]}</div>
            <div>(D) ${item.opts[3]}</div>
          </div>
        </div>
      `).join("");

      qHtml += `<hr><h3>OFFICIAL ANSWER KEY (100 MARKS)</h3><div style="display:grid; grid-template-columns:repeat(5, 1fr); gap:0.35rem; font-size:0.85rem;">` +
        qs.map((item, idx) => `<div><strong>Q${idx + 1}:</strong> ${letters[item.ans]}</div>`).join("") +
        `</div>`;

      document.getElementById("printableSheet").innerHTML = qHtml;
      safeRenderMath();
    }

    function downloadJSON() {
      const blob = new Blob([JSON.stringify(getActiveQuestions(), null, 2)], { type: "application/json" });
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = `kreis_2026_${activePaperKey.toLowerCase()}_100_mcqs.json`;
      a.click();
    }

    function resetActivePaper() {
      banks[activePaperKey] = PAPER_CONFIG[activePaperKey].builder();
      updateCounters();
      renderBankList();
      startExamMode();
    }

    window.addEventListener("load", () => {
      selectPaper("P1");
    });
  </script>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("✅ Multi-Source (PDF, YouTube, Website, Notes) KREIS 2026 100-Mark Studio saved to 'index.html'!")
escaped_html = html.escape(html_content)
display(HTML(f'<iframe srcdoc="{escaped_html}" width="100%" height="920px" style="border:1px solid #cbd5e1; border-radius:10px;"></iframe>'))
