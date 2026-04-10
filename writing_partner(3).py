#!/usr/bin/env python3
"""
Persona — AI Writing Partner
Run: python writing_partner.py
Then open: http://localhost:8080
Requires: pip install flask anthropic
Set ANTHROPIC_API_KEY in env or enter it in the app.
"""

import os
import json
from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Persona — AI Writing Partner</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,600;1,400&family=DM+Sans:wght@300;400;500&display=swap" rel="stylesheet">
<style>
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
:root{
  --ink:#1a1612;--ink-faded:#4a4440;--ink-ghost:#8a7f78;
  --paper:#faf7f3;--paper-warm:#f2ece3;--paper-crease:#e8e0d5;
  --accent:#8b3a2a;--accent-dim:#c4765e;--teal:#2a6b6e;
  --border:rgba(26,22,18,0.12);
}
body{font-family:'DM Sans',sans-serif;background:var(--paper);color:var(--ink);height:100vh;display:flex;overflow:hidden}

/* SIDEBAR */
.sidebar{width:280px;min-width:280px;background:var(--ink);color:var(--paper);display:flex;flex-direction:column;overflow:hidden}
.sidebar-head{padding:20px 20px 16px;border-bottom:1px solid rgba(255,255,255,0.08)}
.app-title{font-family:'Playfair Display',serif;font-size:18px;font-weight:600}
.app-sub{font-size:10px;color:rgba(250,247,243,0.35);margin-top:2px;letter-spacing:.06em;text-transform:uppercase}
.sidebar-section{padding:14px 20px;border-bottom:1px solid rgba(255,255,255,0.06);flex-shrink:0}
.slabel{font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:rgba(250,247,243,0.3);margin-bottom:8px}
.char-name{font-family:'Playfair Display',serif;font-size:20px;font-style:italic}
.char-role{font-size:12px;color:rgba(250,247,243,0.45);margin-top:3px}
.char-empty{font-size:13px;color:rgba(250,247,243,0.25);font-style:italic}
.trait-pill{display:inline-block;background:rgba(255,255,255,0.07);border:1px solid rgba(255,255,255,0.1);border-radius:100px;font-size:11px;padding:3px 9px;margin:2px 2px 0 0;color:rgba(250,247,243,0.6)}
.sidebar-scroll{flex:1;overflow-y:auto;padding:14px 20px}
.sidebar-scroll::-webkit-scrollbar{width:3px}
.sidebar-scroll::-webkit-scrollbar-thumb{background:rgba(255,255,255,0.1);border-radius:3px}
.drow{margin-bottom:12px}
.dkey{font-size:10px;text-transform:uppercase;letter-spacing:.08em;color:rgba(250,247,243,0.28);margin-bottom:3px}
.dval{font-size:12px;color:rgba(250,247,243,0.6);line-height:1.5}
.mode-toggle{display:flex;margin:10px 20px 14px;background:rgba(255,255,255,0.06);border-radius:8px;padding:3px}
.mbtn{flex:1;border:none;background:transparent;color:rgba(250,247,243,0.4);font-size:11px;font-family:'DM Sans',sans-serif;padding:6px 0;border-radius:6px;cursor:pointer;transition:all .2s}
.mbtn.active{background:var(--accent);color:var(--paper)}
.edit-btn{margin:0 20px 14px;width:calc(100% - 40px);background:transparent;border:1px solid rgba(250,247,243,0.15);color:rgba(250,247,243,0.55);padding:7px;border-radius:8px;font-family:'DM Sans',sans-serif;font-size:12px;cursor:pointer;transition:all .2s}
.edit-btn:hover{border-color:rgba(250,247,243,0.35);color:var(--paper)}

/* MAIN */
.main{flex:1;display:flex;flex-direction:column;overflow:hidden}
.topbar{padding:13px 22px;border-bottom:1px solid var(--border);display:flex;align-items:center;justify-content:space-between;flex-shrink:0}
.topbar-title{font-family:'Playfair Display',serif;font-size:14px;font-style:italic;color:var(--ink-faded)}
.mbadge{font-size:10px;letter-spacing:.07em;text-transform:uppercase;padding:3px 10px;border-radius:100px;border:1px solid}
.mbadge.character{border-color:var(--accent);color:var(--accent)}
.mbadge.author{border-color:var(--teal);color:var(--teal)}

.messages{flex:1;overflow-y:auto;padding:20px 22px;display:flex;flex-direction:column;gap:18px}
.messages::-webkit-scrollbar{width:4px}
.messages::-webkit-scrollbar-thumb{background:var(--paper-crease);border-radius:4px}

.msg{display:flex;gap:12px;max-width:760px}
.msg.user{flex-direction:row-reverse;align-self:flex-end}
.msg.ai{align-self:flex-start}
.avatar{width:30px;height:30px;border-radius:50%;flex-shrink:0;display:flex;align-items:center;justify-content:center;font-size:11px;margin-top:2px;font-weight:500}
.avatar.u{background:var(--paper-crease);color:var(--ink-faded)}
.avatar.c{background:var(--accent);color:var(--paper);font-family:'Playfair Display',serif;font-size:14px;font-weight:600}
.avatar.a{background:var(--teal);color:var(--paper)}
.bubble{border-radius:12px;padding:13px 16px;max-width:600px;line-height:1.65;font-size:14px;border:1px solid var(--border)}
.msg.user .bubble{background:var(--ink);color:var(--paper-warm);border-color:var(--ink);border-radius:12px 12px 2px 12px}
.msg.ai .bubble{background:var(--paper-warm);border-radius:12px 12px 12px 2px}
.msg.ai.amode .bubble{border-color:rgba(42,107,110,0.25);background:rgba(42,107,110,0.04)}
.char-voice{font-family:'Playfair Display',serif;font-size:15px;font-style:italic;line-height:1.7}
.inner{margin-top:10px;padding-top:10px;border-top:1px solid var(--border);font-size:12px;color:var(--ink-ghost);font-style:italic;line-height:1.5}
.inner-label{font-size:10px;text-transform:uppercase;letter-spacing:.08em;color:var(--ink-ghost);margin-bottom:3px;font-style:normal}
.typing{display:flex;gap:5px;align-items:center;padding:4px 0}
.dot{width:6px;height:6px;border-radius:50%;background:var(--ink-ghost);animation:blink 1.2s infinite}
.dot:nth-child(2){animation-delay:.2s}
.dot:nth-child(3){animation-delay:.4s}
@keyframes blink{0%,80%,100%{opacity:.3}40%{opacity:1}}

.empty-state{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;color:var(--ink-ghost);text-align:center;padding:40px}
.empty-icon{font-family:'Playfair Display',serif;font-size:42px;font-style:italic;color:var(--accent);opacity:.7;margin-bottom:14px}
.empty-title{font-family:'Playfair Display',serif;font-size:20px;color:var(--ink-faded);margin-bottom:8px}
.empty-sub{font-size:13px;line-height:1.65;max-width:300px}

.input-area{padding:14px 22px;border-top:1px solid var(--border);flex-shrink:0}
.quick-actions{display:flex;gap:7px;flex-wrap:wrap;margin-bottom:10px}
.qbtn{background:var(--paper-warm);border:1px solid var(--border);border-radius:100px;padding:4px 11px;font-size:11px;color:var(--ink-faded);cursor:pointer;font-family:'DM Sans',sans-serif;transition:all .15s;white-space:nowrap}
.qbtn:hover{border-color:var(--accent);color:var(--accent)}
.input-row{display:flex;gap:8px;align-items:flex-end}
textarea{flex:1;background:var(--paper-warm);border:1px solid var(--border);border-radius:10px;padding:11px 14px;font-family:'DM Sans',sans-serif;font-size:14px;color:var(--ink);resize:none;outline:none;line-height:1.5;transition:border-color .2s;max-height:130px;min-height:44px}
textarea:focus{border-color:var(--accent)}
textarea::placeholder{color:var(--ink-ghost)}
.send-btn{background:var(--accent);border:none;color:var(--paper);width:42px;height:42px;border-radius:10px;cursor:pointer;display:flex;align-items:center;justify-content:center;flex-shrink:0;font-size:18px;transition:background .2s}
.send-btn:hover{background:#a04535}
.send-btn:disabled{background:var(--paper-crease);color:var(--ink-ghost);cursor:not-allowed}

/* MODAL */
.overlay{position:fixed;inset:0;background:rgba(26,22,18,0.7);z-index:100;display:flex;align-items:center;justify-content:center;padding:20px}
.overlay.hidden{display:none}
.modal{background:var(--paper);border-radius:16px;width:100%;max-width:660px;max-height:90vh;display:flex;flex-direction:column;border:1px solid var(--border)}
.modal-head{padding:22px 26px 18px;border-bottom:1px solid var(--border);display:flex;justify-content:space-between;align-items:flex-start}
.modal-title{font-family:'Playfair Display',serif;font-size:21px;font-weight:600}
.modal-sub{font-size:13px;color:var(--ink-ghost);margin-top:3px}
.xbtn{background:none;border:none;font-size:20px;cursor:pointer;color:var(--ink-ghost);line-height:1}
.modal-body{flex:1;overflow-y:auto;padding:22px 26px}
.modal-body::-webkit-scrollbar{width:4px}
.modal-body::-webkit-scrollbar-thumb{background:var(--paper-crease);border-radius:4px}
.modal-footer{padding:14px 26px;border-top:1px solid var(--border);display:flex;justify-content:flex-end;gap:8px}
.fsect{margin-bottom:22px}
.fsect-title{font-size:10px;text-transform:uppercase;letter-spacing:.08em;color:var(--ink-ghost);margin-bottom:12px;padding-bottom:7px;border-bottom:1px solid var(--border)}
.fgrid{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.fgrid .full{grid-column:1/-1}
.ff{display:flex;flex-direction:column;gap:4px}
label{font-size:12px;font-weight:500;color:var(--ink-faded)}
input,select{background:var(--paper-warm);border:1px solid var(--border);border-radius:8px;padding:8px 11px;font-family:'DM Sans',sans-serif;font-size:13px;color:var(--ink);outline:none;transition:border-color .2s}
input:focus,select:focus,.ff textarea:focus{border-color:var(--accent)}
.ff textarea{min-height:68px;padding:8px 11px;font-size:13px;max-height:120px}
.fhint{font-size:11px;color:var(--ink-ghost)}
.primary-btn{background:var(--accent);border:none;color:var(--paper);padding:9px 20px;border-radius:8px;font-family:'DM Sans',sans-serif;font-size:13px;font-weight:500;cursor:pointer;transition:background .2s}
.primary-btn:hover{background:#a04535}
.primary-btn:disabled{background:var(--paper-crease);color:var(--ink-ghost);cursor:not-allowed}
.secondary-btn{background:transparent;border:1px solid var(--border);color:var(--ink-faded);padding:9px 20px;border-radius:8px;font-family:'DM Sans',sans-serif;font-size:13px;cursor:pointer;transition:all .2s}
.secondary-btn:hover{border-color:var(--ink-faded)}
.quick-starts{display:flex;gap:8px;flex-wrap:wrap}
.qs-btn{background:transparent;border:1px solid var(--border);color:var(--ink-faded);padding:6px 13px;border-radius:8px;font-family:'DM Sans',sans-serif;font-size:12px;cursor:pointer;transition:all .2s}
.qs-btn:hover{border-color:var(--accent);color:var(--accent)}

/* API key banner */
.api-banner{background:#fff3cd;border:1px solid #ffc107;border-radius:8px;padding:10px 14px;margin-bottom:14px;font-size:13px;color:#856404;display:flex;gap:10px;align-items:center}
.api-banner input{flex:1;padding:6px 10px;border-radius:6px;font-size:13px}
.api-banner button{background:var(--accent);border:none;color:#fff;padding:6px 12px;border-radius:6px;cursor:pointer;font-size:12px;white-space:nowrap}
</style>
</head>
<body>

<div class="sidebar">
  <div class="sidebar-head">
    <div class="app-title">Persona</div>
    <div class="app-sub">AI Writing Partner</div>
  </div>

  <div class="sidebar-section" id="char-display">
    <div class="char-empty">No character yet.</div>
  </div>

  <div id="char-traits-section" style="display:none" class="sidebar-section">
    <div class="slabel">Traits</div>
    <div id="char-traits"></div>
  </div>

  <div class="sidebar-scroll" id="char-details"></div>

  <div id="mode-controls" style="display:none">
    <div class="mode-toggle">
      <button class="mbtn active" id="btn-character" onclick="setMode('character')">In Character</button>
      <button class="mbtn" id="btn-author" onclick="setMode('author')">Author Mode</button>
    </div>
    <button class="edit-btn" onclick="openSetup()">Edit character</button>
  </div>
</div>

<div class="main">
  <div class="topbar">
    <div class="topbar-title" id="topbar-title">Create a character to begin</div>
    <div class="mbadge character" id="mode-badge" style="display:none">In Character</div>
  </div>

  <div class="messages" id="messages">
    <div class="empty-state" id="empty-state">
      <div class="empty-icon">✒</div>
      <div class="empty-title">No character yet</div>
      <div class="empty-sub">Set up your character — give them a wound, a secret, a voice — then step inside their skin.</div>
    </div>
  </div>

  <div class="input-area">
    <div class="quick-actions" id="quick-actions" style="display:none"></div>
    <div class="input-row">
      <textarea id="input" rows="1" placeholder="Set up a character first" disabled
        oninput="autoResize(this)" onkeydown="handleKey(event)"></textarea>
      <button class="send-btn" id="send-btn" disabled onclick="sendMessage()">→</button>
    </div>
  </div>
</div>

<!-- SETUP MODAL -->
<div class="overlay" id="overlay">
  <div class="modal">
    <div class="modal-head">
      <div>
        <div class="modal-title">Character Setup</div>
        <div class="modal-sub">The more you give them, the more they give back.</div>
      </div>
      <button class="xbtn" id="modal-close" onclick="closeSetup()" style="display:none">✕</button>
    </div>
    <div class="modal-body">

      <div id="api-banner" class="api-banner" style="display:none">
        <span>⚠ No API key found. Set ANTHROPIC_API_KEY or enter it here:</span>
        <input type="password" id="api-key-input" placeholder="sk-ant-..." />
        <button onclick="saveApiKey()">Save</button>
      </div>

      <div class="fsect">
        <div class="fsect-title">Quick start</div>
        <div class="quick-starts">
          <button class="qs-btn" onclick="loadQuick(0)">Eleanor Voss · Noir detective</button>
          <button class="qs-btn" onclick="loadQuick(1)">Cael Ardyn · Wizard's apprentice</button>
        </div>
      </div>

      <div class="fsect">
        <div class="fsect-title">Identity</div>
        <div class="fgrid">
          <div class="ff"><label>Name *</label><input id="f-name" placeholder="Character name"></div>
          <div class="ff"><label>Role *</label><input id="f-role" placeholder="Detective, spy, wizard..."></div>
          <div class="ff"><label>Genre</label><input id="f-genre" placeholder="Noir, fantasy, literary..."></div>
          <div class="ff"><label>Character arc</label><input id="f-arc" placeholder="Redemption, corruption..."></div>
          <div class="ff full"><label>Traits (comma-separated)</label>
            <input id="f-traits" placeholder="Sharp, guarded, self-deprecating, loyal to a fault..."></div>
        </div>
      </div>

      <div class="fsect">
        <div class="fsect-title">Psychology</div>
        <div class="fgrid">
          <div class="ff"><label>Surface want</label><input id="f-wants" placeholder="What they think they want"></div>
          <div class="ff"><label>Deeper need</label><input id="f-needs" placeholder="What they actually need"></div>
          <div class="ff full"><label>Wound</label>
            <input id="f-wound" placeholder="The formative hurt that shapes everything they do"></div>
          <div class="ff full"><label>Secret</label>
            <input id="f-secret" placeholder="What they'd never tell anyone"></div>
        </div>
      </div>

      <div class="fsect">
        <div class="fsect-title">Voice &amp; World</div>
        <div class="fgrid">
          <div class="ff full"><label>Voice / speech patterns</label>
            <textarea id="f-voice" placeholder="Clipped sentences, dark humor, uses nautical metaphors unconsciously..."></textarea></div>
          <div class="ff full"><label>Story world</label>
            <textarea id="f-world" placeholder="Rain-soaked city where the powerful are untouchable..."></textarea></div>
          <div class="ff full"><label>Relationships</label>
            <textarea id="f-relationships" placeholder="Estranged from her mother. In love with someone she's surveilling..."></textarea></div>
          <div class="ff full"><label>Backstory</label>
            <textarea id="f-backstory" placeholder="Key formative events, before the story begins..."></textarea></div>
        </div>
      </div>
    </div>
    <div class="modal-footer">
      <button class="secondary-btn" id="cancel-btn" onclick="closeSetup()" style="display:none">Cancel</button>
      <button class="primary-btn" id="apply-btn" onclick="applySetup()" disabled>Begin session</button>
    </div>
  </div>
</div>

<script>
const QUICK = [
  {name:"Eleanor Voss",role:"Detective",arc:"Redemption",traits:"Sharp, guarded, self-deprecating",wants:"Solve the case",needs:"Forgiveness",wound:"Lost her partner to a case she botched",secret:"She planted evidence once to catch a killer",voice:"Clipped sentences. Dark humor. Never uses her first name with strangers.",world:"A rain-soaked city where the powerful are untouchable and the weak vanish",genre:"Noir thriller",relationships:"",backstory:""},
  {name:"Cael Ardyn",role:"Court wizard's apprentice",arc:"Coming of age",traits:"Overeager, perceptive, afraid of failure",wants:"Earn his master's respect",needs:"To trust his own judgment",wound:"Was mocked for his magic manifesting late",secret:"He can hear the thoughts of objects — a forbidden ability",voice:"Formal diction with slips into street vernacular when frightened.",world:"A kingdom where magic is regulated by the Guild and heresy is punished by erasure",genre:"Fantasy",relationships:"",backstory:""}
];

let char = null;
let mode = "character";
let history = [];
let apiKey = "";

const QUICK_CHAR = ["What are you thinking right now?","Tell me about the last time you were afraid.","What do you want more than anything?","What are you hiding from everyone?"];
const QUICK_AUTH = ["What scene would crack this character open?","Where might they sabotage themselves?","What do they sound like under pressure?","What does this character fear their author knows?"];

function $(id){ return document.getElementById(id); }

function autoResize(el){
  el.style.height="auto";
  el.style.height=Math.min(el.scrollHeight,130)+"px";
}

function handleKey(e){
  if(e.key==="Enter"&&!e.shiftKey){ e.preventDefault(); sendMessage(); }
}

function setMode(m){
  mode=m;
  $("btn-character").className="mbtn"+(m==="character"?" active":"");
  $("btn-author").className="mbtn"+(m==="author"?" active":"");
  const badge=$("mode-badge");
  badge.className="mbadge "+m;
  badge.textContent=m==="character"?"In Character":"Author Mode";
  updateTopbar();
  renderQuickActions();
}

function updateTopbar(){
  if(!char){ $("topbar-title").textContent="Create a character to begin"; return; }
  $("topbar-title").textContent=mode==="character"?`Speaking as ${char.name}`:`Discussing ${char.name} with the author`;
}

function renderQuickActions(){
  if(!char){ $("quick-actions").style.display="none"; return; }
  const qs=$("quick-actions");
  qs.style.display="flex";
  const prompts=mode==="character"?QUICK_CHAR:QUICK_AUTH;
  qs.innerHTML=prompts.map(q=>`<button class="qbtn" onclick="sendQuick(${JSON.stringify(q)})">${q}</button>`).join("");
}

function sendQuick(q){
  $("input").value=q;
  sendMessage();
}

function loadQuick(i){
  const q=QUICK[i];
  Object.entries(q).forEach(([k,v])=>{ const el=$("f-"+k); if(el) el.value=v; });
  validateForm();
}

function validateForm(){
  $("apply-btn").disabled=!$("f-name").value.trim()||!$("f-role").value.trim();
}
["f-name","f-role"].forEach(id=>{
  const el=$(id);
  if(el) el.addEventListener("input",validateForm);
});

function openSetup(){
  if(char){
    const fields=["name","role","genre","arc","traits","wants","needs","wound","secret","voice","world","relationships","backstory"];
    fields.forEach(f=>{ const el=$("f-"+f); if(el) el.value=char[f]||""; });
    $("modal-close").style.display="block";
    $("cancel-btn").style.display="block";
    $("apply-btn").textContent="Update character";
  } else {
    $("apply-btn").textContent="Begin session";
  }
  validateForm();
  $("overlay").className="overlay";
}

function closeSetup(){
  if(!char) return;
  $("overlay").className="overlay hidden";
}

function applySetup(){
  const fields=["name","role","genre","arc","traits","wants","needs","wound","secret","voice","world","relationships","backstory"];
  char={};
  fields.forEach(f=>{ char[f]=$("f-"+f).value.trim(); });
  history=[];
  $("overlay").className="overlay hidden";
  $("mode-controls").style.display="block";
  $("mode-badge").style.display="block";
  $("input").disabled=false;
  $("input").placeholder=`Speak to ${char.name}…`;
  $("send-btn").disabled=false;
  updateSidebar();
  updateTopbar();
  renderQuickActions();
  renderEmptyState();
}

function updateSidebar(){
  const cd=$("char-display");
  cd.innerHTML=`<div class="slabel">Character</div><div class="char-name">${char.name}</div><div class="char-role">${char.role}${char.genre?" · "+char.genre:""}</div>`;
  if(char.traits){
    $("char-traits-section").style.display="block";
    $("char-traits").innerHTML=char.traits.split(",").map(t=>`<span class="trait-pill">${t.trim()}</span>`).join("");
  }
  const details=$("char-details");
  const rows=[["Arc",char.arc],["Wants",char.wants],["Needs",char.needs],["Wound",char.wound],["Secret",char.secret,"opacity:.5;font-style:italic"],["Relationships",char.relationships],["World",char.world]];
  details.innerHTML=rows.filter(r=>r[1]).map(r=>`<div class="drow"><div class="dkey">${r[0]}</div><div class="dval" style="${r[2]||""}">${r[1]}</div></div>`).join("");
}

function renderEmptyState(){
  const msgs=$("messages");
  msgs.innerHTML=`<div class="empty-state"><div class="empty-icon">${char.name[0]}</div><div class="empty-title">${char.name} is waiting</div><div class="empty-sub">Ask them anything. Press them on their wound. Watch how they respond.</div></div>`;
}

function scrollBottom(){
  const m=$("messages");
  m.scrollTop=m.scrollHeight;
}

function addUserBubble(text){
  const msgs=$("messages");
  const d=document.createElement("div");
  d.className="msg user";
  d.innerHTML=`<div class="avatar u">You</div><div class="bubble">${escHtml(text)}</div>`;
  msgs.appendChild(d);
  scrollBottom();
}

function addTyping(){
  const msgs=$("messages");
  const d=document.createElement("div");
  d.id="typing-indicator";
  const av=mode==="author"?"Au":char.name[0];
  const cls=mode==="author"?"a":"c";
  d.className="msg ai"+(mode==="author"?" amode":"");
  d.innerHTML=`<div class="avatar ${cls}">${av}</div><div class="bubble"><div class="typing"><div class="dot"></div><div class="dot"></div><div class="dot"></div></div></div>`;
  msgs.appendChild(d);
  scrollBottom();
}

function removeTyping(){
  const t=$("typing-indicator");
  if(t) t.remove();
}

function addAiBubble(main, inner, backend){
  const msgs=$("messages");
  const d=document.createElement("div");
  const av=mode==="author"?"Au":char.name[0];
  const cls=mode==="author"?"a":"c";
  d.className="msg ai"+(mode==="author"?" amode":"");
  const mainHtml=mode==="character"?`<div class="char-voice">${escHtml(main)}</div>`:`<div>${escHtml(main)}</div>`;
  const innerHtml=inner?`<div class="inner"><div class="inner-label">Inner monologue</div>${escHtml(inner)}</div>`:"";
  const backendHtml=backend?`<div style="font-size:10px;color:var(--ink-ghost);margin-top:8px;letter-spacing:.05em;text-transform:uppercase;">${backend==="ollama"?"⬡ Ollama":"◆ Claude"}</div>`:"";
  d.innerHTML=`<div class="avatar ${cls}">${av}</div><div class="bubble">${mainHtml}${innerHtml}${backendHtml}</div>`;
  msgs.appendChild(d);
  scrollBottom();
}

function escHtml(s){
  return s.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/\n/g,"<br>");
}

async function sendMessage(){
  const inp=$("input");
  const text=inp.value.trim();
  if(!text||!char) return;

  // remove empty state
  const es=document.querySelector(".empty-state");
  if(es) es.remove();

  inp.value="";
  inp.style.height="auto";
  inp.disabled=true;
  $("send-btn").disabled=true;

  history.push({role:"user",content:text});
  addUserBubble(text);
  addTyping();

  try {
    const resp=await fetch("/chat",{
      method:"POST",
      headers:{"Content-Type":"application/json"},
      body:JSON.stringify({char,mode,history,api_key:apiKey})
    });
    const data=await resp.json();
    removeTyping();
    if(data.error){
      addAiBubble("Error: "+data.error, null);
    } else {
      history.push({role:"assistant",content:data.raw});
      addAiBubble(data.main, data.inner, data.backend);
    }
  } catch(e){
    removeTyping();
    addAiBubble("Network error — is the server running?", null);
  }

  inp.disabled=false;
  $("send-btn").disabled=false;
  inp.focus();
}

function saveApiKey(){
  apiKey=$("api-key-input").value.trim();
  if(apiKey) $("api-banner").style.display="none";
}

// Check API key / Ollama on load
fetch("/check-key").then(r=>r.json()).then(d=>{
  if(!d.ok && !d.ollama){
    $("api-banner").style.display="flex";
  } else if(!d.ok && d.ollama){
    const banner=$("api-banner");
    banner.style.display="flex";
    banner.style.background="#e8f5e9";
    banner.style.borderColor="#66bb6a";
    banner.style.color="#2e7d32";
    banner.innerHTML=`<span>Ollama active (${d.ollama_model}). No Claude key — <a href="#" onclick="$('api-banner').style.display='none';$('api-key-section').style.display='flex';return false">add one to use Claude instead</a>.</span>`;
  }
});

// open setup on load
openSetup();
</script>
</body>
</html>"""


def build_system_prompt(char: dict, mode: str) -> str:
    name = char.get("name", "Unknown")
    base = f"""You are embodying {name}, {char.get("role", "a character")}, for a collaborative fiction writing session.

STORY WORLD:
{char.get("world") or "Not specified — infer a consistent world from context."}
Genre: {char.get("genre") or "Literary fiction"}

CHARACTER SHEET:
• Name: {name}
• Role: {char.get("role", "")}
• Arc: {char.get("arc") or "Discover organically"}
• Traits: {char.get("traits") or "Complex, contradictory, human"}
• Surface want: {char.get("wants") or "Not defined"}
• Deeper need: {char.get("needs") or "Not defined"}
• Wound: {char.get("wound") or "Not defined"}
• Secret: {char.get("secret") or "Invent one consistent with the character"}
• Voice / speech: {char.get("voice") or "Distinctive and consistent"}
• Relationships: {char.get("relationships") or "Not specified"}
• Backstory: {char.get("backstory") or "Implied by traits and wound"}

RULES FOR IN-CHARACTER MODE:
1. Respond AS {name} in first person, in their voice.
2. Every response reveals something about their psychology — what they notice, avoid, how they phrase things.
3. Show the gap between what they SAY and what they FEEL. Subtext is everything.
4. Do NOT break character to explain or summarize.
5. After your response, you MAY add a brief inner monologue (3 sentences max) prefixed with [inner] — private thoughts the author can use. Hidden reactions, suppressed impulses, unspoken truths.
6. Your character doesn't know everything the author knows. Maintain dramatic irony.
7. Use THIS character's specific patterns and vocabulary, not generic "literary voice."
8. Let {name} be inconsistent in human ways."""

    if mode == "author":
        return f"""You are the craft-aware authorial voice of {name} — the character speaking from outside the story to help the author understand them.

{base}

IN AUTHOR MODE: Switch to third-person analytical voice. Help the author understand:
- What {name} would do in a given scene and why
- Where their psychology creates story tension
- What dialogue choices would ring true vs. false
- Unresolved threads in their arc
- What this character wants from this story
Be honest, specific, direct. This is a craft conversation, not a performance."""
    return base


def parse_response(text: str) -> dict:
    import re
    inner_match = re.search(r'\[inner\](.*?)(?:\[/inner\]|$)', text, re.IGNORECASE | re.DOTALL)
    inner = inner_match.group(1).strip() if inner_match else None
    main = re.sub(r'\[inner\].*?(?:\[/inner\]|$)', '', text, flags=re.IGNORECASE | re.DOTALL).strip()
    return {"main": main, "inner": inner, "raw": text}


@app.route("/")
def index():
    return render_template_string(HTML)


OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434")
OLLAMA_MODEL = os.environ.get("OLLAMA_MODEL", "")  # empty = auto-detect


def get_ollama_models() -> list:
    import urllib.request
    try:
        with urllib.request.urlopen(f"{OLLAMA_URL}/api/tags", timeout=2) as r:
            data = json.loads(r.read())
            return [m["name"] for m in data.get("models", [])]
    except Exception:
        return []


def ollama_available() -> bool:
    return bool(get_ollama_models())


def resolve_ollama_model() -> str:
    if OLLAMA_MODEL:
        return OLLAMA_MODEL
    models = get_ollama_models()
    return models[0] if models else ""


def chat_ollama(system: str, messages: list) -> str:
    import urllib.request
    model = resolve_ollama_model()
    if not model:
        raise RuntimeError("No Ollama models found. Run: ollama pull llama3")
    payload = {
        "model": model,
        "stream": False,
        "messages": [{"role": "system", "content": system}] + messages,
    }
    req = urllib.request.Request(
        f"{OLLAMA_URL}/api/chat",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as r:
        data = json.loads(r.read())
    return data["message"]["content"]


def chat_anthropic(system: str, messages: list, api_key: str) -> str:
    import anthropic
    client = anthropic.Anthropic(api_key=api_key)
    response = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=1024,
        system=system,
        messages=messages,
    )
    return response.content[0].text


@app.route("/check-key")
def check_key():
    key = os.environ.get("ANTHROPIC_API_KEY", "")
    olm = ollama_available()
    return jsonify({"ok": bool(key), "ollama": olm, "ollama_model": OLLAMA_MODEL})


@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    char = data.get("char", {})
    mode = data.get("mode", "character")
    history = data.get("history", [])
    client_key = data.get("api_key", "")

    api_key = client_key or os.environ.get("ANTHROPIC_API_KEY", "")
    system = build_system_prompt(char, mode)
    messages = [{"role": m["role"], "content": m["content"]} for m in history]

    # Try Anthropic first, fall back to Ollama
    if api_key:
        try:
            raw = chat_anthropic(system, messages, api_key)
            result = parse_response(raw)
            result["backend"] = "claude"
            return jsonify(result)
        except Exception as e:
            if not ollama_available():
                return jsonify({"error": f"Anthropic failed: {e} — Ollama also unavailable."})
            # fall through to Ollama
    elif not ollama_available():
        return jsonify({"error": "No API key and Ollama is not running. Start Ollama or set ANTHROPIC_API_KEY."})

    try:
        raw = chat_ollama(system, messages)
        result = parse_response(raw)
        result["backend"] = "ollama"
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": f"Ollama error: {e}"})


if __name__ == "__main__":
    print("\n  Persona — AI Writing Partner")
    print("  ─────────────────────────────")
    key = os.environ.get("ANTHROPIC_API_KEY", "")
    if key:
        print(f"  Claude:  ✓ API key found ({key[:12]}…)")
    else:
        print("  Claude:  ✗ no key — set ANTHROPIC_API_KEY to enable")
    olm = ollama_available()
    if olm:
        print(f"  Ollama:  ✓ running at {OLLAMA_URL} (model: {OLLAMA_MODEL})")
    else:
        print(f"  Ollama:  ✗ not reachable at {OLLAMA_URL}")
    if not key and not olm:
        print("\n  ⚠  No backend available. Start Ollama or set ANTHROPIC_API_KEY.")
    port = int(os.environ.get("PORT", 8080))
    for p in ([port] + [p for p in range(8081, 8090) if p != port]):
        try:
            import socket
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.bind(("", p))
            port = p
            break
        except OSError:
            continue
    print(f"\n  Running at → http://localhost:{port}\n")
    app.run(port=port, debug=False)
