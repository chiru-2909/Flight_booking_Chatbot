document.getElementById('bookingForm').addEventListener('submit', async function(e){
  e.preventDefault();
  const form = e.target;
  const data = Object.fromEntries(new FormData(form).entries());
  const res = await fetch('/api/book', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(data)});
  const j = await res.json();
  const el = document.getElementById('bookResult');
  if(j.ok){ el.innerHTML = '<div class="card">Booked! PNR: <strong>'+j.pnr+'</strong></div>'; form.reset(); } else { el.innerHTML = '<div class="card">Error: '+(j.error||'unknown')+'</div>'; }
});

document.getElementById('checkStatus').addEventListener('click', async function(){
  const f = document.getElementById('flightNo').value.trim();
  const el = document.getElementById('statusResult');
  if(!f){ el.innerText = 'Enter flight number'; return; }
  const res = await fetch('/api/status/'+encodeURIComponent(f)); if(res.status===200){ const j = await res.json(); el.innerHTML = '<div class="card"><strong>'+j.flight.flight_no+'</strong> '+j.flight.from_city+' → '+j.flight.to_city+'<br>Depart: '+j.flight.depart_time+' Arrive: '+j.flight.arrive_time+'<br>Status: '+j.flight.status+'</div>'; } else { el.innerText = 'Flight not found'; }
});
