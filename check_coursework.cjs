// Run from a checkout with Node 18 or later. No packages, keys or network needed.
const fs = require('node:fs');
const path = require('node:path');
const read = name => fs.readFileSync(path.join(__dirname,name),'utf8').replace(/\r\n/g,'\n');
const exists = name => fs.existsSync(path.join(__dirname,name));
function check(ok,what){ if(!ok) throw Error(what); }
const ocr='projects/titanic-press/sources/processed/';
const receipt=JSON.parse(read(ocr+'deepseek-ocr.json'));
check(receipt.transcription.trim()===read(ocr+'poster.txt').trim(),'OCR differs from transcription');
const slides=read('week9/research/outputs/slides.md');
const assets=new Set(slides.match(/\/obs\/[^\s"')]+/g));
check(assets.size>0,'No slide images found');
for(const file of assets) check(exists('week9/public'+file),'Missing image '+file);
const paper='week11/paper/';
const tex=read(paper+'main.tex');
const bib=read(paper+'references.bib');
const table=read(paper+'evidence-table.tex');
const [header,...rows]=read(paper+'evidence.csv').trim().split('\n');
check(header==='claim,evidence,locator,level,limit'&&rows.length>0,'Evidence header or data');
const levels=new Set(['据','推断','设']);
// The course CSV has one physical line per item, including quoted commas.
const lines=table.split('\n').filter(l=>l.includes(' & ')&&!l.includes('\\textbf'));
check(lines.length===rows.length,'Regenerate evidence-table.tex');
rows.forEach((row,i)=>{
  const cells=row.split(/,(?=(?:[^"]*"[^"]*")*[^"]*$)/).map(x=>x.replace(/^"|"$/g,'').replace(/""/g,'"').trim());
  check(cells.length===5&&cells.every(Boolean)&&levels.has(cells[3]),'Evidence line '+(i+2));
  const expected=cells.map(x=>x.replace(/[&%$#_{}]/g,ch=>'\\'+ch)).join(' & ');
  check(lines[i].trim()===expected+' \\\\','Table out of sync at row '+(i+1));
});
check((tex.match(/\\section\{/g)||[]).length===6,'Paper sections');
check(tex.includes('\\input{evidence-table.tex}')&&tex.includes('{schematic.png}'),'Paper inputs');
for(const file of ['schematic.png','design-paper.pdf'])check(exists(paper+file),file);
const entries=new Map(Array.from(bib.matchAll(/@(\w+)\{([^,]+),/g),m=>[m[2],m[1]]));
const articles=new Set(),notes=Array.from(tex.matchAll(/\\autocite(?:\[([^\]]*)\])?\{([^}]+)\}/g));
for(const n of notes){
  check(/[.!?]/.test(tex[n.index-1]),'Note before punctuation '+n[0]);
  for(const k of n[2].split(',').map(x=>x.trim())){
    check(entries.has(k),'Missing bibliography entry '+k);
    if(entries.get(k)==='article'){check(n[1],'Missing locator '+k);articles.add(k)}
  }
}
check(articles.size>=3,'Need three scholarly works');
console.log('PASS: OCR matches, '+assets.size+' slide images, '+rows.length+' evidence rows, '+articles.size+' articles, '+notes.length+' notes.');
