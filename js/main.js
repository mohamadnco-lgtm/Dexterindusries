// Mobile menu
const btn=document.querySelector('.menu-btn'),nav=document.querySelector('.nav');
if(btn){btn.addEventListener('click',()=>{const o=nav.classList.toggle('open');btn.setAttribute('aria-expanded',o)})}
// Contact page tabs
document.querySelectorAll('.tab-list button').forEach(b=>{
  b.addEventListener('click',()=>{
    document.querySelectorAll('.tab-list button').forEach(x=>x.setAttribute('aria-selected',x===b));
    document.querySelectorAll('.tab-panel').forEach(p=>p.hidden=p.id!==b.dataset.tab);
  });
});
// Contact form -> opens WhatsApp with the message ready to send
const form=document.getElementById('enquiry-form');
if(form){form.addEventListener('submit',e=>{
  e.preventDefault();
  const f=new FormData(form);
  const text=`Hello Dexter Industries,%0AName: ${encodeURIComponent(f.get('name'))}%0AMobile: ${encodeURIComponent(f.get('mobile'))}%0AEquipment: ${encodeURIComponent(f.get('equipment'))}%0AMessage: ${encodeURIComponent(f.get('message'))}`;
  window.open('https://wa.me/918014127214?text='+text,'_blank');
});}
