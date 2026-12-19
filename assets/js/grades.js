(() => {
  'use strict';
  const get = id => document.getElementById(id);
  const de = document.documentElement.lang === 'de';
  const tr = (en, german) => de ? german : en;
  const form = get('calc');
  const original = get('work').textContent;
  const label = get('status').textContent;
  const fmt = (n, digits=2) => n.toLocaleString(de?'de-DE':'en-GB',{minimumFractionDigits:digits,maximumFractionDigits:digits});
  const fields = ['best','pass','earned','target'];
  function clear(){
    fields.forEach(id=>get(id).removeAttribute('aria-invalid'));
    get('status').textContent = label;
    get('number').textContent = '—';
    get('work').textContent = original;
    get('goal').textContent = '';
    get('pin').hidden = get('print').hidden = true;
  }
  function error(id,text){
    get(id).setAttribute('aria-invalid','true');
    get('work').textContent = text;
    get(id).focus();
  }
  function calculate(example){
    clear();
    const values = fields.map(id => get(id).value.trim().replace(',','.'));
    for (let i=0;i<4;i++) {
      if(i===3 && !values[i])continue;
      if(!/^\d{1,3}(?:\.\d{1,4})?$/.test(values[i]))return error(fields[i],tr('Enter a number with up to four decimal places.','Gib eine Zahl mit bis zu vier Nachkommastellen ein.'));
    }
    const [max,min,grade,target] = values.map(Number);
    if(max<=0 || max>100)return error('best',tr('The maximum must be above 0 and at most 100.','Der Höchstwert muss größer als 0 und höchstens 100 sein.'));
    if(min>=max)return error('pass',tr('The degree minimum must be lower than the maximum.','Das Abschlussminimum muss unter dem Höchstwert liegen.'));
    if(grade<min||grade>max)return error('earned',tr('Only results between the degree minimum and the maximum can be converted.','Nur Werte zwischen Abschlussminimum und Höchstwert können umgerechnet werden.'));
    if(values[3] && (target<1||target>4))return error('target',tr('Use a German target from 1 to 4.','Gib eine Zielnote zwischen 1 und 4 ein.'));
    const result = 1+3*(max-grade)/(max-min);
    const show = n => n.toLocaleString(de?'de-DE':'en-GB',{maximumFractionDigits:4});
    if (example) get('status').textContent = tr('Worked example','Rechenbeispiel');
    get('number').textContent = fmt(result);
    get('pin').style.left = (result-1)*100/3+'%';
    get('print').hidden = get('pin').hidden = false;
    get('work').textContent = '1 + 3 × ('+show(max)+' − '+show(grade)+') ÷ ('+show(max)+' − '+show(min)+') ≈ '+fmt(result);
    if(values[3]){
      const needed = max-(target-1)*(max-min)/3;
      const threshold = fmt(Math.ceil(needed*10000-1e-8)/10000,4);
      const met = grade+1e-10>=needed;
      get('goal').textContent = tr('For '+show(target)+' or better, the minimum on your scale is '+threshold+' (rounded up to four decimals). ', 'Für '+show(target)+' oder besser brauchst du mindestens '+threshold+' (auf vier Stellen aufgerundet). ')+(met?tr('Your estimate meets this target.','Dein Schätzwert erreicht das Ziel.'):tr('Your unrounded estimate misses this target.','Der ungerundete Schätzwert verfehlt das Ziel.'));
    }
    if(matchMedia('(max-width:800px)').matches)get('answer').focus();
  }
  form.addEventListener('submit',e=>{e.preventDefault();calculate(false);});
  form.addEventListener('input',clear);
  form.addEventListener('reset',clear);
  form.querySelectorAll('[data-load]').forEach(btn=>btn.addEventListener('click',()=>{
    const vals=btn.dataset.load==='4'?[4,2,3.2,2.5]:[100,50,80,2.5];
    fields.forEach((id,i)=>get(id).value=fmt(vals[i]));
    calculate(true);
  }));
  get('print').addEventListener('click',()=>window.print());
})();
