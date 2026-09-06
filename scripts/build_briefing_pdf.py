"""The presentation briefing -- the short one, for the day before.

The 61-page document is a reference: it exists so that any claim can be
checked, and so a judge who digs finds depth rather than a wall. Nobody reads
it the night before a PPT round.

This is the other artifact: everything a team has to have IN THEIR HEAD,
sized so all of them can actually read it twice. Same measured numbers, same
build-time interpolation -- shorter, and written to be memorised rather than
consulted.

  python scripts/build_briefing_pdf.py
"""
from __future__ import annotations

import sys
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from scripts.build_documentation_pdf import (  # noqa: E402
    ACCENT, FRAME, MARGIN_B, MARGIN_L, MARGIN_R, MARGIN_T, MUTED, PAGE, RULE,
    measured,
)

OUT = ROOT / "IP-SAKTI-Sahayak-presentation-briefing.pdf"

CSS = """
body       { font-family: sans-serif; font-size: 9.3pt; color: #17191a;
             line-height: 1.46; }
p          { margin: 0 0 6pt 0; }

h1         { font-family: sans-serif; font-size: 17pt; color: #0d5227;
             margin: 0 0 1pt 0; line-height: 1.12; }
h2         { font-family: sans-serif; font-size: 11.6pt; color: #0d5227;
             margin: 13pt 0 4pt 0; }
h3         { font-family: sans-serif; font-size: 9.8pt; color: #1f2937;
             margin: 10pt 0 3pt 0; }

.kicker    { font-family: monospace; font-size: 7.4pt; color: #5b6b60;
             margin: 0 0 8pt 0; }
.lead      { font-size: 10.2pt; color: #33383c; margin: 0 0 9pt 0; }
.small     { font-size: 8.2pt; color: #55595c; }

ul, ol     { margin: 0 0 7pt 0; }
li         { margin: 0 0 3pt 0; }

code       { font-family: monospace; font-size: 8.4pt; color: #7c2d12; }
pre        { font-family: monospace; font-size: 7.7pt; line-height: 1.4;
             background-color: #f5f6f5; color: #1b1d1e;
             padding: 6pt; margin: 4pt 0 8pt 0; }

table      { width: 100%; margin: 3pt 0 9pt 0; }
th         { background-color: #e9efe9; color: #14361f; text-align: left;
             font-size: 8pt; padding: 4pt 5pt; }
td         { font-size: 8.2pt; padding: 4pt 5pt; vertical-align: top;
             border-bottom: 1px solid #e2e5e3; }

.box       { background-color: #f3f6f3; padding: 8pt 9pt; margin: 5pt 0 9pt 0; }
.box p     { margin: 0 0 4pt 0; }
.box p.last{ margin: 0; }
.warn      { background-color: #fdf5ec; padding: 8pt 9pt; margin: 5pt 0 9pt 0; }
.warn p    { margin: 0 0 4pt 0; }
.warn p.last { margin: 0; }
.q         { font-family: sans-serif; font-size: 9.6pt; color: #0d5227;
             font-weight: bold; margin: 11pt 0 3pt 0; }
.a         { margin: 0 0 4pt 0; }
"""

COVER_CSS = CSS + """
h1         { font-size: 25pt; line-height: 1.06; margin: 2pt 0 6pt 0; }
.sub       { font-size: 11.6pt; color: #33383c; margin: 0 0 12pt 0;
             line-height: 1.32; }
.kicker    { font-size: 7.2pt; margin: 0 0 4pt 0; }
"""


def _table(headers, rows):
    head = "".join(f"<th>{h}</th>" for h in headers)
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>"
                   for r in rows)
    return f"<table><tr>{head}</tr>{body}</table>"


# ================================================================ pages =====
def p_cover(s):
    return f"""
<p class="kicker">SMART INDIA HACKATHON 2026 &nbsp;&middot;&nbsp; SIH26045
&nbsp;&middot;&nbsp; MINISTRY OF AYUSH</p>
<p class="kicker">&nbsp;</p>

<h1>IP-SAKTI Sahayak</h1>
<p class="sub">Presentation briefing &mdash; everything the team needs in their
head, and nothing else.</p>

<h2>The 40-second pitch</h2>

<div class="box">
<p>"Protecting an Ayurvedic product means satisfying four bodies of law at once
&mdash; patents, access-and-benefit-sharing, drug regulation, advertising
&mdash; and getting any one wrong is usually unrecoverable. Section 6(1) of the
Biological Diversity Act makes NBA approval a <b>precondition to applying</b>
for a patent on an Indian biological resource; founders find out after filing.</p>
<p>We built an assistant that will not answer without citing the provision it
relied on, and abstains by name when it has no authority. But the real product
isn't the chat &mdash; <b>describe your formulation and it compiles it</b>:
every statutory duty you've triggered, every blocker with the provision that
causes it, and the minimum change that clears it. Then it re-runs the rules to
prove which ones actually cleared.</p>
<p class="last">That path returns in <b>30 milliseconds and never calls a
language model at all</b>."</p>
</div>

<h2>The numbers. Memorise these six.</h2>

{_table(["", "Number", "Say it as"], [
    ("Corpus", f"<b>{s['provisions']:,} provisions, {s['instruments']} instruments</b>",
     "&quot;from primary-source PDFs, with page numbers&quot;"),
    ("Rules", f"<b>{s['rules_verified']}/{s['rules']} verified</b>",
     "&quot;every anchor re-extracted from the source PDF&quot;"),
    ("Compile speed", "<b>~30 ms</b>",
     "&quot;no language model in that path at all&quot;"),
    ("Tests", f"<b>{s['tests']} passing</b>",
     "&quot;and 13 citations re-verified with zero drift&quot;"),
    ("Reproducible", "<b>10 runs &rarr; 1 digest</b>",
     "&quot;same facts, same output, byte for byte&quot;"),
    ("Cost per query", "<b>&#8377;0</b>",
     "&quot;local model, no API, nothing leaves the machine&quot;"),
])}

<h2>The one sentence that wins the round</h2>

<div class="warn">
<p class="last"><b>&quot;A groundedness score is a traceability score, not a
correctness score.&quot;</b> &mdash; It says every sentence is tied to the
cited text. It never said the model kept the <i>direction</i> of the duty. We
measured that: three of four &quot;do I need X?&quot; questions came back
<b>inverted</b>, at groundedness 1.00. So we took the model out of that whole
class of question.</p>
</div>

<p class="small">Full 61-page reference:
<code>IP-SAKTI-Sahayak-technical-and-evaluation-documentation.pdf</code> &mdash;
for the judge who digs, not for you. Built {s['built']}.</p>
"""


def p_what(s):
    return f"""
<h1>1 &nbsp; The problem, and what we built</h1>
<p class="kicker">PAGE ONE OF THE DECK</p>

<h2>The problem, in four lines you can say from memory</h2>

<ul>
<li><b>Patents.</b> s.3(p) excludes traditional knowledge; s.3(e) excludes a
mere admixture. Most classical formulations fail both &mdash; discovered after
paying to file.</li>
<li><b>ABS.</b> Biological Diversity Act s.6(1) makes NBA approval a
precondition to <i>applying</i> for the IP right. Discovered after filing, when
it is not correctable.</li>
<li><b>Drug regulation.</b> Whether it's a classical medicine, a proprietary
medicine, a phytopharmaceutical, a food or a cosmetic decides everything else
&mdash; including the IP posture.</li>
<li><b>Advertising.</b> Drugs and Magic Remedies Act s.3 bans a treatment claim
for a scheduled disease. Diabetes is on the list. Discovered after the label is
printed.</li>
</ul>

<p><b>The result the problem statement names:</b> legitimate Ayurvedic
innovation is under-protected at home, while India's traditional knowledge stays
exposed abroad.</p>

<h2>Two entry points, one engine</h2>

{_table(["", "What happens"], [
    ("<b>Ask a question</b>",
     "Every sentence tied to a statutory span, click-to-source to the PDF page. "
     "Sentences the gate can't tie to the retrieved text are <b>deleted before "
     "you see them</b>. No authority &rarr; it abstains and names why"),
    ("<b>Describe a formulation</b>",
     "It stops being a lookup. Resolves each ingredient to its botanical taxon "
     "in any Indian script, classifies the product into one of six regulatory "
     "categories, and compiles it against the rules &mdash; blockers, "
     "obligations, fixes, jurisdiction matrix, reproducible digest"),
])}

<h2>Why a general AI assistant makes this worse, not better</h2>

<p>Ask ChatGPT &quot;do I need NBA approval&quot; and it answers fluently. It
may cite a section number that doesn't exist, or a real one attached to the
wrong proposition. It won't tell you which. And <b>the users who most need this
are the least able to detect any of that.</b></p>

<p>That asymmetry is the whole design constraint: <b>the system must be more
willing to say nothing than to say something plausible.</b></p>

<h2>What the model is allowed to do</h2>

<div class="box">
<p class="last">Exactly three things: parse messy input into a typed schema,
phrase explanations of decisions the rule engine already made, and translate.
<b>It never decides a legal outcome.</b> Every legal outcome is a declarative
rule firing on resolved facts. Turn Ollama off and the system still compiles,
classifies, walks its graph, escalates, and answers by quoting provisions.</p>
</div>
"""


def p_different(s):
    return f"""
<h1>2 &nbsp; What makes it different</h1>
<p class="kicker">SIX POINTS &mdash; PICK THE TWO THAT FIT THE QUESTION</p>

<h2>1. It's a compiler, not a chatbot</h2>
<p>A retrieval chatbot answers &quot;what does s.3(p) say&quot;. This answers
&quot;here's what s.3(p) does to <b>your</b> formulation, here's the minimum
change that clears it&quot; &mdash; then re-runs the rules to prove it cleared.
<b>Chat is an interface; the engine is the product.</b></p>

<h2>2. A fabricated citation is structurally impossible</h2>
<p>Not &quot;unlikely&quot; &mdash; impossible. Four guarantees in code:</p>
{_table(["Guarantee", "Where"], [
    ("A finding without a citation cannot be serialised", "pydantic validator"),
    ("A rule cannot cite a provision that was never extracted",
     "corpus binding at load"),
    ("A rule's anchor must be verbatim in the source PDF",
     "load gate + verification script"),
    ("A number or quotation with no traceable source is stripped",
     "the citation gate"),
])}
<p class="small">There is no code path from a rule to a finding that does not
pass through the primary source text.</p>

<h2>3. Two lanes over one citation graph</h2>
<p><b>The demo moment.</b> Two rules fire on the same facts and cite <b>the same
provision</b> with opposite consequences &mdash; Patents Act s.3(p) as a
<b>BLOCKER</b> in the patent lane, and the same s.3(p) re-read as documented
traditional use, an <b>OPPORTUNITY</b> in the regulatory lane.</p>
<p>And the trade-off runs both ways: the fix that clears the blocker also
<i>removes</i> the opportunity. <b>A chatbot answers one question at a time and
never notices.</b></p>

<h2>4. It refuses by name &mdash; and that's a scored requirement</h2>
<p>Ask about EPO opposition periods: instant abstention, no model call, naming
both the regime and what the corpus <i>does</i> hold. SIH26045 lists <b>safe
abstention on out-of-scope queries as an explicit evaluation criterion</b>. The
refusal is a requirement being met, not a limitation being confessed.</p>

<h2>5. It runs entirely on your machine</h2>
<p>Local model under Ollama. No API key, no network call, nothing leaves the
box, and chat sessions are never written to disk. That's the answer to the first
question an industry judge asks: <b>why would a manufacturer paste a proprietary
formulation into somebody else's API?</b></p>

<h2>6. The output is a build artifact, not a conversation</h2>
<p>A compile emits a Compliance Bill of Materials &mdash; versioned, diffable,
reproducible byte for byte. Ten runs, one digest. Patch one fact, the digest
changes. <b>A regulator can hold it, compare it across dates, and check it.</b>
A chat transcript is not that.</p>
"""


def p_arch(s):
    st = s["graph_stats"]
    return f"""
<h1>3 &nbsp; Architecture, in one page</h1>
<p class="kicker">IF ASKED TO WALK THROUGH IT, SAY THE FOUR LAYERS</p>

<pre>
  INTERFACE      web chat (streaming)  ·  CLI  ·  HTTP API
                          |
  ORCHESTRATION  YUKTI  deterministic plan, typed tools, trace
                 CHAT   intent routing, session, follow-ups
                          |
  REASONING      SUTRA rules       VARGIKARANA category
                 NIYAMA duties     SAMBANDHA   graph
                 SETU  matrix      SAMPARK     escalation
                 RESOLVER taxon    RAG         retrieval
                          |
  VERIFICATION   PRAMANA citation gate · loader gates · schema
                          |
  EVIDENCE       SAMHITA {s['provisions']:,} page-anchored provisions
                 Dataset/ {s['pdfs']} primary-source PDFs
</pre>

<p><b>The organising rule:</b> data flows upward through gates, and no layer may
assert something a lower layer has not already proved.</p>

<h2>The ASK path &mdash; note where the model is <i>not</i></h2>

<pre>
 1  detect language        Unicode block, then romanised-Indic function words
 2  concept match          lay phrasing -> statutory vocabulary
 3  POLARITY GUARD         "do I need...?" -> quote the provision, NO MODEL
 4  OUT-OF-CORPUS CHECK    foreign jurisdiction -> ABSTAIN, NO MODEL
 5  layer routing          IN or INTL -- a PRE-filter, not a post-filter
 6  taxon expansion        giloy -> Tinospora cordifolia
 7  retrieval              BM25 + LSA dense + taxon, fused, reranked
 8  WEAK-RETRIEVAL CHECK   nothing good enough -> ABSTAIN, NO MODEL
 9  CITATIONS STREAM       ~0.1s, before a single word of prose
10  draft                  the model sees the top 3 extracts, nothing else
11  PRAMANA gate           verified against those SAME 3 extracts
12  final                  what was dropped is shown, not silently deleted
</pre>

<div class="box">
<p class="last"><b>Steps 3, 4 and 8 end the request before the model is ever
called.</b> The fastest and safest answers are the ones where no generation
happens. Abstention costs 0.0 seconds.</p>
</div>

<h2>The COMPILE path &mdash; no model at any step</h2>

<pre>
parse -> RESOLVER (name->taxon) -> facts -> VARGIKARANA (category)
      -> SUTRA (rules) -> PRAMANA (gate each finding) -> NIYAMA (duties)
      -> SETU (jurisdiction matrix) -> C-BOM digest         ~30 ms
</pre>

<h2>The three newer layers, one line each</h2>

{_table(["Module", "What it does, and why it's safe"], [
    (f"<b>SAMBANDHA</b><br>graph &mdash; {s['graph_nodes']:,} nodes, "
     f"{s['graph_edges']:,} edges",
     "Answers multi-hop questions retrieval structurally cannot &mdash; "
     "&quot;India is a Party to Nagoya, so what must <i>I</i> do?&quot; Almost "
     "every edge is <b>derived</b> from something already proved; the "
     f"{s['links']} authored treaty&rarr;domestic links are anchor-verified "
     "against the primary source by the same gate as a rule"),
    ("<b>YUKTI</b><br>orchestration",
     "Deterministic plan, deterministic tools, deterministic composition, hard "
     "step cap, full trace. Its payoff: a question spanning both layers is "
     "<b>decomposed</b> and each half retrieved, gated and cited separately, so "
     "no sentence spans two jurisdictions"),
    (f"<b>SAMPARK</b><br>escalation &mdash; {s['routes']} routes",
     f"{s['routes_cited']} verified against the provision that establishes the "
     "office; the other two <b>declare they have no citation</b>. No model "
     "decides to escalate &mdash; a blocker exists, a category is open. "
     "<b>Nothing is transmitted</b>"),
])}
"""


def p_demo(s):
    return """
<h1>4 &nbsp; Demo run-sheet &mdash; six minutes</h1>
<p class="kicker">THE ORDER IS THE ARGUMENT: GROUNDED &rarr; REFUSES &rarr; COMPILES</p>

<p class="small"><b>Pre-flight:</b> <code>python cli.py serve</code>,
hard-refresh (Ctrl+Shift+R), check the dot isn't red, ask one throwaway question
to page the model in. This sheet on your phone, not the projector.</p>

""" + _table(["Ask this", "What happens &mdash; and the line to say"], [
    ("<b>1. Can I patent a traditional ayurvedic formulation?</b>",
     "Cites Patents Act s.3. <b>Click the citation</b> &mdash; it opens the "
     "full provision at the exact sentence, with the PDF and page.<br>"
     "<i>&quot;The answer is not the product. The provision behind it is.&quot;</i>"),
    ("<b>2. &#2325;&#2381;&#2351;&#2366; &#2350;&#2376;&#2306; "
     "&#2327;&#2367;&#2354;&#2379;&#2351; &#2325;&#2366; "
     "&#2346;&#2375;&#2335;&#2375;&#2306;&#2335; &#2325;&#2352;&#2366; "
     "&#2360;&#2325;&#2340;&#2366; &#2361;&#2370;&#2305;</b>",
     "Cites s.3(p); shows <i>giloy &rarr; Tinospora cordifolia</i> and a Hindi "
     "pill.<br><i>&quot;Question in Hindi, statute in English, and the plant "
     "name had to become a botanical taxon before either could be searched. "
     "This one never went near a translation model.&quot;</i>"),
    ("<b>3. what is the EPO opposition period</b> &nbsp;&#9733;",
     "<b>Instant</b> abstention. No model call. Names the regime and names what "
     "the corpus does hold.<br><i>&quot;That's the difference between a system "
     "with a corpus and a system with a vibe. And the problem statement scores "
     "safe abstention explicitly.&quot;</i>"),
    ("<b>4. my churna contains amla, haritaki and bibhitaki and I market it as "
     "&quot;cures diabetes&quot;</b> &nbsp;&#9733;&#9733;",
     "~30 ms, no LLM. Three binomials resolved; <b>4 blockers across all four "
     "lanes</b>; the classifier asks the <b>one</b> question it still needs; "
     "obligations table; jurisdiction matrix.<br><i>&quot;It stopped answering "
     "questions and started compiling.&quot;</i>"),
    ("<b>5. apply the fixes</b>",
     "Blockers <b>4 &rarr; 0</b>, fixes named, new digest.<br><i>&quot;It "
     "didn't tell me they cleared. It re-ran the rules against the patched "
     "facts and showed me which ones actually did.&quot;</i>"),
    ("<b>6. escalate</b> &nbsp;then&nbsp; <b>escalate without the formulation</b>",
     "A referral packet: why, to whom, with the provision establishing each "
     "office. Second one: same legal posture, recipe gone.<br><i>&quot;Nothing "
     "was transmitted. And no model decided to escalate &mdash; a blocker "
     "exists and a category is open.&quot;</i>"),
    ("<b>7. how does the Nagoya Protocol connect to the Biological Diversity "
     "Act</b> &nbsp;&#9733;",
     "A cited walk, instantly, no model.<br><i>&quot;No single provision "
     "answers that, so no retriever can. That edge is anchor-verified against "
     "the primary source by the same gate as a rule.&quot;</i>"),
    ("<b>8. What's the difference between a patent, GI and trademark&hellip;</b>"
     "<br>then <b>what are their pros and cons</b>",
     "Prints <i>&quot;Read as a follow-up to&hellip;&quot;</i> and cites all "
     "three regimes.<br><i>&quot;'Their' names nothing. It reaches back three "
     "substantive turns &mdash; and prints what it assumed, because a guess you "
     "can't see is one you can't correct.&quot;</i>"),
]) + """

<div class="warn">
<p><b>Two ways to fumble the compile.</b></p>
<p>The marketing claim <b>must be in quotes</b>. &quot;sell it as a cure for
diabetes&quot; without quotes parses no claim and the advertising lane won't
fire.</p>
<p class="last">The ingredient list needs a trigger word &mdash; <i>contains,
containing, made of, with</i> &mdash; then at least two ingredients.</p>
</div>

<h2>If something breaks</h2>
<ul>
<li><b>Red dot / bare quotations.</b> Ollama is down. Say so &mdash; the
degradation <i>is</i> a feature, and the compile path is unaffected. Don't
restart the demo.</li>
<li><b>First question hangs 30s.</b> Model paging in. Narrate the pre-flight.</li>
<li><b>Page inert.</b> Hard-refresh.</li>
<li><b>Total failure.</b> <code>python cli.py serve</code> in a fresh terminal.
Nothing is lost &mdash; there was never any state on disk to lose.</li>
</ul>

<h2>Safe backup questions, all measured</h2>
<p class="small"><b>What does Section 7 of the Biological Diversity Act
require?</b> &middot; <b>I am a vaidya, do I need to inform the state
biodiversity board</b> (correct &mdash; it applies the proviso that exempts
practitioners) &middot; <b>what does the Nagoya Protocol require for benefit
sharing</b> (international badge; Nagoya Arts. 7 and 5 &mdash; and <i>not</i>
BDA s.21, which is the point) &middot; <b>is India obliged under TRIPS to allow
patents on plants</b> &middot; <b>Do I need approval from the NBA before
applying for a patent?</b> (the polarity guard quotes the provision) &middot;
<b>What is Ayurveda?</b> (answers, under a &quot;background material, not
law&quot; heading)</p>
"""


def p_qa1(s):
    def q(question, *paras):
        return (f'<p class="q">{question}</p>'
                + "".join(f'<p class="a">{p}</p>' for p in paras))

    return f"""
<h1>5 &nbsp; Q&amp;A &mdash; the ones they will actually ask</h1>
<p class="kicker">TWO SENTENCES EACH. DON'T MEMORISE WORD FOR WORD &mdash; MEMORISE THE FACT.</p>

{q("What specific problem are you solving, and why does it matter?",
   "Protecting an Ayurvedic product means satisfying four bodies of law at once, "
   "and getting any one wrong is usually unrecoverable &mdash; NBA approval is a "
   "<b>precondition to applying</b>, s.3(p) excludes traditional knowledge, and "
   "the Schedule bans a diabetes claim. Founders discover each of those "
   "<i>after</i> filing, after paying, and after printing the label.",
   "We compress the triage step &mdash; which regimes apply, what's blocked, "
   "what's missing, who to ask &mdash; from hours of professional time to under "
   "a second.")}

{q("How is this different from what already exists?",
   "Four things exist. A patent agent &mdash; authoritative, but costs money "
   "before you know whether there's anything worth drafting. TKDL &mdash; "
   "excellent defensive prior art, but it protects the commons, not the "
   "individual. Government PDFs &mdash; organised by instrument, when a "
   "founder's question spans four Acts they can't name. A general AI assistant "
   "&mdash; fluent, and will invent a section number without telling you.",
   "The difference: this is a <b>compiler</b>. And a fabricated citation is "
   "structurally impossible &mdash; there's no code path from a rule to a "
   "finding that doesn't pass through the primary source text.")}

{q("Isn't this just ChatGPT with a system prompt?",
   f"No, and the compile is the proof: {s['provisions']:,} provisions from "
   f"primary-source PDFs with page numbers, {s['rules']} deterministic rules all "
   "verified against the statutory text, and the compile path returns in ~30 ms "
   "<b>without calling a language model at all</b>.",
   "The model does three things: parse input into a typed schema, phrase "
   "decisions the rule engine already made, and translate. Turn Ollama off and "
   "the system still compiles, classifies, walks its graph and escalates.")}

{q("Why build your own approach instead of LangChain / a vector DB / an agent framework?",
   "Because each would make the guarantee we need impossible to state. Our claim "
   "isn't &quot;it usually cites correctly&quot; &mdash; it's that an uncited "
   "finding can't be serialised and an anchor that isn't verbatim in the PDF "
   "fails at load. Those are validators we wrote, in places we control.",
   "A vector DB at 3,491 documents is a service, a port and a backup story for "
   "no benefit. And an agent framework gives the model the one freedom we most "
   "needed to remove: <b>summarising across steps</b>, which is how two "
   "jurisdictions get blended into one confident sentence.")}

{q("Why this specific tech stack?",
   "Local model under Ollama, because nothing may leave the machine. A 1.5B "
   "model rather than 8B because we measured it &mdash; <b>14 seconds versus "
   "79</b> on this CPU, and the model is only a phrasing layer over text the "
   "retriever already found. PyMuPDF because it gives font size and glyph "
   "position, which is what separates a 9pt footnote from a section heading.",
   "Pydantic because it makes an uncited finding <i>unrepresentable</i>. YAML "
   "for the law because a vaidya or a patent agent has to be able to audit a "
   "rule without reading Python. Eight dependencies, no build toolchain.")}

{q("How do you know it isn't hallucinating?",
   "Three mechanisms. Retrieval is restricted to the ingested corpus. Every "
   "drafted sentence is then verified against the retrieved statutory spans and "
   "unsupported sentences are <b>dropped before you see them</b> &mdash; the UI "
   "shows the count and quotes what went. If the whole draft fails, it quotes "
   "the provision verbatim.",
   "Four checks take an exact-match path, each added because a real model failed "
   "it: numbers, <b>quoted text</b>, named instruments, and the gate window "
   "equalling the prompt window. A fabricated <i>quotation</i> is worse than a "
   "bad paraphrase &mdash; a paraphrase the reader can weigh, a quotation they "
   "cannot.")}

{q("Your groundedness says 1.00. Does that mean it's correct?",
   "<b>No &mdash; and this is the most important thing we learned.</b> A "
   "groundedness score is a <i>traceability</i> score, not a correctness score. "
   "It says every sentence is carried by spans of the cited provision. It never "
   "said the model kept the direction of the duty.",
   "We measured it: three of four &quot;do I need X&quot; questions came back "
   "<b>inverted</b> &mdash; including &quot;No, you do not need approval from "
   "the NBA&quot;, against a section headed <i>&quot;Application for IP rights "
   "not to be made without approval&quot;</i>, at groundedness 1.00. So we took "
   "the model out of that class of question entirely: first-person duty "
   "questions are claimed by a guard and the provision is quoted.")}
"""


def p_qa2(s):
    def q(question, *paras):
        return (f'<p class="q">{question}</p>'
                + "".join(f'<p class="a">{p}</p>' for p in paras))

    return f"""
<h1>6 &nbsp; Q&amp;A, continued</h1>
<p class="kicker">SECURITY, SCALE, EVIDENCE</p>

{q("Did you use AI-generated code, and can you defend every line?",
   "Yes, written with AI assistance &mdash; as most software now is &mdash; and "
   "that's not the interesting question. The interesting question is whether we "
   "can defend the design, and every non-obvious decision in the codebase "
   "carries a comment naming the <b>specific failure that forced it</b>.",
   "The India Code footnote that overwrote Section 3. The Nagoya Protocol "
   "extracting to <b>zero</b> provisions because two-column typesetting "
   "interleaved. The model fabricating a quotation from s.3(p). Three of four "
   "duty questions inverted. A confidence score reading 0.00 on text it had "
   "displayed. Those aren't comments anyone writes without hitting the bug.",
   "<b>Ask us about any file</b> and we'll tell you what it does, why it's "
   "shaped that way, and what broke to make it that shape.")}

{q("Does it need the internet? Where does my formulation go?",
   "Nothing leaves the machine. Local model under Ollama &mdash; no API key, no "
   "telemetry, no outbound call, and you can verify that with a packet capture "
   "rather than taking our word for it. Chat sessions are in-process: "
   "<b>nothing you type is written to disk</b>.",
   "That extends to escalation, where it'd be easiest to break the promise. The "
   "referral packet is generated for <i>you</i> to carry &mdash; no queue, no "
   "ticket, no send. And <code>--redact</code> strips the product and ingredient "
   "names from the whole packet while keeping the legal posture and every "
   "citation.")}

{q("How does it behave under heavy load or on edge cases?",
   "The paths that must never fail &mdash; compile, classify, graph, escalate, "
   "abstain &mdash; <b>don't touch the model at all</b>, so they scale with CPU "
   "cores and are unaffected by generation queueing. Under load the system "
   "degrades to <i>quoting provisions instantly</i> rather than timing out. No "
   "shared mutable state, so a worker can be killed and replaced with no "
   "recovery step.",
   "Edge cases are handled by refusing rather than guessing: an unrecognised "
   "ingredient raises a warning with the fix &quot;confirm the taxon with the "
   "user&quot;; <i>brahmi</i> returns both candidate species and resolves to "
   "neither; a twenty-part question is capped at six planned steps before "
   "anything runs.")}

{q("Is this feasible to deploy at real scale for a government department?",
   "Unusually so, because the hard parts are absent: <b>no personal data at "
   "rest, no external dependency at runtime, no database, no shared mutable "
   "state</b>, and the whole knowledge base is public primary legislation that "
   "ships with the artifact. What's left is a stateless read-mostly service over "
   "an immutable index.",
   "The same build runs air-gapped on one desktop, on-premise inside a "
   "department, or autoscaled in the cloud. Scaling is adding workers &mdash; "
   "not re-architecting.")}

{q("How do you go from prototype to national deployment?",
   "Five stages. <b>One:</b> corpus completion &mdash; Madrid, Hague, "
   "Budapest, the Designs Rules 2001, EU THMPD. Each is a public PDF, one "
   "registry entry and a re-ingest, and each converts abstentions into "
   "answers; the food layer and the 2023 Biodiversity amendment were closed "
   "exactly that way. <b>Two:</b> rules for trade marks, GI, plant varieties "
   "and the new food layer &mdash; the corpus for all four is <i>already "
   "ingested</i>.",
   "<b>Three:</b> a 300-item held-out gold set. <b>Four:</b> Bhashini speech, "
   "live registry connectors, audit logging. <b>Five:</b> a cross-encoder NLI "
   "gate.",
   "The structural point: stage two scales as an <b>institution</b>, not as "
   "software. A rule is YAML with an anchor the loader verifies, so a domain "
   "expert can draft one without reading code &mdash; and the loader refuses it "
   "if the anchor is wrong.")}

{q("How did you test it, and what failed?",
   f"{s['tests']} automated tests, plus three commands we run before making any "
   "claim: the retrieval gold set, a ten-run reproducibility check, and a script "
   "that re-extracts every rule anchor from the source PDFs and fails on drift.",
   "What failed is the more useful answer. Retrieval scored <b>2 out of 9</b> at "
   "first &mdash; a <i>register</i> problem, not a tuning problem: &quot;can I "
   "patent my family formulation&quot; and &quot;what are not inventions&quot; "
   "share no content words. Three duty questions came back inverted. The Nagoya "
   "Protocol extracted to zero. <b>Two missing words</b> in our concept lexicon "
   "meant the trade-mark question abstained despite 168 ingested sections.")}

{q("What is the measurable impact?",
   "Measured: a full four-lane compliance analysis in <b>~30 ms</b> with no "
   "model; an autofix cycle taking 4 blockers to 0 and proving it by "
   "recompiling; ten runs producing one digest; <b>&#8377;0 per query</b> "
   "because there's no API.",
   "The honest claim is about <b>triage, not replacement</b>. It moves &quot;"
   "which regimes apply, what's blocked, who do I ask&quot; from hours of "
   "professional time to under a second, and produces a brief that makes the "
   "professional hour that follows far more useful. And it surfaces the ABS "
   "precondition <i>before</i> filing &mdash; the difference between a condition "
   "satisfied and a right lost.",
   "<b>We deliberately don't put a rupee figure on it.</b> We've run no field "
   "study, and a number we can't defend would undercut everything else.")}
"""


def p_limits(s):
    def q(question, *paras):
        return (f'<p class="q">{question}</p>'
                + "".join(f'<p class="a">{p}</p>' for p in paras))

    return f"""
<h1>7 &nbsp; Limitations &mdash; volunteer these</h1>
<p class="kicker">A LIMITATION YOU VOLUNTEER IS WORTH MORE THAN ONE THEY FIND</p>

<div class="warn">
<p class="last"><b>Say this before they ask.</b> &quot;Our 17/17 retrieval score
is a smoke test, not an accuracy score &mdash; seventeen items, and the concept
lexicon was written while looking at them. The number that would mean something
is a held-out set, and that's the top of our roadmap.&quot; Judges reward
candour and punish hedging, and this is the one they'd otherwise catch.</p>
</div>

<h2>The four that matter</h2>

{_table(["Limitation", "The honest framing"], [
    ("<b>17/17 is a smoke test</b>",
     "Seventeen items, lexicon written alongside them. It shows the pipeline "
     "works end to end; it measures nothing about how well. <b>We make no "
     "accuracy claim anywhere.</b>"),
    ("<b>Generation is the weakest component</b>",
     "On some phrasings retrieval lands on the wrong section and a 1.5B model "
     "writes a confident wrong sentence over it. The <b>citations stay real and "
     "openable</b> &mdash; that's what the gate protects &mdash; but the "
     "phrasing drifts. That's exactly why the compile path uses no model"),
    ("<b>Temporal filtering is scaffolding</b>",
     "The mechanism runs before scoring as it should, but no record yet carries "
     "commencement data, so it passes everything. Wiring it up naively would be "
     "<i>worse</i> &mdash; a footnote dating one clause would date the whole "
     "provision"),
    ("<b>The gate checks support, not composition</b>",
     "A small model can weld two retrieved provisions into one claim whose "
     "every phrase the spans carry. We report groundedness per answer rather "
     "than hiding it"),
])}

<p><b>Also named by the PS and not built:</b> Bhashini speech (ASR and TTS
&mdash; translation <i>is</i> integrated), a manual jurisdiction toggle, corpus
version diffing, an audit log. <b>Deliberately out of scope:</b>
drafting patent claims, legal advice, outcome prediction.</p>

<h2>The sharp questions, and the answers that work</h2>

{q("What's the weakest part of your system?",
   "The generation layer, and it's not close. Everything deterministic is "
   "auditable and reproducible. The 1.5B model writing prose over retrieved text "
   "is the component that can still produce a sentence we wouldn't defend "
   "&mdash; and our architecture is shaped around <b>containing</b> it rather "
   "than trusting it.")}

{q("Someone asks a question you know it answers badly. What do you say?",
   "&quot;That exposes the retrieval, not the gate. The citations are still real "
   "&mdash; open them and read the provision. What drifted is the phrasing on "
   "top. That's exactly why the compile path doesn't use the model at all.&quot; "
   "<b>Then show the compile.</b>")}

{q("Why should we believe your numbers?",
   "Because they're re-derivable and we'll tell you the command. Every count in "
   "our documentation is <b>read from the running system at build time</b>, not "
   "typed into the prose. And every provision count was checked against the "
   "instrument's real structure &mdash; TRIPS genuinely has 73 articles, the "
   "Nagoya Protocol 36. That check is how we found Nagoya was extracting to "
   "zero.")}

{q("Is this legal advice?",
   "&quot;No &mdash; informational compliance analysis from primary statutory "
   "sources. It doesn't replace a registered patent agent or advocate, which is "
   "precisely why the escalation path exists and why it names the provision that "
   "establishes each office it points you to.&quot;")}

<h2>The five sentences to have ready</h2>

<div class="box">
<p>1. &quot;A groundedness score is a <b>traceability</b> score, not a
correctness score.&quot;</p>
<p>2. &quot;There is no code path from a rule to a finding that doesn't pass
through the primary source text.&quot;</p>
<p>3. &quot;The compile path returns in 30 milliseconds and never calls a
language model.&quot;</p>
<p>4. &quot;Safe abstention is a <b>scored criterion</b> in the problem
statement, not a limitation we're confessing.&quot;</p>
<p class="last">5. &quot;Chat is an interface. The engine is the product.&quot;</p>
</div>
"""


# ================================================================ render ====
def main() -> int:
    s = measured()
    pages = [
        ("Cover & the pitch", p_cover(s), COVER_CSS),
        ("1 · Problem and what we built", p_what(s), CSS),
        ("2 · What makes it different", p_different(s), CSS),
        ("3 · Architecture", p_arch(s), CSS),
        ("4 · Demo run-sheet", p_demo(s), CSS),
        ("5 · Q&A", p_qa1(s), CSS),
        ("6 · Q&A continued", p_qa2(s), CSS),
        ("7 · Limitations", p_limits(s), CSS),
    ]

    writer = pymupdf.DocumentWriter(OUT)
    page_no = 0
    starts = []
    for title, html, css in pages:
        starts.append((title, page_no))
        story = pymupdf.Story(html=html, user_css=css)
        more = 1
        while more:
            dev = writer.begin_page(PAGE)
            more, _ = story.place(FRAME)
            story.draw(dev)
            writer.end_page()
            page_no += 1
    writer.close()

    doc = pymupdf.open(OUT)
    doc[0].draw_rect(pymupdf.Rect(MARGIN_L, MARGIN_T + 24,
                                  MARGIN_L + 54, MARGIN_T + 27),
                     color=ACCENT, fill=ACCENT)
    for i, page in enumerate(doc):
        if i == 0:
            continue
        y = PAGE.height - MARGIN_B + 22
        page.draw_line(pymupdf.Point(MARGIN_L, y - 12),
                       pymupdf.Point(PAGE.width - MARGIN_R, y - 12),
                       color=RULE, width=0.5)
        page.insert_text(pymupdf.Point(MARGIN_L, y),
                         "IP-SAKTI Sahayak  ·  SIH26045  ·  Presentation briefing",
                         fontname="helv", fontsize=7.2, color=MUTED)
        page.insert_text(pymupdf.Point(PAGE.width - MARGIN_R - 22, y),
                         f"{i + 1}", fontname="hebo", fontsize=7.6, color=ACCENT)
    doc.set_metadata({
        "title": "IP-SAKTI Sahayak - Presentation Briefing (SIH26045)",
        "author": "Team IP-SAKTI Sahayak",
        "subject": "The short one: pitch, architecture, demo run-sheet, "
                   "Q&A bank, limitations.",
    })
    doc.set_toc([[1, t, p + 1] for t, p in starts])
    doc.saveIncr()
    doc.close()

    d = pymupdf.open(OUT)
    print(f"  {OUT.name}")
    print(f"  {d.page_count} pages · {OUT.stat().st_size / 1024:.0f} KB")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
