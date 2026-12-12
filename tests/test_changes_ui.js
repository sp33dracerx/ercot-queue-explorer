// Local render regression checks; no claim of hosted-browser validation.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
class Element {
  constructor(tag='div', text='') { this.tag=tag; this.textContent=text; this.children=[]; this.value=''; }
  append(...nodes) { this.children.push(...nodes); }
  replaceChildren(...nodes) { this.textContent=''; this.children=nodes; }
  addEventListener() {}
}
const elements = Object.fromEntries(['query','county','fuel','stage','population','count','results','export'].map(id=>[id,new Element()]));
elements.population.value='all';
const context=vm.createContext({Node:Element,document:{getElementById:id=>elements[id],createElement:tag=>new Element(tag),querySelectorAll:()=>[]},fetch:()=>new Promise(()=>{})});
vm.runInContext(fs.readFileSync(require('node:path').join(__dirname,'../app.js'),'utf8'),context);
const text=n=>[n.textContent,...n.children.map(text)].join(' ');
vm.runInContext(`dataset={current:{report:'new',projects:[]},previous:{report:'old',projects:[{id:'26INR0001',name:'Prior project',mw:10}]},changes:{added:[],changed:[],absent:['26INR0001']}};tab='changes';render();`,context);
assert.match(text(elements.results),/Absent from current snapshot/);
assert.match(text(elements.results),/does not establish cancellation/);
elements.query.value='26INR0001';
vm.runInContext('render()',context);
assert.match(text(elements.results),/26INR0001/);
elements.query.value='no-match';
vm.runInContext('render()',context);
assert.doesNotMatch(text(elements.results),/26INR0001/);
vm.runInContext("tab='projects';render()",context);
assert.equal(elements.results.textContent,'No matching records.');
console.log('PASS: absent-only changes, query filtering and empty project view');
