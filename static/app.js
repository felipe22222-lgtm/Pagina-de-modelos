const observer = new IntersectionObserver((entries) => {
  entries.forEach(e => {
    if (e.isIntersecting) e.target.classList.add('visible');
  });
}, { threshold: 0.12 });

document.querySelectorAll('.reveal').forEach(el => observer.observe(el));


// ── Mostrar archivos seleccionados ──
function handleFiles(input) {
  const list = document.getElementById('fileList');
  if (!input.files.length) { list.innerHTML = ''; return; }
  const names = Array.from(input.files).map(f => f.name).join(' · ');
  list.innerHTML = `
    <div style="background:var(--dark);padding:0.8rem 1.5rem;font-size:0.62rem;
                letter-spacing:0.08em;color:var(--gold);border-bottom:0.5px solid var(--mid);">
      ✦ ${input.files.length} foto(s): ${names}
    </div>`;
}


// ── Envío del formulario ──
// Para envío real: reemplaza este cuerpo con fetch() a tu backend (app.py)
// Ejemplo con Flask:
//
// async function submitForm() {
//   const formData = new FormData();
//   formData.append('nombre',   document.querySelector('input[name="nombre"]').value);
//   formData.append('apellido', document.querySelector('input[name="apellido"]').value);
//   // ... agregar el resto de campos y archivos
//
//   const res = await fetch('/enviar-casting', { method: 'POST', body: formData });
//   if (res.ok) {
//     document.getElementById('castingForm').style.display = 'none';
//     document.getElementById('formSuccess').classList.add('visible');
//     window.scrollTo({ top: document.getElementById('casting').offsetTop - 80, behavior: 'smooth' });
//   }
// }

function submitForm() {
  document.getElementById('castingForm').style.display = 'none';
  document.getElementById('formSuccess').classList.add('visible');
  window.scrollTo({ top: document.getElementById('casting').offsetTop - 80, behavior: 'smooth' });
}
