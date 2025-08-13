const msgs = document.getElementById('msgs');
const input = document.getElementById('input');
document.getElementById('send').addEventListener('click', send);
input.addEventListener('keydown', e=>{ if(e.key==='Enter') send();});
async function send(){
  const text = input.value.trim(); if(!text) return; input.value='';
  const el = document.createElement('div'); el.className='msg user'; el.innerText = text; msgs.appendChild(el); msgs.scrollTop = msgs.scrollHeight;
  const res = await fetch('/api/chat', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({message:text})});
  const j = await res.json();
  const el2 = document.createElement('div'); el2.className='msg bot'; el2.innerText = j.reply || 'No response'; msgs.appendChild(el2); msgs.scrollTop = msgs.scrollHeight;
}