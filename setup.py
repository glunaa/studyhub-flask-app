import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATES_DIR = os.path.join(BASE_DIR, 'templates')
os.makedirs(TEMPLATES_DIR, exist_ok=True)

files = {}

files['templates/base.html'] = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{% block title %}StudyHub{% endblock %}</title>
<style>
  :root {
    --bg: #0f1117; --surface: #1a1d27; --card: #21253a; --accent: #4f8ef7;
    --success: #22c55e; --danger: #ef4444; --warning: #f59e0b;
    --text: #e2e8f0; --muted: #64748b; --border: #2d3448;
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { background: var(--bg); color: var(--text); font-family: 'Segoe UI', system-ui, sans-serif; min-height: 100vh; }
  nav { background: var(--surface); border-bottom: 1px solid var(--border); padding: 0 2rem; display: flex; align-items: center; height: 56px; position: sticky; top: 0; z-index: 100; gap: 0; }
  nav .logo { font-weight: 800; font-size: 1.25rem; color: var(--accent); margin-right: 2rem; text-decoration: none; }
  nav a { color: var(--muted); text-decoration: none; padding: 0 1rem; height: 56px; display: flex; align-items: center; font-size: 0.875rem; font-weight: 500; border-bottom: 2px solid transparent; transition: all .2s; }
  nav a:hover, nav a.active { color: var(--text); border-bottom-color: var(--accent); }
  .container { max-width: 1200px; margin: 0 auto; padding: 2rem; }
  .btn { display: inline-flex; align-items: center; gap: 0.5rem; padding: 0.6rem 1.25rem; border-radius: 8px; font-size: 0.875rem; font-weight: 600; cursor: pointer; border: none; transition: all .2s; text-decoration: none; }
  .btn-primary { background: var(--accent); color: white; }
  .btn-primary:hover { background: #3b7de8; }
  .btn-outline { background: transparent; border: 1px solid var(--border); color: var(--text); }
  .btn-outline:hover { border-color: var(--accent); color: var(--accent); }
  .card { background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 1.5rem; }
  .badge { display: inline-flex; align-items: center; padding: 0.2rem 0.6rem; border-radius: 99px; font-size: 0.75rem; font-weight: 600; }
  .badge-blue { background: rgba(79,142,247,.2); color: var(--accent); }
  .badge-green { background: rgba(34,197,94,.2); color: var(--success); }
  .badge-red { background: rgba(239,68,68,.2); color: var(--danger); }
  h1 { font-size: 2rem; font-weight: 800; margin-bottom: 0.5rem; }
  h2 { font-size: 1.5rem; font-weight: 700; margin-bottom: 1rem; }
  h3 { font-size: 1.125rem; font-weight: 600; margin-bottom: 0.75rem; }
  p { line-height: 1.6; color: #94a3b8; }
  .grid-2 { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 1.5rem; }
  .grid-3 { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 1.25rem; }
  .section-header { margin-bottom: 2rem; }
  .tag { display: inline-flex; padding: 0.15rem 0.5rem; background: rgba(79,142,247,.15); color: #93c5fd; border-radius: 4px; font-size: 0.75rem; font-family: monospace; }
</style>
{% block extra_head %}{% endblock %}
</head>
<body>
<nav>
  <a href="/" class="logo">📡 StudyHub</a>
  <a href="/netplus" {% if request.path.startswith('/netplus') %}class="active"{% endif %}>Network+</a>
  <a href="/vlsm" {% if request.path == '/vlsm' %}class="active"{% endif %}>VLSM</a>
  <a href="/cli" {% if request.path == '/cli' %}class="active"{% endif %}>CLI Sim</a>
  <a href="/aws" {% if request.path.startswith('/aws') %}class="active"{% endif %}>AWS CCP</a>
  <a href="/vpc-builder" {% if request.path == '/vpc-builder' %}class="active"{% endif %}>VPC Builder</a>
</nav>
{% block content %}{% endblock %}
</body>
</html>"""

files['templates/index.html'] = r"""{% extends 'base.html' %}
{% block title %}StudyHub{% endblock %}
{% block content %}
<div class="container">
  <div style="text-align:center; padding:4rem 0 3rem;">
    <div style="font-size:3.5rem;margin-bottom:1rem;">📡</div>
    <h1 style="font-size:2.75rem;">StudyHub</h1>
    <p style="font-size:1.125rem;max-width:560px;margin:1rem auto 2rem;">
      Your all-in-one prep for <strong style="color:var(--accent)">CompTIA Network+</strong> and <strong style="color:#f59e0b">AWS Cloud Practitioner</strong>
    </p>
  </div>
  <div class="grid-2" style="max-width:900px;margin:0 auto 3rem;">
    <div class="card" style="border-color:#2d4a7a;">
      <div style="font-size:2rem;margin-bottom:1rem;">🌐</div>
      <h2>CompTIA Network+</h2>
      <p style="margin-bottom:1.5rem;">Master networking fundamentals for the N10-009 exam.</p>
      <div style="display:flex;flex-direction:column;gap:0.75rem;">
        <a href="/netplus" class="btn btn-primary">📖 Study Guide</a>
        <a href="/netplus/test" class="btn btn-outline">✏️ Practice Test (30Q)</a>
        <a href="/vlsm" class="btn btn-outline">🧮 VLSM Practice</a>
        <a href="/cli" class="btn btn-outline">💻 CLI Simulator</a>
      </div>
    </div>
    <div class="card" style="border-color:#7a5c1a;">
      <div style="font-size:2rem;margin-bottom:1rem;">☁️</div>
      <h2 style="color:#f59e0b;">AWS Cloud Practitioner</h2>
      <p style="margin-bottom:1.5rem;">Learn core AWS services for the CLF-C02 exam.</p>
      <div style="display:flex;flex-direction:column;gap:0.75rem;">
        <a href="/aws" class="btn" style="background:#d97706;color:white;">📖 Study Guide</a>
        <a href="/aws/test" class="btn btn-outline">✏️ Practice Test (30Q)</a>
        <a href="/vpc-builder" class="btn btn-outline">🏗️ VPC Diagram Builder</a>
      </div>
    </div>
  </div>
</div>
{% endblock %}"""

files['templates/test.html'] = r"""{% extends 'base.html' %}
{% block title %}{{ title }}{% endblock %}
{% block extra_head %}
<style>
  .option-btn { width:100%;text-align:left;background:rgba(255,255,255,.04);border:2px solid var(--border);border-radius:10px;padding:.9rem 1.1rem;color:var(--text);cursor:pointer;font-size:.95rem;transition:all .2s;display:flex;align-items:center;gap:.75rem; }
  .option-btn:hover:not(:disabled){border-color:var(--accent);background:rgba(79,142,247,.1);}
  .option-btn.correct{border-color:var(--success);background:rgba(34,197,94,.12);}
  .option-btn.wrong{border-color:var(--danger);background:rgba(239,68,68,.12);}
  .option-btn:disabled{cursor:default;}
  .letter{width:28px;height:28px;border-radius:50%;background:rgba(255,255,255,.1);display:flex;align-items:center;justify-content:center;font-weight:700;font-size:.8rem;flex-shrink:0;}
  .correct .letter{background:var(--success);color:white;}
  .wrong .letter{background:var(--danger);color:white;}
  .explanation{background:rgba(79,142,247,.1);border:1px solid rgba(79,142,247,.3);border-radius:8px;padding:.9rem 1.1rem;margin-top:.75rem;font-size:.875rem;color:#93c5fd;display:none;}
  .progress-bar{height:6px;background:var(--border);border-radius:99px;overflow:hidden;}
  .progress-fill{height:100%;background:var(--accent);border-radius:99px;transition:width .3s;}
  #score-screen{display:none;text-align:center;padding:3rem 1rem;}
  .score-circle{width:150px;height:150px;border-radius:50%;border:6px solid;display:flex;flex-direction:column;align-items:center;justify-content:center;margin:0 auto 2rem;}
</style>
{% endblock %}
{% block content %}
<div class="container" style="max-width:760px;">
  <div id="loading" style="text-align:center;padding:4rem;">
    <div style="font-size:2rem;margin-bottom:1rem;">⏳</div><p>Loading questions...</p>
  </div>
  <div id="test-ui" style="display:none;">
    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:1.5rem;">
      <div>
        <h1 style="font-size:1.5rem;margin-bottom:.25rem;">{{ title }}</h1>
        <div style="display:flex;align-items:center;gap:1rem;">
          <span id="q-counter" style="color:var(--muted);font-size:.875rem;"></span>
          <span id="score-counter" style="color:#22c55e;font-size:.875rem;font-weight:600;"></span>
        </div>
      </div>
      <button onclick="skipQuestion()" class="btn btn-outline" id="skip-btn">Skip →</button>
    </div>
    <div class="progress-bar" style="margin-bottom:2rem;"><div class="progress-fill" id="progress-fill" style="width:0%"></div></div>
    <div class="card" id="question-card">
      <p id="q-text" style="font-size:1.1rem;color:var(--text);margin-bottom:1.5rem;line-height:1.6;"></p>
      <div id="options-list" style="display:flex;flex-direction:column;gap:.6rem;"></div>
      <div class="explanation" id="explanation"></div>
    </div>
    <div style="margin-top:1.5rem;display:flex;justify-content:flex-end;">
      <button onclick="nextQuestion()" class="btn btn-primary" id="next-btn" style="display:none;">Next Question →</button>
    </div>
  </div>
  <div id="score-screen">
    <div class="score-circle" id="score-circle">
      <div id="score-pct" style="font-size:2.5rem;font-weight:900;"></div>
      <div style="font-size:.875rem;color:var(--muted);">Score</div>
    </div>
    <h2 id="score-msg"></h2>
    <p id="score-detail" style="margin:.5rem 0 2rem;"></p>
    <div style="display:flex;gap:1rem;justify-content:center;flex-wrap:wrap;">
      <button onclick="restartTest()" class="btn btn-primary">🔄 New Test</button>
      <a href="/" class="btn btn-outline">🏠 Home</a>
    </div>
    <div id="review-section" style="margin-top:3rem;text-align:left;"></div>
  </div>
</div>
<script>
const EXAM_TYPE='{{ exam_type }}';
let questions=[],current=0,score=0,answered=false,results=[];
async function loadQuestions(){
  const res=await fetch('/api/questions/'+EXAM_TYPE);
  questions=await res.json();
  document.getElementById('loading').style.display='none';
  document.getElementById('test-ui').style.display='block';
  showQuestion();
}
function showQuestion(){
  if(current>=questions.length){showScore();return;}
  answered=false;
  const q=questions[current];
  document.getElementById('q-text').textContent='Q'+(current+1)+'. '+q.q;
  document.getElementById('q-counter').textContent='Question '+(current+1)+' of '+questions.length;
  document.getElementById('score-counter').textContent='✅ '+score+' correct';
  document.getElementById('progress-fill').style.width=(current/questions.length*100)+'%';
  document.getElementById('explanation').style.display='none';
  document.getElementById('next-btn').style.display='none';
  document.getElementById('skip-btn').style.display='inline-flex';
  const list=document.getElementById('options-list');
  list.innerHTML='';
  ['A','B','C','D'].forEach((l,i)=>{
    const btn=document.createElement('button');
    btn.className='option-btn';
    btn.innerHTML='<span class="letter">'+l+'</span>'+q.options[i];
    btn.onclick=()=>selectAnswer(i);
    list.appendChild(btn);
  });
}
function selectAnswer(idx){
  if(answered)return;
  answered=true;
  const q=questions[current];
  const btns=document.querySelectorAll('.option-btn');
  btns.forEach(b=>b.disabled=true);
  const correct=idx===q.answer;
  if(correct)score++;
  btns[idx].classList.add(correct?'correct':'wrong');
  btns[q.answer].classList.add('correct');
  const exp=document.getElementById('explanation');
  exp.textContent='💡 '+q.explanation;
  exp.style.display='block';
  results.push({q:q.q,correct,yourAnswer:q.options[idx],rightAnswer:q.options[q.answer]});
  document.getElementById('next-btn').style.display='inline-flex';
  document.getElementById('skip-btn').style.display='none';
}
function nextQuestion(){current++;showQuestion();}
function skipQuestion(){
  results.push({q:questions[current].q,correct:false,yourAnswer:'Skipped',rightAnswer:questions[current].options[questions[current].answer]});
  current++;showQuestion();
}
function showScore(){
  document.getElementById('test-ui').style.display='none';
  document.getElementById('score-screen').style.display='block';
  const pct=Math.round(score/questions.length*100);
  document.getElementById('score-pct').textContent=pct+'%';
  document.getElementById('score-detail').textContent=score+' out of '+questions.length+' correct';
  const circle=document.getElementById('score-circle');
  let color,msg;
  if(pct>=80){color='#22c55e';msg='🎉 Excellent! Exam-ready territory!';}
  else if(pct>=70){color='#f59e0b';msg='👍 Good — a bit more review needed.';}
  else{color='#ef4444';msg='📚 Keep studying — you\'ve got this!';}
  circle.style.borderColor=color;
  document.getElementById('score-pct').style.color=color;
  document.getElementById('score-msg').textContent=msg;
  const wrong=results.filter(r=>!r.correct);
  if(wrong.length>0){
    const rev=document.getElementById('review-section');
    rev.innerHTML='<h2 style="margin-bottom:1rem;">📋 Missed Questions ('+wrong.length+')</h2>';
    wrong.forEach(r=>{
      const div=document.createElement('div');
      div.className='card';div.style.marginBottom='.75rem';
      div.innerHTML='<p style="color:var(--text);font-weight:600;margin-bottom:.5rem;">'+r.q+'</p><p style="font-size:.875rem;color:#ef4444;">Your answer: '+r.yourAnswer+'</p><p style="font-size:.875rem;color:#22c55e;">Correct: '+r.rightAnswer+'</p>';
      rev.appendChild(div);
    });
  }
}
function restartTest(){
  current=0;score=0;results=[];
  document.getElementById('score-screen').style.display='none';
  document.getElementById('test-ui').style.display='block';
  document.getElementById('review-section').innerHTML='';
  loadQuestions();
}
loadQuestions();
</script>
{% endblock %}"""

files['templates/netplus.html'] = r"""{% extends 'base.html' %}
{% block title %}Network+ Study Guide{% endblock %}
{% block content %}
<div class="container">
  <div class="section-header">
    <h1>🌐 Network+ Study Guide <span class="badge badge-blue">N10-009</span></h1>
    <p>Comprehensive review organized by exam domain.</p>
    <div style="margin-top:1rem;display:flex;gap:.75rem;flex-wrap:wrap;">
      <a href="/netplus/test" class="btn btn-primary">✏️ Take Practice Test</a>
      <a href="/vlsm" class="btn btn-outline">🧮 VLSM Practice</a>
      <a href="/cli" class="btn btn-outline">💻 CLI Simulator</a>
    </div>
  </div>

  <div class="card" style="margin-bottom:2rem;">
    <h2>🔢 OSI Model</h2>
    <p style="margin-bottom:1rem;"><strong>Mnemonic: "Please Do Not Throw Sausage Pizza Away"</strong></p>
    <div style="display:grid;gap:.5rem;">
      <div style="display:grid;grid-template-columns:40px 140px 1fr 1fr;gap:1rem;align-items:center;padding:.75rem;background:rgba(255,255,255,.03);border-radius:8px;border-left:3px solid var(--accent);font-weight:700;font-size:.8rem;color:var(--muted);">
        <span>#</span><span>Layer</span><span>Protocols</span><span>Function</span>
      </div>
      <div style="display:grid;grid-template-columns:40px 140px 1fr 1fr;gap:1rem;align-items:center;padding:.75rem;background:rgba(255,255,255,.03);border-radius:8px;border-left:3px solid var(--accent);"><div style="font-weight:800;font-size:1.25rem;color:var(--accent);">7</div><div style="font-weight:700;">Application</div><div style="font-size:.8rem;font-family:monospace;color:#93c5fd;">HTTP, FTP, DNS, SMTP, DHCP</div><div style="font-size:.8rem;color:var(--muted);">User-facing protocols</div></div>
      <div style="display:grid;grid-template-columns:40px 140px 1fr 1fr;gap:1rem;align-items:center;padding:.75rem;background:rgba(255,255,255,.03);border-radius:8px;border-left:3px solid var(--accent);"><div style="font-weight:800;font-size:1.25rem;color:var(--accent);">6</div><div style="font-weight:700;">Presentation</div><div style="font-size:.8rem;font-family:monospace;color:#93c5fd;">SSL/TLS, JPEG, ASCII</div><div style="font-size:.8rem;color:var(--muted);">Encryption, formatting</div></div>
      <div style="display:grid;grid-template-columns:40px 140px 1fr 1fr;gap:1rem;align-items:center;padding:.75rem;background:rgba(255,255,255,.03);border-radius:8px;border-left:3px solid var(--accent);"><div style="font-weight:800;font-size:1.25rem;color:var(--accent);">5</div><div style="font-weight:700;">Session</div><div style="font-size:.8rem;font-family:monospace;color:#93c5fd;">NetBIOS, RPC</div><div style="font-size:.8rem;color:var(--muted);">Session management</div></div>
      <div style="display:grid;grid-template-columns:40px 140px 1fr 1fr;gap:1rem;align-items:center;padding:.75rem;background:rgba(255,255,255,.03);border-radius:8px;border-left:3px solid var(--accent);"><div style="font-weight:800;font-size:1.25rem;color:var(--accent);">4</div><div style="font-weight:700;">Transport</div><div style="font-size:.8rem;font-family:monospace;color:#93c5fd;">TCP, UDP</div><div style="font-size:.8rem;color:var(--muted);">End-to-end delivery, ports</div></div>
      <div style="display:grid;grid-template-columns:40px 140px 1fr 1fr;gap:1rem;align-items:center;padding:.75rem;background:rgba(255,255,255,.03);border-radius:8px;border-left:3px solid var(--accent);"><div style="font-weight:800;font-size:1.25rem;color:var(--accent);">3</div><div style="font-weight:700;">Network</div><div style="font-size:.8rem;font-family:monospace;color:#93c5fd;">IP, ICMP, OSPF, BGP</div><div style="font-size:.8rem;color:var(--muted);">Logical addressing, routing</div></div>
      <div style="display:grid;grid-template-columns:40px 140px 1fr 1fr;gap:1rem;align-items:center;padding:.75rem;background:rgba(255,255,255,.03);border-radius:8px;border-left:3px solid var(--accent);"><div style="font-weight:800;font-size:1.25rem;color:var(--accent);">2</div><div style="font-weight:700;">Data Link</div><div style="font-size:.8rem;font-family:monospace;color:#93c5fd;">Ethernet, 802.11, ARP</div><div style="font-size:.8rem;color:var(--muted);">MAC addressing, switches</div></div>
      <div style="display:grid;grid-template-columns:40px 140px 1fr 1fr;gap:1rem;align-items:center;padding:.75rem;background:rgba(255,255,255,.03);border-radius:8px;border-left:3px solid var(--accent);"><div style="font-weight:800;font-size:1.25rem;color:var(--accent);">1</div><div style="font-weight:700;">Physical</div><div style="font-size:.8rem;font-family:monospace;color:#93c5fd;">Cables, hubs, repeaters</div><div style="font-size:.8rem;color:var(--muted);">Bits, electrical signals</div></div>
    </div>
  </div>

  <div class="card" style="margin-bottom:2rem;">
    <h2>🚪 Key Port Numbers</h2>
    <div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:.5rem;">
      <div style="display:flex;justify-content:space-between;padding:.5rem .75rem;background:rgba(255,255,255,.03);border-radius:6px;font-size:.8rem;"><span style="font-family:monospace;font-weight:700;color:#f59e0b;">20/21</span><span class="badge badge-blue" style="font-size:.65rem;">TCP</span><span>FTP</span></div>
      <div style="display:flex;justify-content:space-between;padding:.5rem .75rem;background:rgba(255,255,255,.03);border-radius:6px;font-size:.8rem;"><span style="font-family:monospace;font-weight:700;color:#f59e0b;">22</span><span class="badge badge-blue" style="font-size:.65rem;">TCP</span><span>SSH</span></div>
      <div style="display:flex;justify-content:space-between;padding:.5rem .75rem;background:rgba(255,255,255,.03);border-radius:6px;font-size:.8rem;"><span style="font-family:monospace;font-weight:700;color:#f59e0b;">23</span><span class="badge badge-blue" style="font-size:.65rem;">TCP</span><span>Telnet</span></div>
      <div style="display:flex;justify-content:space-between;padding:.5rem .75rem;background:rgba(255,255,255,.03);border-radius:6px;font-size:.8rem;"><span style="font-family:monospace;font-weight:700;color:#f59e0b;">25</span><span class="badge badge-blue" style="font-size:.65rem;">TCP</span><span>SMTP</span></div>
      <div style="display:flex;justify-content:space-between;padding:.5rem .75rem;background:rgba(255,255,255,.03);border-radius:6px;font-size:.8rem;"><span style="font-family:monospace;font-weight:700;color:#f59e0b;">53</span><span class="badge badge-green" style="font-size:.65rem;">TCP/UDP</span><span>DNS</span></div>
      <div style="display:flex;justify-content:space-between;padding:.5rem .75rem;background:rgba(255,255,255,.03);border-radius:6px;font-size:.8rem;"><span style="font-family:monospace;font-weight:700;color:#f59e0b;">67/68</span><span class="badge badge-blue" style="font-size:.65rem;">UDP</span><span>DHCP</span></div>
      <div style="display:flex;justify-content:space-between;padding:.5rem .75rem;background:rgba(255,255,255,.03);border-radius:6px;font-size:.8rem;"><span style="font-family:monospace;font-weight:700;color:#f59e0b;">69</span><span class="badge badge-blue" style="font-size:.65rem;">UDP</span><span>TFTP</span></div>
      <div style="display:flex;justify-content:space-between;padding:.5rem .75rem;background:rgba(255,255,255,.03);border-radius:6px;font-size:.8rem;"><span style="font-family:monospace;font-weight:700;color:#f59e0b;">80</span><span class="badge badge-blue" style="font-size:.65rem;">TCP</span><span>HTTP</span></div>
      <div style="display:flex;justify-content:space-between;padding:.5rem .75rem;background:rgba(255,255,255,.03);border-radius:6px;font-size:.8rem;"><span style="font-family:monospace;font-weight:700;color:#f59e0b;">110</span><span class="badge badge-blue" style="font-size:.65rem;">TCP</span><span>POP3</span></div>
      <div style="display:flex;justify-content:space-between;padding:.5rem .75rem;background:rgba(255,255,255,.03);border-radius:6px;font-size:.8rem;"><span style="font-family:monospace;font-weight:700;color:#f59e0b;">123</span><span class="badge badge-blue" style="font-size:.65rem;">UDP</span><span>NTP</span></div>
      <div style="display:flex;justify-content:space-between;padding:.5rem .75rem;background:rgba(255,255,255,.03);border-radius:6px;font-size:.8rem;"><span style="font-family:monospace;font-weight:700;color:#f59e0b;">143</span><span class="badge badge-blue" style="font-size:.65rem;">TCP</span><span>IMAP</span></div>
      <div style="display:flex;justify-content:space-between;padding:.5rem .75rem;background:rgba(255,255,255,.03);border-radius:6px;font-size:.8rem;"><span style="font-family:monospace;font-weight:700;color:#f59e0b;">161/162</span><span class="badge badge-blue" style="font-size:.65rem;">UDP</span><span>SNMP</span></div>
      <div style="display:flex;justify-content:space-between;padding:.5rem .75rem;background:rgba(255,255,255,.03);border-radius:6px;font-size:.8rem;"><span style="font-family:monospace;font-weight:700;color:#f59e0b;">443</span><span class="badge badge-blue" style="font-size:.65rem;">TCP</span><span>HTTPS</span></div>
      <div style="display:flex;justify-content:space-between;padding:.5rem .75rem;background:rgba(255,255,255,.03);border-radius:6px;font-size:.8rem;"><span style="font-family:monospace;font-weight:700;color:#f59e0b;">3389</span><span class="badge badge-blue" style="font-size:.65rem;">TCP</span><span>RDP</span></div>
    </div>
  </div>

  <div class="grid-2">
    <div class="card">
      <h2>📊 IP Classes & Private Ranges</h2>
      <div style="display:flex;flex-direction:column;gap:.5rem;margin-bottom:1rem;">
        <div style="padding:.6rem;background:rgba(255,255,255,.04);border-radius:6px;font-size:.8rem;display:flex;justify-content:space-between;"><span style="color:var(--accent);font-weight:700;">Class A</span><span>1–126</span><span>/8 (255.0.0.0)</span><span style="color:#22c55e;">16M hosts</span></div>
        <div style="padding:.6rem;background:rgba(255,255,255,.04);border-radius:6px;font-size:.8rem;display:flex;justify-content:space-between;"><span style="color:var(--accent);font-weight:700;">Class B</span><span>128–191</span><span>/16 (255.255.0.0)</span><span style="color:#22c55e;">65K hosts</span></div>
        <div style="padding:.6rem;background:rgba(255,255,255,.04);border-radius:6px;font-size:.8rem;display:flex;justify-content:space-between;"><span style="color:var(--accent);font-weight:700;">Class C</span><span>192–223</span><span>/24 (255.255.255.0)</span><span style="color:#22c55e;">254 hosts</span></div>
      </div>
      <h3>Private Ranges (RFC 1918)</h3>
      <div style="display:flex;flex-direction:column;gap:.35rem;">
        <span class="tag">10.0.0.0/8</span>
        <span class="tag">172.16.0.0/12</span>
        <span class="tag">192.168.0.0/16</span>
        <span class="tag">169.254.0.0/16 (APIPA)</span>
        <span class="tag">127.0.0.1 (Loopback)</span>
      </div>
    </div>
    <div class="card">
      <h2>🔒 Security Quick Reference</h2>
      <div style="display:flex;flex-direction:column;gap:.5rem;font-size:.875rem;">
        <div style="padding:.5rem;background:rgba(239,68,68,.08);border-radius:6px;"><strong style="color:#ef4444;">ARP Spoofing</strong> — Fake ARP replies for MITM attacks</div>
        <div style="padding:.5rem;background:rgba(239,68,68,.08);border-radius:6px;"><strong style="color:#ef4444;">MAC Flooding</strong> — Overflow CAM table, force hub behavior</div>
        <div style="padding:.5rem;background:rgba(239,68,68,.08);border-radius:6px;"><strong style="color:#ef4444;">VLAN Hopping</strong> — Double tagging to access other VLANs</div>
        <div style="padding:.5rem;background:rgba(34,197,94,.08);border-radius:6px;"><strong style="color:#22c55e;">Port Security</strong> — Limit MACs per port</div>
        <div style="padding:.5rem;background:rgba(34,197,94,.08);border-radius:6px;"><strong style="color:#22c55e;">DHCP Snooping</strong> — Block rogue DHCP on untrusted ports</div>
        <div style="padding:.5rem;background:rgba(34,197,94,.08);border-radius:6px;"><strong style="color:#22c55e;">802.1X</strong> — Port-based NAC authentication</div>
        <div style="padding:.5rem;background:rgba(34,197,94,.08);border-radius:6px;"><strong style="color:#22c55e;">Dynamic ARP Inspection</strong> — Validate ARP against DHCP table</div>
      </div>
    </div>
  </div>
</div>
{% endblock %}"""

files['templates/vlsm.html'] = r"""{% extends 'base.html' %}
{% block title %}VLSM Practice{% endblock %}
{% block extra_head %}
<style>
  input[type=text],input[type=number]{background:var(--card);border:1px solid var(--border);border-radius:8px;padding:.6rem .9rem;color:var(--text);font-size:.875rem;width:100%;outline:none;}
  input:focus{border-color:var(--accent);}
  .result-row{display:grid;grid-template-columns:80px 180px 180px 150px 150px 150px 100px;gap:.5rem;padding:.7rem 1rem;align-items:center;font-size:.8rem;}
  .subnet-tag{background:rgba(79,142,247,.15);border:1px solid rgba(79,142,247,.3);color:var(--accent);padding:.3rem .6rem;border-radius:99px;font-size:.8rem;display:inline-flex;align-items:center;gap:.25rem;}
</style>
{% endblock %}
{% block content %}
<div class="container" style="max-width:1100px;">
  <div class="section-header">
    <h1>🧮 VLSM Practice</h1>
    <p>Variable Length Subnet Masking — allocate subnets of different sizes from a parent network.</p>
  </div>
  <div style="display:grid;grid-template-columns:320px 1fr;gap:2rem;align-items:start;">
    <div class="card">
      <h3>Configure Network</h3>
      <div style="display:flex;flex-direction:column;gap:1rem;margin-top:1rem;">
        <div><label style="font-size:.8rem;color:var(--muted);display:block;margin-bottom:.35rem;">Parent Network</label><input type="text" id="network-ip" value="192.168.10.0"></div>
        <div><label style="font-size:.8rem;color:var(--muted);display:block;margin-bottom:.35rem;">Prefix Length</label><input type="number" id="prefix" value="24" min="16" max="30"></div>
        <div>
          <label style="font-size:.8rem;color:var(--muted);display:block;margin-bottom:.5rem;">Subnets Needed (hosts each)</label>
          <div id="subnet-tags" style="display:flex;flex-wrap:wrap;gap:.35rem;margin-bottom:.5rem;min-height:36px;"></div>
          <div style="display:flex;gap:.5rem;">
            <input type="number" id="new-subnet" placeholder="Hosts needed" min="1" style="flex:1;">
            <button onclick="addSubnet()" class="btn btn-primary">+ Add</button>
          </div>
        </div>
        <button onclick="calculate()" class="btn btn-primary">Calculate Subnets</button>
        <button onclick="loadExample()" class="btn btn-outline">Load Example</button>
        <button onclick="clearAll()" class="btn btn-outline" style="color:var(--danger);">Clear All</button>
      </div>
    </div>
    <div>
      <div id="results-area" style="display:none;">
        <h2 style="margin-bottom:1rem;">Results</h2>
        <div class="card" style="padding:0;overflow:hidden;">
          <div class="result-row" style="background:rgba(79,142,247,.12);font-weight:600;font-size:.75rem;color:var(--muted);">
            <span>Hosts</span><span>Subnet</span><span>Mask</span><span>First Host</span><span>Last Host</span><span>Broadcast</span><span>Usable</span>
          </div>
          <div id="results-body"></div>
        </div>
        <div style="margin-top:1.5rem;"><h3 style="margin-bottom:.75rem;">Address Space Visualization</h3><div class="card" style="padding:1rem;"><div id="viz-bars" style="display:flex;flex-direction:column;gap:.4rem;"></div></div></div>
      </div>
      <div id="empty-state" class="card" style="text-align:center;padding:3rem;color:var(--muted);"><div style="font-size:2.5rem;margin-bottom:.75rem;">🧮</div><p>Add subnets and click Calculate</p></div>
    </div>
  </div>
  <div class="card" style="margin-top:2rem;">
    <h2>📖 VLSM Quick Reference</h2>
    <div class="grid-2" style="margin-top:1rem;">
      <div><h3>Steps</h3><ol style="color:#94a3b8;font-size:.875rem;padding-left:1.25rem;display:flex;flex-direction:column;gap:.5rem;"><li>Sort subnets largest to smallest</li><li>Find next power of 2 ≥ hosts + 2</li><li>Prefix = 32 - log₂(block size)</li><li>Align to block boundaries</li><li>Allocate contiguously</li></ol></div>
      <div><h3>Powers of 2</h3><div style="display:flex;flex-wrap:wrap;gap:.35rem;">
        <span style="background:rgba(255,255,255,.06);padding:.25rem .5rem;border-radius:4px;font-family:monospace;font-size:.75rem;">2^1=<strong style="color:var(--accent);">2</strong></span>
        <span style="background:rgba(255,255,255,.06);padding:.25rem .5rem;border-radius:4px;font-family:monospace;font-size:.75rem;">2^2=<strong style="color:var(--accent);">4</strong></span>
        <span style="background:rgba(255,255,255,.06);padding:.25rem .5rem;border-radius:4px;font-family:monospace;font-size:.75rem;">2^3=<strong style="color:var(--accent);">8</strong></span>
        <span style="background:rgba(255,255,255,.06);padding:.25rem .5rem;border-radius:4px;font-family:monospace;font-size:.75rem;">2^4=<strong style="color:var(--accent);">16</strong></span>
        <span style="background:rgba(255,255,255,.06);padding:.25rem .5rem;border-radius:4px;font-family:monospace;font-size:.75rem;">2^5=<strong style="color:var(--accent);">32</strong></span>
        <span style="background:rgba(255,255,255,.06);padding:.25rem .5rem;border-radius:4px;font-family:monospace;font-size:.75rem;">2^6=<strong style="color:var(--accent);">64</strong></span>
        <span style="background:rgba(255,255,255,.06);padding:.25rem .5rem;border-radius:4px;font-family:monospace;font-size:.75rem;">2^7=<strong style="color:var(--accent);">128</strong></span>
        <span style="background:rgba(255,255,255,.06);padding:.25rem .5rem;border-radius:4px;font-family:monospace;font-size:.75rem;">2^8=<strong style="color:var(--accent);">256</strong></span>
      </div></div>
    </div>
  </div>
</div>
<script>
let subnets=[];
function addSubnet(){const v=parseInt(document.getElementById('new-subnet').value);if(!v||v<1)return;subnets.push(v);document.getElementById('new-subnet').value='';renderTags();}
document.getElementById('new-subnet').addEventListener('keydown',e=>{if(e.key==='Enter')addSubnet();});
function renderTags(){const d=document.getElementById('subnet-tags');d.innerHTML='';subnets.forEach((s,i)=>{const t=document.createElement('span');t.className='subnet-tag';t.innerHTML=s+' hosts <span onclick="removeSubnet('+i+')" style="cursor:pointer;opacity:.7;">✕</span>';d.appendChild(t);});}
function removeSubnet(i){subnets.splice(i,1);renderTags();}
function clearAll(){subnets=[];renderTags();document.getElementById('results-area').style.display='none';document.getElementById('empty-state').style.display='block';}
function loadExample(){document.getElementById('network-ip').value='192.168.1.0';document.getElementById('prefix').value='24';subnets=[50,25,10,5,2];renderTags();calculate();}
async function calculate(){
  if(subnets.length===0)return;
  const res=await fetch('/api/vlsm',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({network:document.getElementById('network-ip').value,prefix:document.getElementById('prefix').value,subnets})});
  const data=await res.json();
  document.getElementById('empty-state').style.display='none';
  document.getElementById('results-area').style.display='block';
  const body=document.getElementById('results-body');
  const colors=['#4f8ef7','#22c55e','#f59e0b','#a78bfa','#ef4444','#06b6d4'];
  body.innerHTML='';
  data.forEach((r,i)=>{
    const row=document.createElement('div');row.className='result-row';row.style.cssText='border-top:1px solid var(--border);border-left:4px solid '+colors[i%colors.length];
    row.innerHTML='<span class="badge badge-blue">'+r.hosts_requested+'</span><span style="font-family:monospace;color:'+colors[i%colors.length]+';font-weight:700;">'+r.subnet+'</span><span style="font-family:monospace;font-size:.75rem;">'+r.mask+'</span><span style="font-family:monospace;color:#22c55e;font-size:.75rem;">'+r.first_host+'</span><span style="font-family:monospace;color:#22c55e;font-size:.75rem;">'+r.last_host+'</span><span style="font-family:monospace;color:#ef4444;font-size:.75rem;">'+r.broadcast+'</span><span class="badge badge-green">'+r.usable_hosts+'</span>';
    body.appendChild(row);
  });
  const vizBars=document.getElementById('viz-bars');vizBars.innerHTML='';
  const total=data.reduce((s,r)=>s+r.usable_hosts+2,0);
  data.forEach((r,i)=>{const bs=r.usable_hosts+2;const pct=Math.max(bs/total*100,4);const bar=document.createElement('div');bar.style.cssText='display:flex;align-items:center;gap:.75rem;';bar.innerHTML='<div style="width:130px;font-family:monospace;font-size:.75rem;color:'+colors[i%colors.length]+';flex-shrink:0;">'+r.subnet+'</div><div style="flex:1;background:rgba(255,255,255,.06);border-radius:4px;height:28px;overflow:hidden;"><div style="width:'+pct+'%;height:100%;background:'+colors[i%colors.length]+';border-radius:4px;display:flex;align-items:center;padding-left:8px;font-size:.7rem;font-weight:600;">'+r.hosts_requested+' hosts</div></div><div style="font-size:.75rem;color:var(--muted);width:60px;text-align:right;">'+bs+' addrs</div>';vizBars.appendChild(bar);});
}
</script>
{% endblock %}"""

files['templates/cli.html'] = r"""{% extends 'base.html' %}
{% block title %}CLI Simulator{% endblock %}
{% block extra_head %}
<style>
  #terminal{background:#0d1117;border:1px solid #30363d;border-radius:10px;font-family:'Courier New',monospace;font-size:.875rem;height:520px;overflow-y:auto;padding:1rem;display:flex;flex-direction:column;}
  .term-line{margin:1px 0;white-space:pre-wrap;word-break:break-all;}
  .term-prompt{color:#22c55e;}.term-output{color:#c9d1d9;}.term-error{color:#ef4444;}.term-info{color:#58a6ff;}.term-success{color:#56d364;}.term-warning{color:#f0883e;}
  #cmd-input{background:transparent;border:none;color:#22c55e;font-family:'Courier New',monospace;font-size:.875rem;flex:1;outline:none;}
  #input-line{display:flex;align-items:center;gap:.25rem;margin-top:2px;}
  .cmd-chip{display:inline-flex;padding:.2rem .5rem;background:rgba(88,166,255,.1);color:#58a6ff;border-radius:4px;font-size:.75rem;font-family:monospace;cursor:pointer;border:1px solid rgba(88,166,255,.2);}
  .cmd-chip:hover{background:rgba(88,166,255,.2);}
</style>
{% endblock %}
{% block content %}
<div class="container" style="max-width:1100px;">
  <div class="section-header">
    <h1>💻 Cisco IOS CLI Simulator</h1>
    <p>Practice router and switch configuration commands. Type <strong>help</strong> for available commands.</p>
  </div>
  <div style="display:grid;grid-template-columns:1fr 280px;gap:1.5rem;align-items:start;">
    <div>
      <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:.75rem;">
        <div style="display:flex;align-items:center;gap:.75rem;">
          <div style="display:flex;gap:.4rem;"><div style="width:12px;height:12px;border-radius:50%;background:#ef4444;"></div><div style="width:12px;height:12px;border-radius:50%;background:#f59e0b;"></div><div style="width:12px;height:12px;border-radius:50%;background:#22c55e;"></div></div>
          <span style="font-size:.8rem;color:var(--muted);">Router1</span>
        </div>
        <div style="display:flex;gap:.5rem;align-items:center;">
          <span id="mode-badge" style="padding:.3rem .75rem;border-radius:6px;font-size:.8rem;font-weight:600;font-family:monospace;background:rgba(34,197,94,.15);color:#22c55e;">USER EXEC</span>
          <button onclick="resetTerminal()" class="btn btn-outline" style="font-size:.75rem;padding:.3rem .7rem;">Reset</button>
        </div>
      </div>
      <div id="terminal">
        <div class="term-line term-info">Cisco IOS Study Simulator — Type 'help' for commands</div>
        <div class="term-line"> </div>
        <div id="output"></div>
        <div id="input-line"><span class="term-prompt" id="prompt">Router1&gt;</span><input type="text" id="cmd-input" autofocus autocomplete="off" spellcheck="false" placeholder="Enter command..."></div>
      </div>
      <div style="margin-top:1rem;"><div style="font-size:.75rem;color:var(--muted);margin-bottom:.5rem;">Quick Commands:</div><div style="display:flex;flex-wrap:wrap;gap:.35rem;" id="quick-cmds"></div></div>
    </div>
    <div>
      <div class="card" style="margin-bottom:1rem;">
        <h3>Modes</h3>
        <div style="display:flex;flex-direction:column;gap:.5rem;margin-top:.75rem;font-size:.8rem;">
          <div style="padding:.5rem;border-radius:6px;background:rgba(34,197,94,.1);border-left:3px solid #22c55e;"><strong>User EXEC</strong> — Router&gt;</div>
          <div style="padding:.5rem;border-radius:6px;background:rgba(239,68,68,.1);border-left:3px solid #ef4444;"><strong>Privileged</strong> — Router#</div>
          <div style="padding:.5rem;border-radius:6px;background:rgba(79,142,247,.1);border-left:3px solid var(--accent);"><strong>Global Config</strong> — Router(config)#</div>
          <div style="padding:.5rem;border-radius:6px;background:rgba(245,158,11,.1);border-left:3px solid #f59e0b;"><strong>Interface</strong> — Router(config-if)#</div>
          <div style="padding:.5rem;border-radius:6px;background:rgba(167,139,250,.1);border-left:3px solid #a78bfa;"><strong>VLAN</strong> — Switch(config-vlan)#</div>
        </div>
      </div>
      <div class="card">
        <h3>Scenarios</h3>
        <div style="display:flex;flex-direction:column;gap:.5rem;margin-top:.75rem;">
          <button onclick="loadScenario('basic')" class="btn btn-outline" style="font-size:.8rem;">🖧 Basic Router Setup</button>
          <button onclick="loadScenario('vlan')" class="btn btn-outline" style="font-size:.8rem;">🔀 VLAN Config</button>
          <button onclick="loadScenario('ospf')" class="btn btn-outline" style="font-size:.8rem;">🗺️ OSPF Setup</button>
          <button onclick="loadScenario('acl')" class="btn btn-outline" style="font-size:.8rem;">🔒 ACL Config</button>
        </div>
      </div>
    </div>
  </div>
</div>
<script>
let mode='user',currentIf='',hostname='Router1';
let state={hostname:'Router1',interfaces:{'GigabitEthernet0/0':{ip:null,mask:null,shutdown:true,description:''},'GigabitEthernet0/1':{ip:null,mask:null,shutdown:true,description:''},'Loopback0':{ip:null,mask:null,shutdown:false,description:''}},vlans:{1:{name:'default',active:true}},routes:[],enable_secret:null};
const PROMPTS={user:()=>state.hostname+'>',priv:()=>state.hostname+'#',config:()=>state.hostname+'(config)#',if:()=>state.hostname+'(config-if)#',vlan:()=>state.hostname+'(config-vlan)#',router:()=>state.hostname+'(config-router)#'};
const QUICK={user:['enable','show ip route','show interfaces','ping 8.8.8.8'],priv:['configure terminal','show ip route','show ip interface brief','show running-config','show vlan','disable'],config:['interface GigabitEthernet0/0','hostname Router1','ip route 0.0.0.0 0.0.0.0 192.168.1.1','router ospf 1','vlan 10','exit'],if:['ip address 192.168.1.1 255.255.255.0','no shutdown','shutdown','description LAN','exit'],vlan:['name Management','state active','exit'],router:['network 192.168.1.0 0.0.0.255 area 0','router-id 1.1.1.1','exit']};
function updatePrompt(){document.getElementById('prompt').textContent=PROMPTS[mode]();const badges={user:'USER EXEC',priv:'PRIVILEGED',config:'GLOBAL CONFIG',if:'INTERFACE',vlan:'VLAN',router:'ROUTER'};const colors={user:'rgba(34,197,94,.15)',priv:'rgba(239,68,68,.15)',config:'rgba(79,142,247,.15)',if:'rgba(245,158,11,.15)',vlan:'rgba(167,139,250,.15)',router:'rgba(6,182,212,.15)'};const tc={user:'#22c55e',priv:'#ef4444',config:'#58a6ff',if:'#f59e0b',vlan:'#a78bfa',router:'#06b6d4'};const b=document.getElementById('mode-badge');b.textContent=badges[mode];b.style.background=colors[mode];b.style.color=tc[mode];const qc=document.getElementById('quick-cmds');qc.innerHTML='';(QUICK[mode]||[]).forEach(cmd=>{const c=document.createElement('span');c.className='cmd-chip';c.textContent=cmd;c.onclick=()=>{document.getElementById('cmd-input').value=cmd;document.getElementById('cmd-input').focus();};qc.appendChild(c);});}
function print(text,cls='term-output'){const out=document.getElementById('output');const line=document.createElement('div');line.className='term-line '+cls;line.textContent=text;out.appendChild(line);document.getElementById('terminal').scrollTop=99999;}
function printCmd(cmd){const out=document.getElementById('output');const line=document.createElement('div');line.className='term-line';line.innerHTML='<span class="term-prompt">'+PROMPTS[mode]()+' </span><span style="color:#e6edf3;">'+cmd+'</span>';out.appendChild(line);}
function processCommand(raw){const cmd=raw.trim();if(!cmd)return;printCmd(cmd);const parts=cmd.split(/\s+/);const c=parts[0].toLowerCase();
  if(c==='help'||c==='?'){showHelp();updatePrompt();return;}
  if(c==='exit'||c==='end'){handleExit();updatePrompt();return;}
  if(c==='cls'||c==='clear'){document.getElementById('output').innerHTML='';updatePrompt();return;}
  switch(mode){case 'user':processUser(c,parts);break;case 'priv':processPriv(c,parts);break;case 'config':processConfig(c,parts,parts.slice(1).join(' '));break;case 'if':processIf(c,parts,parts.slice(1).join(' '));break;case 'vlan':processVlan(c,parts.slice(1).join(' '));break;case 'router':processRouter(c,parts.slice(1).join(' '));break;}
  updatePrompt();}
function processUser(c,p){if(c==='enable'){mode='priv';print('% Password skipped in simulator. Entering Privileged EXEC.','term-warning');return;}if(c==='show'){handleShow(p.slice(1));return;}if(c==='ping'){handlePing(p.slice(1).join(' '));return;}print('% Unrecognized command: "'+c+'". Use help.','term-error');}
function processPriv(c,p){if((c==='configure'&&p[1]&&p[1].startsWith('t'))||c==='conf'){mode='config';print('Enter configuration commands. End with CNTL/Z.','term-info');return;}if(c==='show'){handleShow(p.slice(1));return;}if(c==='ping'){handlePing(p.slice(1).join(' '));return;}if(c==='disable'){mode='user';return;}if(c==='write'||c==='copy'){print('Building configuration... [OK]','term-success');return;}print('% Unrecognized command: "'+c+'"','term-error');}
function processConfig(c,p,rest){if(c==='hostname'&&p[1]){state.hostname=p[1];print('Hostname set to: '+p[1],'term-success');return;}if((c==='interface'||c==='int')&&p[1]){const name=normalizeIf(p.slice(1).join(' '));if(!state.interfaces[name])state.interfaces[name]={ip:null,mask:null,shutdown:true,description:''};currentIf=name;mode='if';return;}if(c==='ip'&&p[1]==='route'&&p.length>=5){state.routes.push({network:p[2],mask:p[3],nexthop:p[4]});print('Static route added: '+p[2]+' via '+p[4],'term-success');return;}if(c==='router'){mode='router';print('Router config mode.','term-info');return;}if(c==='vlan'&&p[1]){const id=parseInt(p[1]);if(!state.vlans[id])state.vlans[id]={name:'VLAN'+id,active:true};currentIf='vlan'+id;mode='vlan';return;}if(c==='no'){print('Negated: '+rest,'term-info');return;}if(c==='enable'&&p[1]==='secret'){state.enable_secret=p[2];print('Enable secret set.','term-success');return;}if(c==='access-list'){print('ACL entry: access-list '+rest,'term-success');return;}print('% Config command noted (not fully simulated): '+c,'term-warning');}
function processIf(c,p,rest){const iface=state.interfaces[currentIf];if(!iface)return;if(c==='ip'&&p[1]==='address'&&p.length>=4){iface.ip=p[2];iface.mask=p[3];print('IP set: '+p[2]+' '+p[3],'term-success');return;}if(c==='no'&&p[1]==='shutdown'){iface.shutdown=false;print('%LINK-5-CHANGED: Interface '+currentIf+', changed state to up','term-success');return;}if(c==='shutdown'){iface.shutdown=true;print('%LINK-5-CHANGED: Interface '+currentIf+', changed state to administratively down','term-warning');return;}if(c==='description'){iface.description=rest;print('Description set.','term-success');return;}if(c==='switchport'){print('Switchport: '+rest,'term-success');return;}if(c==='encapsulation'){print('Encapsulation: '+rest,'term-success');return;}print('% Interface command noted: '+c,'term-warning');}
function processVlan(c,rest){const parts=rest.split(' ');const id=parseInt(currentIf.replace('vlan',''));const v=state.vlans[id];if(!v)return;if(c==='name'){v.name=rest;print('VLAN '+id+' named "'+rest+'"','term-success');return;}if(c==='state'){v.active=(rest==='active');print('VLAN '+id+' state: '+rest,'term-success');return;}print('% VLAN command noted: '+c,'term-info');}
function processRouter(c,rest){if(c==='network'){print('Network '+rest+' added.','term-success');return;}if(c==='router-id'){print('Router ID: '+rest,'term-success');return;}if(c==='passive-interface'){print('Passive: '+rest,'term-success');return;}print('% Router config: '+c,'term-info');}
function handleExit(){const prev={if:'config',vlan:'config',router:'config',config:'priv',priv:'user'};if(mode==='user'){print('Use logout to disconnect.','term-info');return;}mode=prev[mode]||'user';}
function handleShow(args){const sub=args[0]?.toLowerCase();if(sub==='ip'&&args[1]==='route'){print('Codes: C-connected, S-static, O-OSPF','term-info');Object.entries(state.interfaces).forEach(([n,i])=>{if(i.ip&&!i.shutdown)print('C    '+i.ip+' directly connected, '+n);});state.routes.forEach(r=>print('S    '+r.network+' via '+r.nexthop));return;}if(sub==='ip'&&args[1]==='interface'&&args[2]==='brief'){print('Interface              IP-Address      Status','term-info');Object.entries(state.interfaces).forEach(([n,i])=>print(n.padEnd(22)+(i.ip||'unassigned').padEnd(16)+(i.shutdown?'admin down':'up')));return;}if(sub==='interfaces'){Object.entries(state.interfaces).forEach(([n,i])=>{print(n+' is '+(i.shutdown?'administratively down':'up'),'term-info');if(i.ip)print('  Internet address: '+i.ip);});return;}if(sub==='vlan'){print('VLAN  Name              Status','term-info');Object.entries(state.vlans).forEach(([id,v])=>print(String(id).padEnd(6)+v.name.padEnd(18)+(v.active?'active':'suspend')));return;}if(sub==='running-config'||sub==='run'){print('hostname '+state.hostname);Object.entries(state.interfaces).forEach(([n,i])=>{print('interface '+n);if(i.ip)print(' ip address '+i.ip+' '+i.mask);print(' '+(i.shutdown?'shutdown':'no shutdown'));});state.routes.forEach(r=>print('ip route '+r.network+' '+r.mask+' '+r.nexthop));print('end');return;}if(sub==='version'){print('Cisco IOS Study Simulator','term-info');print('Hostname: '+state.hostname);return;}print('% Unknown show subcommand. Try: ip route, ip interface brief, interfaces, vlan, running-config','term-error');}
function handlePing(dest){if(!dest){print('% Specify destination','term-error');return;}print('Sending 5 ICMP Echos to '+dest+':');print('!!!!!','term-success');print('Success rate 100% (5/5), round-trip 1/2/4 ms');}
function showHelp(){const h={user:['enable — enter privileged mode','show ip route','show interfaces','ping <ip>'],priv:['configure terminal','show running-config','show ip interface brief','copy running-config startup-config','disable'],config:['hostname <n>','interface <type/num>','ip route <net> <mask> <nexthop>','router ospf <pid>','vlan <id>'],if:['ip address <ip> <mask>','no shutdown','shutdown','description <text>'],vlan:['name <n>','state active|suspend'],router:['network <ip> <wildcard> area <n>','router-id <id>']};print('--- Available commands ---','term-info');(h[mode]||[]).forEach(x=>print('  '+x));print('  exit  |  help  |  cls');}
function normalizeIf(name){const m={'g0/0':'GigabitEthernet0/0','g0/1':'GigabitEthernet0/1','gi0/0':'GigabitEthernet0/0','gi0/1':'GigabitEthernet0/1','lo0':'Loopback0','loopback0':'Loopback0','gigabitethernet0/0':'GigabitEthernet0/0','gigabitethernet0/1':'GigabitEthernet0/1'};return m[name.toLowerCase().replace(/\s/,'')]||name;}
function resetTerminal(){mode='user';currentIf='';state={hostname:'Router1',interfaces:{'GigabitEthernet0/0':{ip:null,mask:null,shutdown:true,description:''},'GigabitEthernet0/1':{ip:null,mask:null,shutdown:true,description:''},'Loopback0':{ip:null,mask:null,shutdown:false,description:''}},vlans:{1:{name:'default',active:true}},routes:[],enable_secret:null};document.getElementById('output').innerHTML='';print('Terminal reset.','term-warning');updatePrompt();}
const SCENARIOS={basic:['-- Basic Router Setup --','Goal: Set hostname, configure interface, add default route','','  enable','  configure terminal','  hostname Corp-Router','  interface GigabitEthernet0/0','  ip address 192.168.1.1 255.255.255.0','  no shutdown','  exit','  ip route 0.0.0.0 0.0.0.0 192.168.1.254','  copy running-config startup-config'],vlan:['-- VLAN Configuration --','','  enable','  configure terminal','  vlan 10','  name Sales','  exit','  vlan 20','  name IT','  exit','  show vlan'],ospf:['-- OSPF Setup --','','  enable','  configure terminal','  interface GigabitEthernet0/0','  ip address 10.0.0.1 255.255.255.0','  no shutdown','  exit','  router ospf 1','  router-id 1.1.1.1','  network 10.0.0.0 0.0.0.255 area 0','  exit'],acl:['-- ACL Configuration --','','  enable','  configure terminal','  access-list 100 deny ip host 192.168.1.100 any','  access-list 100 permit ip any any','  interface GigabitEthernet0/0','  ip access-group 100 in','  exit']};
function loadScenario(name){document.getElementById('output').innerHTML='';const lines=SCENARIOS[name]||[];lines.forEach(l=>print(l,l.startsWith('  ')?'term-success':(l.startsWith('--')?'term-warning':'term-info')));print('Type the commands above to practice.','term-info');resetTerminal();}
document.getElementById('cmd-input').addEventListener('keydown',function(e){if(e.key==='Enter'){processCommand(this.value);this.value='';}});
updatePrompt();
</script>
{% endblock %}"""

files['templates/aws.html'] = r"""{% extends 'base.html' %}
{% block title %}AWS Cloud Practitioner Study Guide{% endblock %}
{% block content %}
<div class="container">
  <div class="section-header">
    <h1>☁️ AWS Cloud Practitioner <span class="badge" style="background:rgba(245,158,11,.2);color:#f59e0b;">CLF-C02</span></h1>
    <p>Study guide covering all exam domains.</p>
    <div style="margin-top:1rem;display:flex;gap:.75rem;flex-wrap:wrap;">
      <a href="/aws/test" class="btn" style="background:#d97706;color:white;">✏️ Practice Test</a>
      <a href="/vpc-builder" class="btn btn-outline">🏗️ VPC Builder</a>
    </div>
  </div>

  <div class="grid-2" style="margin-bottom:2rem;">
    <div class="card">
      <h2>☁️ Cloud Computing Benefits</h2>
      <ol style="color:#94a3b8;font-size:.875rem;padding-left:1.25rem;display:flex;flex-direction:column;gap:.4rem;">
        <li>Trade fixed expense for variable expense</li>
        <li>Benefit from economies of scale</li>
        <li>Stop guessing capacity</li>
        <li>Increase speed and agility</li>
        <li>Stop spending on data centers</li>
        <li>Go global in minutes</li>
      </ol>
    </div>
    <div class="card">
      <h2>🔒 Shared Responsibility</h2>
      <div style="background:rgba(239,68,68,.08);border:1px solid rgba(239,68,68,.2);border-radius:8px;padding:.75rem;margin-bottom:.75rem;font-size:.8rem;">
        <strong style="color:#ef4444;">AWS Manages:</strong> Physical hardware, data centers, hypervisor, global network
      </div>
      <div style="background:rgba(34,197,94,.08);border:1px solid rgba(34,197,94,.2);border-radius:8px;padding:.75rem;font-size:.8rem;">
        <strong style="color:#22c55e;">You Manage:</strong> Data, OS patching (EC2), IAM users/policies, security groups, app security
      </div>
    </div>
  </div>

  <div class="card" style="margin-bottom:2rem;">
    <h2>💻 Key Compute Services</h2>
    <div style="display:flex;flex-direction:column;gap:.5rem;">
      <div style="padding:.6rem .75rem;background:rgba(255,255,255,.03);border-radius:6px;font-size:.8rem;display:grid;grid-template-columns:160px 1fr;gap:.75rem;border-left:3px solid #f59e0b;"><strong style="color:#f59e0b;">EC2</strong><span style="color:#94a3b8;">Virtual machines. You manage OS. On-Demand, Reserved (up to 72% off), Spot (up to 90% off), Savings Plans.</span></div>
      <div style="padding:.6rem .75rem;background:rgba(255,255,255,.03);border-radius:6px;font-size:.8rem;display:grid;grid-template-columns:160px 1fr;gap:.75rem;border-left:3px solid #f97316;"><strong style="color:#f97316;">Lambda</strong><span style="color:#94a3b8;">Serverless. Run code without servers. Pay per 100ms execution. Max 15 min runtime. Event-driven.</span></div>
      <div style="padding:.6rem .75rem;background:rgba(255,255,255,.03);border-radius:6px;font-size:.8rem;display:grid;grid-template-columns:160px 1fr;gap:.75rem;border-left:3px solid #06b6d4;"><strong style="color:#06b6d4;">ECS / EKS</strong><span style="color:#94a3b8;">Containers. ECS = AWS-native Docker orchestration. EKS = managed Kubernetes. Fargate = serverless containers.</span></div>
      <div style="padding:.6rem .75rem;background:rgba(255,255,255,.03);border-radius:6px;font-size:.8rem;display:grid;grid-template-columns:160px 1fr;gap:.75rem;border-left:3px solid #22c55e;"><strong style="color:#22c55e;">Elastic Beanstalk</strong><span style="color:#94a3b8;">PaaS. Upload code, AWS handles deployment, scaling, health monitoring. Developers don't manage infrastructure.</span></div>
    </div>
  </div>

  <div class="grid-2" style="margin-bottom:2rem;">
    <div class="card">
      <h2>🗄️ Storage</h2>
      <div style="display:flex;flex-direction:column;gap:.5rem;font-size:.8rem;">
        <div><strong style="color:#22c55e;">S3</strong> — Object storage, unlimited, 11 9s durability, static web hosting</div>
        <div><strong style="color:#22c55e;">S3 Glacier</strong> — Archival, very low cost, retrieval minutes to hours</div>
        <div><strong style="color:#6366f1;">EBS</strong> — Block storage attached to EC2, persistent, single AZ</div>
        <div><strong style="color:#6366f1;">EFS</strong> — Shared NFS across multiple EC2 instances, multi-AZ</div>
        <div><strong style="color:#64748b;">Snow Family</strong> — Physical devices for offline data migration</div>
      </div>
    </div>
    <div class="card">
      <h2>🗃️ Databases</h2>
      <div style="display:flex;flex-direction:column;gap:.5rem;font-size:.8rem;">
        <div><strong style="color:#3b82f6;">RDS</strong> — Managed relational (MySQL, PostgreSQL, Oracle). Multi-AZ for HA.</div>
        <div><strong style="color:#3b82f6;">Aurora</strong> — AWS-native SQL, 5x MySQL performance. Serverless option.</div>
        <div><strong style="color:#f59e0b;">DynamoDB</strong> — Serverless NoSQL. Single-digit ms latency. Auto-scaling.</div>
        <div><strong style="color:#06b6d4;">ElastiCache</strong> — Managed Redis/Memcached. Sub-ms caching layer.</div>
        <div><strong style="color:#a78bfa;">Redshift</strong> — Petabyte data warehouse for analytics/BI.</div>
      </div>
    </div>
  </div>

  <div class="card" style="margin-bottom:2rem;">
    <h2>🌐 VPC & Networking</h2>
    <div style="display:flex;flex-direction:column;gap:.5rem;font-size:.8rem;">
      <div style="padding:.5rem;background:rgba(255,255,255,.03);border-radius:6px;display:grid;grid-template-columns:180px 1fr;gap:.75rem;"><strong style="color:var(--accent);">VPC</strong><span style="color:#94a3b8;">Virtual Private Cloud — your isolated network. Define IP ranges, subnets, route tables.</span></div>
      <div style="padding:.5rem;background:rgba(255,255,255,.03);border-radius:6px;display:grid;grid-template-columns:180px 1fr;gap:.75rem;"><strong style="color:var(--accent);">Internet Gateway</strong><span style="color:#94a3b8;">Enables bidirectional internet access for public subnets.</span></div>
      <div style="padding:.5rem;background:rgba(255,255,255,.03);border-radius:6px;display:grid;grid-template-columns:180px 1fr;gap:.75rem;"><strong style="color:var(--accent);">NAT Gateway</strong><span style="color:#94a3b8;">Allows private subnets to initiate outbound internet; blocks inbound from internet.</span></div>
      <div style="padding:.5rem;background:rgba(255,255,255,.03);border-radius:6px;display:grid;grid-template-columns:180px 1fr;gap:.75rem;"><strong style="color:var(--accent);">Security Groups</strong><span style="color:#94a3b8;">Stateful instance-level firewall. Default: deny all inbound, allow all outbound.</span></div>
      <div style="padding:.5rem;background:rgba(255,255,255,.03);border-radius:6px;display:grid;grid-template-columns:180px 1fr;gap:.75rem;"><strong style="color:var(--accent);">Network ACLs</strong><span style="color:#94a3b8;">Stateless subnet-level firewall. Evaluates every packet independently.</span></div>
      <div style="padding:.5rem;background:rgba(255,255,255,.03);border-radius:6px;display:grid;grid-template-columns:180px 1fr;gap:.75rem;"><strong style="color:var(--accent);">CloudFront</strong><span style="color:#94a3b8;">CDN with 400+ edge locations. Cache content near users. Integrate with WAF + Shield.</span></div>
      <div style="padding:.5rem;background:rgba(255,255,255,.03);border-radius:6px;display:grid;grid-template-columns:180px 1fr;gap:.75rem;"><strong style="color:var(--accent);">Direct Connect</strong><span style="color:#94a3b8;">Dedicated private link from on-premises to AWS. More reliable than VPN.</span></div>
    </div>
  </div>

  <div class="grid-2" style="margin-bottom:2rem;">
    <div class="card">
      <h2>📊 Monitoring</h2>
      <div style="display:flex;flex-direction:column;gap:.5rem;font-size:.8rem;">
        <div><strong style="color:#f59e0b;">CloudWatch</strong> — Metrics, logs, alarms, dashboards for all AWS services</div>
        <div><strong style="color:#f59e0b;">CloudTrail</strong> — API audit log: who did what, when, from where</div>
        <div><strong style="color:#f59e0b;">Config</strong> — Track resource configuration changes, compliance rules</div>
        <div><strong style="color:#f59e0b;">Trusted Advisor</strong> — Best-practice recommendations: cost, security, performance</div>
        <div><strong style="color:#f59e0b;">Cost Explorer</strong> — Visualize and forecast costs and usage</div>
      </div>
    </div>
    <div class="card">
      <h2>💰 Support Plans</h2>
      <div style="display:flex;flex-direction:column;gap:.4rem;font-size:.8rem;">
        <div style="display:grid;grid-template-columns:130px 80px 1fr;gap:.4rem;padding:.4rem;background:rgba(255,255,255,.03);border-radius:4px;"><strong style="color:#f59e0b;">Basic</strong><span class="badge badge-green">Free</span><span style="color:#94a3b8;">Docs, forums</span></div>
        <div style="display:grid;grid-template-columns:130px 80px 1fr;gap:.4rem;padding:.4rem;background:rgba(255,255,255,.03);border-radius:4px;"><strong style="color:#f59e0b;">Developer</strong><span class="badge badge-green">$29/mo</span><span style="color:#94a3b8;">Email support</span></div>
        <div style="display:grid;grid-template-columns:130px 80px 1fr;gap:.4rem;padding:.4rem;background:rgba(255,255,255,.03);border-radius:4px;"><strong style="color:#f59e0b;">Business</strong><span class="badge badge-green">$100/mo</span><span style="color:#94a3b8;">24/7 phone+chat, all TA checks</span></div>
        <div style="display:grid;grid-template-columns:130px 80px 1fr;gap:.4rem;padding:.4rem;background:rgba(255,255,255,.03);border-radius:4px;"><strong style="color:#f59e0b;">Enterprise</strong><span class="badge badge-green">$15k/mo</span><span style="color:#94a3b8;">Dedicated TAM, 15-min response</span></div>
      </div>
    </div>
  </div>

  <div class="card">
    <h2>🏛️ Well-Architected Framework (6 Pillars)</h2>
    <div class="grid-3" style="margin-top:1rem;">
      <div style="background:rgba(255,255,255,.04);padding:.75rem;border-radius:8px;font-size:.8rem;"><strong style="color:#f59e0b;display:block;margin-bottom:.25rem;">Operational Excellence</strong>Run and monitor systems; IaC, small changes</div>
      <div style="background:rgba(255,255,255,.04);padding:.75rem;border-radius:8px;font-size:.8rem;"><strong style="color:#f59e0b;display:block;margin-bottom:.25rem;">Security</strong>Least privilege, encryption, traceability, MFA</div>
      <div style="background:rgba(255,255,255,.04);padding:.75rem;border-radius:8px;font-size:.8rem;"><strong style="color:#f59e0b;display:block;margin-bottom:.25rem;">Reliability</strong>Multi-AZ, auto-scaling, backups, fault isolation</div>
      <div style="background:rgba(255,255,255,.04);padding:.75rem;border-radius:8px;font-size:.8rem;"><strong style="color:#f59e0b;display:block;margin-bottom:.25rem;">Performance Efficiency</strong>Right-size, managed services, CDN</div>
      <div style="background:rgba(255,255,255,.04);padding:.75rem;border-radius:8px;font-size:.8rem;"><strong style="color:#f59e0b;display:block;margin-bottom:.25rem;">Cost Optimization</strong>Reserved/Spot, right-sizing, delete unused</div>
      <div style="background:rgba(255,255,255,.04);padding:.75rem;border-radius:8px;font-size:.8rem;"><strong style="color:#f59e0b;display:block;margin-bottom:.25rem;">Sustainability</strong>Minimize footprint, managed services</div>
    </div>
  </div>
</div>
{% endblock %}"""

files['templates/vpc_builder.html'] = r"""{% extends 'base.html' %}
{% block title %}VPC Builder{% endblock %}
{% block extra_head %}
<style>
  #canvas{background:#0a0e1a;border:1px solid var(--border);border-radius:12px;position:relative;width:100%;height:620px;overflow:hidden;user-select:none;background-image:radial-gradient(circle,#1a2030 1px,transparent 1px);background-size:30px 30px;}
  .aws-item{position:absolute;cursor:grab;display:flex;flex-direction:column;align-items:center;gap:4px;padding:8px 10px;border-radius:8px;font-size:.7rem;font-weight:600;text-align:center;min-width:70px;border:2px solid transparent;z-index:10;}
  .aws-item:hover{box-shadow:0 0 0 3px rgba(79,142,247,.4);}
  .aws-item .icon{font-size:1.75rem;line-height:1;}
  .service-btn{display:flex;align-items:center;gap:.5rem;padding:.4rem .6rem;border-radius:6px;cursor:pointer;font-size:.75rem;font-weight:600;background:var(--card);border:1px solid var(--border);color:var(--text);text-align:left;transition:all .2s;width:100%;}
  .service-btn:hover{border-color:var(--accent);background:rgba(79,142,247,.08);}
  .vpc-box{position:absolute;border:2px solid rgba(79,142,247,.6);border-radius:10px;background:rgba(79,142,247,.05);pointer-events:none;z-index:2;}
  .subnet-pub{position:absolute;border:2px solid rgba(34,197,94,.5);border-radius:8px;background:rgba(34,197,94,.06);pointer-events:none;z-index:3;}
  .subnet-priv{position:absolute;border:2px solid rgba(167,139,250,.5);border-radius:8px;background:rgba(124,58,237,.06);pointer-events:none;z-index:3;}
  .box-label{position:absolute;top:6px;left:10px;font-size:.65rem;font-weight:700;}
  #conn-btn.active{background:rgba(245,158,11,.2);border-color:#f59e0b;color:#f59e0b;}
</style>
{% endblock %}
{% block content %}
<div class="container" style="max-width:1350px;padding:1.5rem;">
  <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:1.25rem;flex-wrap:wrap;gap:.75rem;">
    <div><h1 style="font-size:1.75rem;margin-bottom:.2rem;">🏗️ AWS VPC Diagram Builder</h1><p style="font-size:.875rem;">Drag AWS services onto the canvas to build architecture diagrams.</p></div>
    <div style="display:flex;gap:.5rem;flex-wrap:wrap;">
      <button onclick="addBox('vpc')" class="btn btn-primary" style="font-size:.8rem;">+ VPC</button>
      <button onclick="addBox('pub')" class="btn btn-outline" style="font-size:.8rem;border-color:#22c55e;color:#22c55e;">+ Public Subnet</button>
      <button onclick="addBox('priv')" class="btn btn-outline" style="font-size:.8rem;border-color:#a78bfa;color:#a78bfa;">+ Private Subnet</button>
      <button id="conn-btn" onclick="toggleConn()" class="btn btn-outline" style="font-size:.8rem;">🔗 Connect</button>
      <button onclick="loadExample()" class="btn btn-outline" style="font-size:.8rem;">📐 Example</button>
      <button onclick="clearAll()" class="btn btn-outline" style="font-size:.8rem;color:var(--danger);">🗑️ Clear</button>
    </div>
  </div>
  <div style="display:grid;grid-template-columns:180px 1fr 200px;gap:1.25rem;align-items:start;">
    <div class="card" style="padding:.75rem;">
      <h3 style="font-size:.85rem;margin-bottom:.6rem;">AWS Services</h3>
      <div style="display:flex;flex-direction:column;gap:.25rem;" id="palette">
        <button class="service-btn" onclick="addSvc('ec2','💻','EC2','#f59e0b')">💻 EC2</button>
        <button class="service-btn" onclick="addSvc('alb','⚖️','Load Balancer','#3b82f6')">⚖️ Load Balancer</button>
        <button class="service-btn" onclick="addSvc('lambda','λ','Lambda','#f97316')">λ Lambda</button>
        <button class="service-btn" onclick="addSvc('ecs','🐳','ECS','#06b6d4')">🐳 ECS</button>
        <button class="service-btn" onclick="addSvc('igw','🌐','Internet GW','#22c55e')">🌐 Internet GW</button>
        <button class="service-btn" onclick="addSvc('nat','🔄','NAT GW','#22c55e')">🔄 NAT GW</button>
        <button class="service-btn" onclick="addSvc('route53','🗺️','Route 53','#a78bfa')">🗺️ Route 53</button>
        <button class="service-btn" onclick="addSvc('cf','🚀','CloudFront','#f97316')">🚀 CloudFront</button>
        <button class="service-btn" onclick="addSvc('sg','🛡️','Security Group','#ef4444')">🛡️ Security Group</button>
        <button class="service-btn" onclick="addSvc('waf','🧱','WAF','#ef4444')">🧱 WAF</button>
        <button class="service-btn" onclick="addSvc('iam','🔑','IAM','#ef4444')">🔑 IAM</button>
        <button class="service-btn" onclick="addSvc('s3','🗄️','S3','#22c55e')">🗄️ S3</button>
        <button class="service-btn" onclick="addSvc('rds','🗃️','RDS','#3b82f6')">🗃️ RDS</button>
        <button class="service-btn" onclick="addSvc('dynamo','⚡','DynamoDB','#f59e0b')">⚡ DynamoDB</button>
        <button class="service-btn" onclick="addSvc('cache','💾','ElastiCache','#06b6d4')">💾 ElastiCache</button>
        <button class="service-btn" onclick="addSvc('sqs','📨','SQS','#f59e0b')">📨 SQS</button>
        <button class="service-btn" onclick="addSvc('sns','📣','SNS','#f97316')">📣 SNS</button>
        <button class="service-btn" onclick="addSvc('cw','📊','CloudWatch','#64748b')">📊 CloudWatch</button>
        <button class="service-btn" onclick="addSvc('user','👤','Users','#94a3b8')">👤 Users</button>
        <button class="service-btn" onclick="addSvc('onprem','🏢','On-Premises','#475569')">🏢 On-Premises</button>
      </div>
    </div>
    <div>
      <div id="canvas" onclick="canvasClick(event)">
        <svg id="svg" style="position:absolute;top:0;left:0;width:100%;height:100%;pointer-events:none;z-index:6;">
          <defs><marker id="arr" markerWidth="10" markerHeight="7" refX="10" refY="3.5" orient="auto"><polygon points="0 0,10 3.5,0 7" fill="#4f8ef7" opacity=".8"/></marker></defs>
        </svg>
      </div>
    </div>
    <div>
      <div class="card" id="info-panel" style="margin-bottom:1rem;">
        <h3 style="font-size:.85rem;margin-bottom:.5rem;">ℹ️ Click a service</h3>
        <p style="font-size:.78rem;">Select any item on canvas to see exam tips.</p>
      </div>
      <div class="card">
        <h3 style="font-size:.85rem;margin-bottom:.6rem;">📋 Best Practices</h3>
        <ul style="font-size:.72rem;color:#94a3b8;padding-left:1rem;display:flex;flex-direction:column;gap:.3rem;">
          <li>ALB in public, EC2 in private</li>
          <li>RDS always in private subnet</li>
          <li>NAT GW in public subnet</li>
          <li>CloudFront → ALB → EC2</li>
          <li>Route53 for DNS routing</li>
          <li>Security Groups on instances</li>
          <li>Multi-AZ for production RDS</li>
          <li>S3 for static assets</li>
        </ul>
      </div>
    </div>
  </div>
</div>
<script>
const info={
  ec2:{n:'EC2',d:'Virtual machines. Place in private subnet behind load balancer. Use IAM roles for AWS access — never embed credentials.',t:'EC2 in private + ALB in public = best practice.'},
  alb:{n:'Application Load Balancer',d:'Layer 7 HTTP/HTTPS. Path-based and host-based routing. Place in public subnet.',t:'ALB = Layer 7 (HTTP). NLB = Layer 4 (TCP, ultra-low latency).'},
  lambda:{n:'Lambda',d:'Serverless. No server management. Billed per 100ms. Max 15 min. Scales automatically.',t:'Best for event-driven, short-duration workloads.'},
  ecs:{n:'ECS',d:'Docker container orchestration. Use Fargate for serverless containers.',t:'ECS Fargate = serverless containers. EKS = managed Kubernetes.'},
  igw:{n:'Internet Gateway',d:'Attaches to VPC. Enables bidirectional internet for public subnets. One IGW per VPC.',t:'Route table in public subnet must point 0.0.0.0/0 to IGW.'},
  nat:{n:'NAT Gateway',d:'Allows private instances to reach internet outbound. Blocks inbound from internet. Managed service.',t:'Put NAT GW in public subnet; route private subnet to it.'},
  route53:{n:'Route 53',d:'AWS DNS. Routing: Simple, Weighted, Latency, Failover, Geolocation.',t:'Route53 is global entry point for traffic routing and failover.'},
  cf:{n:'CloudFront',d:'CDN with 400+ edge locations. Reduces latency. Integrates with WAF and Shield.',t:'Use CloudFront in front of S3 or ALB for performance + DDoS protection.'},
  sg:{n:'Security Group',d:'Stateful virtual firewall at instance level. Default: deny all inbound, allow all outbound.',t:'Stateful = return traffic auto-allowed. NACLs are stateless.'},
  waf:{n:'WAF',d:'Web Application Firewall. Protects against SQL injection, XSS. Attach to ALB, API GW, or CloudFront.',t:'WAF = Layer 7 threats. Shield = DDoS (Layer 3/4).'},
  iam:{n:'IAM',d:'Users, Groups, Roles, Policies. Principle of least privilege. Never use root for daily tasks.',t:'Use roles for EC2 — never embed access keys in instances.'},
  s3:{n:'S3',d:'Object storage. Unlimited capacity. 11 9s durability. Versioning, lifecycle, encryption.',t:'S3 is regional but globally accessible. Great for static websites.'},
  rds:{n:'RDS',d:'Managed relational DB. MySQL, PostgreSQL, Oracle, SQL Server. Multi-AZ for HA. Read replicas for scale.',t:'Always put RDS in private subnet. Enable Multi-AZ for production.'},
  dynamo:{n:'DynamoDB',d:'Serverless NoSQL. Single-digit ms latency. Auto-scales. Global Tables for multi-Region.',t:'DynamoDB scales infinitely — use for high-velocity workloads.'},
  cache:{n:'ElastiCache',d:'Managed Redis/Memcached. Sub-ms in-memory caching. Reduces database load.',t:'Put ElastiCache in front of RDS to cache frequent queries.'},
  sqs:{n:'SQS',d:'Message queue. Decouples components. Standard (at-least-once) or FIFO (exactly-once).',t:'SQS decouples producers from consumers — handles traffic spikes.'},
  sns:{n:'SNS',d:'Pub/Sub. Fan-out: one topic to many subscribers (SQS, Lambda, email).',t:'SNS → multiple SQS = fan-out pattern for parallel processing.'},
  cw:{n:'CloudWatch',d:'Metrics, logs, alarms, dashboards. All AWS services emit metrics automatically.',t:'CloudWatch = monitoring. CloudTrail = API audit log.'},
  user:{n:'Users / Clients',d:'End users connecting to your application.',t:''},
  onprem:{n:'On-Premises',d:'Existing data center. Connect via VPN (quick, over internet) or Direct Connect (dedicated, reliable).',t:'VPN = faster to set up. Direct Connect = more reliable, lower latency.'},
};

let items=[],conns=[],counter=0,connMode=false,connFrom=null;

function addSvc(type,icon,label,color){
  const canvas=document.getElementById('canvas');
  const x=80+Math.random()*(canvas.offsetWidth-200);
  const y=80+Math.random()*(canvas.offsetHeight-160);
  createItem(type,icon,label,color,x,y);
}

function createItem(type,icon,label,color,x,y){
  const id='i'+(++counter);
  items.push({id,type,icon,label,color,x,y});
  const el=document.createElement('div');
  el.className='aws-item';el.id=id;
  el.style.cssText='left:'+x+'px;top:'+y+'px;background:'+rgba(color,.12)+';border-color:'+rgba(color,.3)+';';
  el.innerHTML='<span class="icon">'+icon+'</span><span style="color:'+color+';font-size:.65rem;">'+label+'</span>';
  el.addEventListener('mousedown',e=>dragItem(e,id));
  el.addEventListener('click',e=>{e.stopPropagation();clickItem(id);});
  document.getElementById('canvas').appendChild(el);
}

function dragItem(e,id){
  if(connMode)return;
  const item=items.find(i=>i.id===id);
  const canvas=document.getElementById('canvas');
  const cr=canvas.getBoundingClientRect();
  const ox=e.clientX-cr.left-item.x,oy=e.clientY-cr.top-item.y;
  function mv(e){item.x=Math.max(0,Math.min(canvas.offsetWidth-80,e.clientX-cr.left-ox));item.y=Math.max(0,Math.min(canvas.offsetHeight-80,e.clientY-cr.top-oy));const el=document.getElementById(id);if(el){el.style.left=item.x+'px';el.style.top=item.y+'px';}redraw();}
  function up(){document.removeEventListener('mousemove',mv);document.removeEventListener('mouseup',up);}
  document.addEventListener('mousemove',mv);document.addEventListener('mouseup',up);e.preventDefault();
}

function clickItem(id){
  if(connMode){
    if(!connFrom){connFrom=id;document.getElementById(id).style.boxShadow='0 0 0 3px #f59e0b';}
    else if(connFrom!==id){conns.push({from:connFrom,to:id});document.getElementById(connFrom).style.boxShadow='';connFrom=null;redraw();}
    return;
  }
  document.querySelectorAll('.aws-item').forEach(el=>el.style.boxShadow='');
  document.getElementById(id).style.boxShadow='0 0 0 3px #f59e0b';
  const item=items.find(i=>i.id===id);
  if(item){
    const s=info[item.type]||{n:item.label,d:'AWS Service',t:''};
    document.getElementById('info-panel').innerHTML='<h3 style="font-size:.85rem;margin-bottom:.4rem;">'+s.n+'</h3><p style="font-size:.75rem;margin-bottom:.5rem;">'+s.d+'</p>'+(s.t?'<div style="background:rgba(245,158,11,.1);border:1px solid rgba(245,158,11,.3);border-radius:6px;padding:.4rem .6rem;font-size:.72rem;color:#f59e0b;">📝 '+s.t+'</div>':'');
  }
}

function canvasClick(e){if(e.target===document.getElementById('canvas')||e.target.closest('svg')){document.querySelectorAll('.aws-item').forEach(el=>el.style.boxShadow='');if(connFrom){document.getElementById(connFrom).style.boxShadow='';connFrom=null;}}}

function redraw(){
  const svg=document.getElementById('svg');
  while(svg.children.length>1)svg.removeChild(svg.lastChild);
  conns.forEach(c=>{
    const f=items.find(i=>i.id===c.from),t=items.find(i=>i.id===c.to);
    if(!f||!t)return;
    const fx=f.x+36,fy=f.y+36,tx=t.x+36,ty=t.y+36;
    const path=document.createElementNS('http://www.w3.org/2000/svg','path');
    path.setAttribute('d','M '+fx+' '+fy+' Q '+((fx+tx)/2)+' '+(Math.min(fy,ty)-40)+' '+tx+' '+ty);
    path.setAttribute('stroke','#4f8ef7');path.setAttribute('stroke-width','2');path.setAttribute('fill','none');
    path.setAttribute('stroke-dasharray','6 3');path.setAttribute('marker-end','url(#arr)');path.setAttribute('opacity','.7');
    svg.appendChild(path);
  });
}

function toggleConn(){connMode=!connMode;document.getElementById('conn-btn').classList.toggle('active',connMode);document.getElementById('conn-btn').textContent=connMode?'🔗 Connecting...':'🔗 Connect';if(!connMode&&connFrom){document.getElementById(connFrom).style.boxShadow='';connFrom=null;}}

function addBox(type){
  const canvas=document.getElementById('canvas');
  const el=document.createElement('div');
  const id='box'+(++counter);el.id=id;
  if(type==='vpc'){el.className='vpc-box';el.style.cssText='left:40px;top:40px;width:'+(canvas.offsetWidth-100)+'px;height:'+(canvas.offsetHeight-80)+'px;';el.innerHTML='<span class="box-label" style="color:#4f8ef7;">🌐 VPC (10.0.0.0/16)</span>';}
  else if(type==='pub'){const w=Math.floor((canvas.offsetWidth-140)/2);el.className='subnet-pub';el.style.cssText='left:70px;top:80px;width:'+w+'px;height:'+(canvas.offsetHeight-160)+'px;';el.innerHTML='<span class="box-label" style="color:#22c55e;">Public Subnet (10.0.1.0/24)</span>';}
  else{const w=Math.floor((canvas.offsetWidth-140)/2);el.className='subnet-priv';el.style.cssText='left:'+(80+w+20)+'px;top:80px;width:'+w+'px;height:'+(canvas.offsetHeight-160)+'px;';el.innerHTML='<span class="box-label" style="color:#a78bfa;">Private Subnet (10.0.2.0/24)</span>';}
  canvas.appendChild(el);
}

function clearAll(){items=[];conns=[];counter=0;connFrom=null;document.querySelectorAll('.aws-item,.vpc-box,.subnet-pub,.subnet-priv').forEach(e=>e.remove());redraw();}

function loadExample(){
  clearAll();
  addBox('vpc');setTimeout(()=>{addBox('pub');addBox('priv');
  const svcs=[['user','👤','Users','#94a3b8',20,270],['route53','🗺️','Route 53','#a78bfa',140,270],['cf','🚀','CloudFront','#f97316',260,270],['igw','🌐','Internet GW','#22c55e',260,120],['waf','🧱','WAF','#ef4444',140,380],['alb','⚖️','ALB','#3b82f6',260,380],['nat','🔄','NAT GW','#22c55e',260,480],['ec2','💻','EC2 #1','#f59e0b',480,280],['ec2','💻','EC2 #2','#f59e0b',480,400],['rds','🗃️','RDS Multi-AZ','#3b82f6',630,340],['s3','🗄️','S3','#22c55e',480,510],['cw','📊','CloudWatch','#64748b',630,480]];
  svcs.forEach(([t,i,l,c,x,y])=>createItem(t,i,l,c,x,y));
  setTimeout(()=>{
    const g=l=>items.find(i=>i.label===l)?.id;
    [['Users','Route 53'],['Route 53','CloudFront'],['CloudFront','WAF'],['WAF','ALB'],['ALB','EC2 #1'],['ALB','EC2 #2'],['EC2 #1','RDS Multi-AZ'],['EC2 #2','RDS Multi-AZ'],['EC2 #1','S3']].forEach(([a,b])=>{const f=g(a),t=g(b);if(f&&t)conns.push({from:f,to:t});});
    redraw();
  },100);},50);
}

function rgba(hex,a){const r=/^#?([a-f\d]{2})([a-f\d]{2})([a-f\d]{2})$/i.exec(hex);return r?'rgba('+parseInt(r[1],16)+','+parseInt(r[2],16)+','+parseInt(r[3],16)+','+a+')':'rgba(100,100,100,'+a+')';}
</script>
{% endblock %}"""

# Write all files
for path, content in files.items():
    full_path = os.path.join(BASE_DIR, path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Created: {path}")

print("\n✅ All template files created successfully!")
print("Now run: python app.py")
