// Builds the 18-slide lesson decks (Do Now, Learning Outcome / To Know, I Do, We Do, You Do, Exit Ticket).
// SKILL=<pptx skill dir> node build.js WORKDIR [unit id ...]   (run prep.py WORKDIR first)
const pptxgen=require('pptxgenjs'),React=require('react'),RDS=require('react-dom/server'),sharp=require('sharp'),fa=require('react-icons/fa');
const {applyTheme}=require(process.env.SKILL+'/scripts/apply_theme.js');
const W=process.argv[2],only=process.argv.slice(3),data=require(require('path').resolve(W,'data.json'));
const H={navy:'1F3060',ink:'111827',sky:'27AAE1',teal:'148A86',maroon:'8A1C3C',orange:'F0702E',grey:'6B7280',yel:'FFE699',peach:'F8CBAD',pink:'FBC9D3',aqua:'CFF4F6',pale:'EEF3FC',green:'E3F4EC'};
const THEME={name:'Physics Hub lesson',headFontFace:'Arial',bodyFontFace:'Calibri',colors:{dk1:H.ink,lt1:'FFFFFF',dk2:H.navy,lt2:H.pale,accent1:H.navy,accent2:H.teal,accent3:H.maroon,accent4:H.orange,accent5:H.sky,accent6:H.grey,hlink:'2F6FDE',folHlink:'6B4ADB'}};
const TR={gen:'General Physics',ap1:'AP Physics 1',ap2:'AP Physics 2',apcm:'AP C: Mechanics',apce:'AP C: E&M',ibsl:'IB SL',ibhl:'IB HL'};
const cache={};async function icon(n,c){const k=n+c;if(!cache[k]){const s=RDS.renderToStaticMarkup(React.createElement(fa[n],{color:'#'+c,size:256}));cache[k]='image/png;base64,'+(await sharp(Buffer.from(s)).png().toBuffer()).toString('base64')}return cache[k]}
const plain=t=>t.replace(/\*\*/g,'').replace(/_\{([^}]*)\}/g,'$1').replace(/[_^]([({A-Za-z0-9⅓☉])/g,'$1');
function R(t,o={}){const out=[];t.split(/(\*\*[^*]+\*\*)/).forEach(p=>{if(!p)return;let b=o;if(p.startsWith('**')){p=p.slice(2,-2);b={...o,bold:true}}
  let l=0,m;p=p.replace(/k_BT/g,'k_{B}T').replace(/_k,max/g,'_{k,max}');const re=/[_^](\{[^}]*\}|\([^)]*\)|[A-Za-z0-9½⅓☉]+)/g;while((m=re.exec(p))){if(m.index>l)out.push({text:p.slice(l,m.index),options:{...b}});out.push({text:m[1].replace(/^[({]|[)}]$/g,''),options:{...b,[m[0][0]==='^'?'superscript':'subscript']:true}});l=re.lastIndex}if(l<p.length)out.push({text:p.slice(l),options:{...b}})});return out}
// paragraphs: list of [text, options]; last run of each gets breakLine
function P(ps){const out=[];ps.forEach(([t,o],i)=>{const {bullet,...q}=o||{},r=R(t,q);if(bullet)r[0].options.bullet=bullet;if(i<ps.length-1)r[r.length-1].options.breakLine=true;out.push(...r)});return out}
function fit(ps,w,h,max,min=14,gap=6){for(let s=max;s>min;s--){let ht=0;for(const t of ps){const cpl=w*72/(s*0.49);ht+=Math.ceil(Math.max(1,plain(t).length*1.03)/cpl)*s*1.2+gap}if(ht<=h*72)return s}return min}
// units whose diagram gives away the extension answer: shown on the answer slide only
const HIDE={'We Do':['ap-u4','ap-u7','ap-u8','ap2-u10','ap2-u11','ap2-u12','ce-u13','ce-u9','ib-a5','ib-b1','ib-b3','ib-c4','ib-d1','ib-d3'],'You Do':['ce-u10','ap2-u12','ap2-u13','cm-u1','ib-c3','ib-d3']};
(async()=>{for(const u of data){if(only.length&&!only.includes(u.id))continue;
const pres=new pptxgen();pres.layout='LAYOUT_WIDE';pres.theme={headFontFace:'Arial',bodyFontFace:'Calibri'};pres.title=u.title;pres.author='Physics Hub';const C=pres.SchemeColor,S=pres.shapes;
const lo='Learning outcome: By the end of this lesson, you will be able to '+plain(u.goals.map(g=>g[0].toLowerCase()+g.slice(1)).join('; ').replace(/newton/g,'Newton'))+'.';
const num={x:12.35,y:7.02,w:0.6,h:0.3,fontSize:10,color:H.grey,align:'right'};
async function layout(name,label,ic,big,footer){const w=big?6.35:3.05,h=big?0.7:0.42,y=big?0.21:0;const ob=[];
 if(footer)ob.push({text:{text:'',options:{shape:'roundRect',x:0.06,y:0.05,w:13.2,h:7.38,rectRadius:0.12,fill:{color:'FFFFFF'},line:{color:C.accent5,width:2}}}});
 ob.push({text:{text:'',options:{shape:'roundRect',x:0.02,y,w,h,rectRadius:0.1,fill:{color:C.text2},line:{color:C.text2}}}},{rect:{x:0,y,w:0.4,h,fill:{color:C.text2},line:{color:C.text2}}});
 const d=big?0.54:0.3,ix=big?0.6:0.4;ob.push({image:{x:ix+d*.12,y:y+(h-d)/2+d*.12,w:d*.76,h:d*.76,data:await icon(ic,'FFFFFF')}});
 ob.push({text:{text:label,options:{x:ix+d+0.2,y,w:w-ix-d-0.3,h,fontSize:big?24:14,bold:true,color:C.background1,fontFace:'Arial',valign:'middle',margin:0}}});
 if(footer)ob.push({text:{text:lo,options:{x:0.6,y:6.93,w:11.6,h:0.42,fontSize:10,italic:true,color:C.accent6,valign:'middle',margin:0}}});
 ob.push({placeholder:{options:big?{name:'title',type:'title',x:6.7,y:0.21,w:3.9,h:0.7,fontSize:18,bold:true,color:C.text2,valign:'middle',align:'left',margin:0}:{name:'title',type:'title',x:0.5,y:0.6,w:11.3,h:0.6,fontSize:24,bold:true,color:C.text2,valign:'middle',align:'left',margin:0},text:''}});
 pres.defineSlideMaster({title:name,background:{color:'FFFFFF'},objects:ob,slideNumber:num})}
await layout('Do Now','Do Now','FaPencilAlt',true,false);await layout('To Know','To Know','FaBrain',false,true);await layout('I Do','I Do','FaChalkboardTeacher',false,true);await layout('We Do','We Do','FaUsers',false,true);await layout('You Do','You Do','FaUserEdit',false,true);await layout('Exit Ticket','Exit Ticket','FaDoorOpen',false,true);
pres.defineSlideMaster({title:'Cover',background:{color:'FFFFFF'},objects:[{rect:{x:0,y:1.0,w:13.34,h:5.5,fill:{color:C.text2},line:{color:C.text2}}},{placeholder:{options:{name:'title',type:'title',x:0.8,y:1.7,w:11.7,h:1.5,fontSize:46,color:C.background1,align:'center',valign:'bottom',margin:0},text:''}}]});
pres.defineSlideMaster({title:'Outcome',background:{color:'FFFFFF'},objects:[{placeholder:{options:{name:'title',type:'title',x:1.45,y:0.21,w:4.7,h:0.7,fontSize:26,bold:true,color:C.background1,valign:'middle',align:'left',margin:0},text:''}}],slideNumber:num});
let s;const A=(t,o)=>s.addText(t,{margin:0,isTextBox:true,fontFace:o.fontFace||'Calibri',...o});
const sect=t=>pres.addSection({title:t});let cur='';const add=(m,sec)=>{if(sec!==cur){sect(sec);cur=sec}s=pres.addSlide({masterName:m,sectionTitle:sec});return s};
const card=(x,y,w,h,f,n)=>s.addShape(S.ROUNDED_RECTANGLE,{x,y,w,h,rectRadius:0.1,fill:{color:f},line:{color:f},objectName:n});
async function rings(list){for(let i=0;i<list.length;i++){const y=0.12+i*1.2;s.addShape(S.OVAL,{x:12.12,y,w:1.02,h:1.02,fill:{color:'FFFFFF'},line:{color:H.sky,width:5},objectName:'icon ring'});s.addImage({data:await icon(list[i][0],list[i][1]),x:12.38,y:y+0.26,w:0.5,h:0.5,altText:''})}}
const strip=async y=>{const L=['FaAtom','FaMagnet','FaBolt','FaRocket','FaLightbulb','FaThermometerHalf','FaWaveSquare','FaSatellite','FaCar','FaBalanceScale','FaGlobe','FaSun','FaBatteryFull','FaCog','FaWater','FaStopwatch','FaRulerCombined','FaFlask'];for(let i=0;i<L.length;i++){const x=0.95+i*0.65,c=i<6?H.maroon:i<12?H.teal:'2B5DA8';s.addShape(S.OVAL,{x,y,w:0.5,h:0.5,fill:{color:c},line:{color:c}});s.addImage({data:await icon(L[i],'FFFFFF'),x:x+0.13,y:y+0.13,w:0.24,h:0.24,altText:''})}};
const pic=(im,x,y,w,h,alt)=>{if(!im)return;let iw=w,ih=w/im.r;if(ih>h){ih=h;iw=h*im.r}s.addImage({path:im.p,x:x+(w-iw)/2,y:y+(h-ih)/2,w:iw,h:ih,altText:alt})};
// 1 cover
add('Cover','Start');s.addText(u.title,{placeholder:'title'});A([{text:'Subject: ',options:{bold:true}},{text:'Physics ('+u.tracks.map(t=>TR[t]).join(', ')+')',options:{breakLine:true}},{text:'Lesson: ',options:{bold:true}},{text:u.blurb}],{x:1.2,y:3.5,w:10.9,h:1.7,fontSize:20,color:'FFFFFF',align:'center',valign:'top',paraSpaceAfter:8});await strip(6.75);
s.addNotes('Lesson flow: Do Now, Learning Outcome and To Know, I Do (3 examples), We Do, You Do, common mistakes and real life, Exit Ticket. g = 9.8 m/s² throughout.');
// 2-3 do now
for(const a of [0,1]){add('Do Now','Do Now');s.addText(a?'Answers':'5 minutes',{placeholder:'title'});await rings([['FaStopwatch',H.teal]]);A(a?'Check your answers and correct them in a different colour':'Answer the following questions in your notebook',{x:0.6,y:1.08,w:11,h:0.5,fontSize:22,color:C.text1,valign:'middle'});
 [['Task: ',H.yel],['Extension: ',H.peach]].forEach(([l,f],i)=>{const y=1.75+i*2.6,t=u.dn[i][a];s.addShape(S.ROUNDED_RECTANGLE,{x:0.5,y,w:12.3,h:2.35,rectRadius:0.2,fill:{color:f},line:{color:H.navy,width:1},objectName:l+'card'});A([{text:l,options:{fontFace:'Comic Sans MS',underline:true,bold:true}},...R((a?'Answer: ':'')+t)],{x:0.9,y:y+0.1,w:11.5,h:2.15,fontSize:fit([l+t+'xxxxxxxxx'],11.3,1.95,24,16),align:'center',valign:'middle',color:C.text1,fontFace:'Arial'})});
 s.addNotes(a?'Go through both answers. Give whole-class feedback on any shared misconception.':'Retrieval of earlier learning. Task = DOK 1, Extension = DOK 2. Students work alone for 5 minutes. Answers: '+plain(u.dn[0][1]+' | '+u.dn[1][1]))}
// 4 outcome / to know
add('Outcome','To Know');s.addShape(S.ROUNDED_RECTANGLE,{x:0.02,y:0.21,w:6.33,h:0.7,rectRadius:0.1,fill:{color:H.navy},line:{color:H.navy}});s.addShape(S.ROUNDED_RECTANGLE,{x:6.68,y:0.21,w:6.63,h:0.7,rectRadius:0.1,fill:{color:H.navy},line:{color:H.navy}});
s.addImage({data:await icon('FaBullseye','FFFFFF'),x:0.7,y:0.36,w:0.42,h:0.42,altText:''});s.addImage({data:await icon('FaBrain','FFFFFF'),x:12.4,y:0.36,w:0.42,h:0.42,altText:''});
s.addText('Learning Outcome',{placeholder:'title'});A('To Know',{x:7.2,y:0.21,w:4.95,h:0.7,fontSize:26,bold:true,color:'FFFFFF',align:'right',valign:'middle',fontFace:'Arial'});
A('By the end of this lesson, you will be able to:',{x:0.6,y:1.2,w:5.5,h:0.95,fontSize:24,color:C.text1,valign:'top',fontFace:'Arial'});
A(P(u.goals.map(g=>[g,{bullet:true}])),{x:0.6,y:2.35,w:5.5,h:4.2,fontSize:23,color:C.text2,valign:'top',paraSpaceAfter:16,fontFace:'Arial'});
A('I know that…',{x:7.0,y:1.2,w:5.8,h:0.45,fontSize:20,bold:true,italic:true,color:C.text1});
const tk=u.terms.map(([a,b])=>`**${a}:** ${b}`);A(P(tk.map(t=>[t,{bullet:true}])),{x:7.0,y:1.75,w:5.9,h:5.0,fontSize:fit(tk,5.5,4.9,23,14,18),color:C.text1,valign:'top',paraSpaceAfter:16});
s.addNotes('Read the outcomes aloud, pause, then link each To Know item to them. Students copy the key words into their notebooks.');
// 5 key ideas
add('To Know','To Know');s.addText('Key Ideas',{placeholder:'title'});{const n=u.key.length,h=(5.5-(n-1)*0.14)/n;u.key.forEach((k,i)=>{const y=1.32+i*(h+0.14);card(0.5,y,12.3,h,H.pale,'idea card');s.addShape(S.OVAL,{x:0.72,y:y+h/2-0.28,w:0.56,h:0.56,fill:{color:H.navy},line:{color:H.navy}});A(String(i+1),{x:0.72,y:y+h/2-0.28,w:0.56,h:0.56,fontSize:18,bold:true,color:'FFFFFF',align:'center',valign:'middle'});A(R(k),{x:1.55,y,w:11.0,h,fontSize:20,color:C.text1,valign:'middle'})})}
s.addNotes('Explain each idea in turn. Ask students to give an example of each one before moving on.');
// 6 going deeper
add('To Know','To Know');s.addText('Going Deeper',{placeholder:'title'});{const fs=Math.min(...u.info.map(([a,b])=>fit([b],5.45,1.75,19,14)));u.info.forEach(([a,b],i)=>{const x=0.5+(i%2)*6.25,y=1.35+Math.floor(i/2)*2.75;card(x,y,6.05,2.55,[H.yel,H.pale,H.aqua,H.peach][i],'info card');A(R(a),{x:x+0.25,y:y+0.12,w:5.55,h:0.45,fontSize:19,bold:true,color:C.text2,valign:'middle'});A(R(b),{x:x+0.25,y:y+0.62,w:5.55,h:1.85,fontSize:fs,color:C.text1,valign:'top'})})}
s.addNotes('Important extra detail for tests and exams. Students add one point from each box to their notes.');
// 7 formulas
add('To Know','To Know');s.addText('Formulas and How to Solve',{placeholder:'title'});{const e=u.eqs,cols=e.length>6?3:2,rows=Math.ceil(e.length/cols),cw=(7.2-(cols-1)*0.2)/cols,ch=Math.min(1.05,(3.5-(rows-1)*0.15)/rows);e.forEach((q,i)=>{const x=0.5+(i%cols)*(cw+0.2),y=1.35+Math.floor(i/cols)*(ch+0.15);card(x,y,cw,ch,H.pale,'formula card');const L=plain(q).length,lim=cols===3?16:26;A(R(q),{x:x+0.08,y,w:cw-0.16,h:ch,fontSize:L>lim*1.5?14:L>lim?16:21,bold:true,color:C.text2,align:'center',valign:'middle',fontFace:'Cambria'})});
 A([{text:'Symbols and units',options:{bold:true,color:C.accent3,fontSize:18,breakLine:true}},...R(u.sym)],{x:0.5,y:5.0,w:7.2,h:1.75,fontSize:fit([u.sym],7.2,1.25,17,13),color:C.text1,valign:'top',paraSpaceAfter:4});
 card(8.0,1.35,4.85,5.4,H.green,'method card');A([{text:'How to solve a problem',options:{bold:true,color:C.accent2,fontSize:19,breakLine:true}},...P(u.how.map(t=>[t,{bullet:{type:'number'}}]))],{x:8.25,y:1.55,w:4.4,h:5.0,fontSize:fit(u.how,3.9,4.2,19,14,12),color:C.text1,valign:'top',paraSpaceAfter:10})}
s.addNotes('Students copy the formulas and the method steps. Model using them in the I Do slides that follow.');
// 8-10 I do
u.ido.forEach((d,i)=>{add('I Do','I Do');s.addText(d.t,{placeholder:'title'});const ps=[['**Think-aloud:** '+d.think,{}],...d.steps.map((t,j)=>[`**Step ${j+1}:** ${t}`,{}])];if(d.ans)ps.push(['**Answer:** '+d.ans,{color:C.accent2}]);const w=d.img?7.0:12.3;A(P(ps),{x:0.5,y:1.45,w,h:5.3,fontSize:fit(ps.map(p=>p[0]),w,5.1,20,15,12),color:C.text1,valign:'top',paraSpaceAfter:12});pic(d.img,7.85,1.6,4.95,4.95,d.t+' diagram');s.addNotes('I Do '+(i+1)+'. The teacher thinks aloud; students watch and take notes. About 3 minutes.')});
// 11-14 we do, you do
const L='abcdefg';async function task(kind,items,im,title,ans){add(kind,kind);s.addText(title,{placeholder:'title'});await rings(kind==='We Do'?[['FaSearch',H.maroon],['FaComments',H.teal]]:[['FaSearch',H.maroon],['FaPencilAlt',H.teal]]);
 const k=items.findIndex(x=>x[0]>=3),line=(x,i)=>`**${L[i]}) [DOK ${x[0]}]** `+(ans?x[2]:x[1]);const ps=[];ps.push([ans?'**Answers:**':'**Main task:**',{color:C.accent3}]);items.forEach((x,i)=>{if(i===k)ps.push(['**'+(ans?'Extension answer:':'Extension task:')+'**',{color:C.accent3}]);ps.push([line(x,i),{}])});
 const w=im?6.9:11.3;A(P(ps),{x:0.5,y:1.35,w,h:5.45,fontSize:fit(ps.map(p=>p[0]),w,5.3,20,14,7),color:C.text1,valign:'top',paraSpaceAfter:7});if(im&&!ans&&HIDE[kind].includes(u.id)){s.addShape(S.ROUNDED_RECTANGLE,{x:7.75,y:2.55,w:4.2,h:3.7,rectRadius:0.12,fill:{color:'FFFFFF'},line:{color:C.accent5,width:1.75,dashType:'dash'},objectName:'sketch box'});A([{text:'Sketch and predict',options:{bold:true,color:C.text2,fontSize:18,breakLine:true}},{text:'Draw a diagram or graph for the extension task first. Compare it with the answer slide.',options:{color:C.text1,fontSize:14}}],{x:7.95,y:2.65,w:3.8,h:1.1,valign:'top'})}else pic(im,7.65,1.75,4.3,4.7,kind+' diagram');
 s.addNotes(ans?'Go through the answers. Students correct their work in a different colour.':(kind==='We Do'?'Guided practice: students try each part on whiteboards, then compare with a partner. Circulate and correct errors.':'Independent practice with minimal help. The last part is the DOK 3 extension.')+' Answers: '+plain(items.map((x,i)=>L[i]+') '+x[2]).join(' ')))}
await task('We Do',u.we,u.wimg,'Guided Practice: Work With a Partner',false);await task('We Do',u.we,u.wimg,'Guided Practice: Answers',true);
await task('You Do',u.you,u.yimg,'Independent Practice',false);await task('You Do',u.you,u.yimg,'Independent Practice: Answers',true);
// 15 mistakes + real life
add('To Know','Review');s.addText('Common Mistakes and Real Life',{placeholder:'title'});card(0.5,1.35,6.05,3.1,'FDECEF','mistakes card');card(6.75,1.35,6.05,3.1,H.green,'real life card');
s.addImage({data:await icon('FaExclamationTriangle',H.maroon),x:0.8,y:1.58,w:0.4,h:0.4,altText:''});A('Common mistakes',{x:1.35,y:1.53,w:5,h:0.5,fontSize:21,bold:true,color:C.accent3,valign:'middle'});A(P(u.mistakes.map(t=>[t,{bullet:true}])),{x:0.8,y:2.1,w:5.45,h:2.3,fontSize:fit(u.mistakes,5.1,2.15,18,14,6),color:C.text1,valign:'top',paraSpaceAfter:6});
s.addImage({data:await icon('FaGlobe',H.teal),x:7.05,y:1.58,w:0.4,h:0.4,altText:''});A('Physics in real life',{x:7.6,y:1.53,w:5,h:0.5,fontSize:21,bold:true,color:C.accent2,valign:'middle'});A(P(u.real.map(t=>[t,{bullet:true}])),{x:7.05,y:2.1,w:5.45,h:2.3,fontSize:fit(u.real,5.1,2.15,18,14,6),color:C.text1,valign:'top',paraSpaceAfter:6});
card(0.5,4.65,12.3,2.15,H.yel,'quick check card');A([{text:'Quick check',options:{bold:true,color:C.text2,fontSize:20,breakLine:true}},...P(u.test.map(([q,a])=>['**Q:** '+q+'  **A:** '+a,{bullet:true}]))],{x:0.8,y:4.72,w:11.7,h:2.0,fontSize:fit(u.test.map(t=>t.join('  Q: A: ')),11.4,1.5,18,14,5),color:C.text1,valign:'middle',paraSpaceAfter:5});
s.addNotes('Ask students which mistake they made today and how they fixed it. Invite one more real-life example.');
// 16-17 exit
for(const a of [0,1]){add('Exit Ticket','Exit Ticket');s.addText(a?'Check Your Understanding: Answers':'Check Your Understanding',{placeholder:'title'});A(a?'Mark your answers and note anything you need to review.':'Answer both questions on your own, without your notes.',{x:0.5,y:1.3,w:12.3,h:0.45,fontSize:18,color:C.text1,valign:'middle'});
 u.exit.forEach((q,i)=>{const x=0.5+i*6.25;card(x,1.95,6.05,a?4.75:3.35,i?H.aqua:H.pink,'exit card');const t=`**${i+1}. [DOK ${q[0]}]** `+q[1];A(P(a?[[t,{color:H.grey}],['**Answer:** '+q[2],{}]]:[[t,{}]]),{x:x+0.3,y:2.2,w:5.45,h:a?4.3:2.9,fontSize:a?fit([t,q[2]+'answer: '],5.4,4.1,20,14,12):fit([t],5.4,2.8,24,17),color:C.text1,valign:'top',paraSpaceAfter:12})});
 if(!a){card(0.5,5.5,12.3,1.25,H.pale,'formula strip');A([{text:'Formulas that may help:  ',options:{bold:true,color:C.accent3}},...R(u.eqs.slice(0,4).join('      '),{fontFace:'Cambria',bold:true,color:C.text2})],{x:0.8,y:5.55,w:11.7,h:1.15,fontSize:19,valign:'middle'})}
 s.addNotes(a?'Collect and review. Use the trends to plan the next Do Now.':'Written response, individual. Answers: '+plain(u.exit.map((q,i)=>(i+1)+') '+q[2]).join(' ')))}
// 18 close
add('Cover','Review');s.addText('Thank You!',{placeholder:'title'});A('Great work today. Next: watch the video, then try the practice questions.',{x:1.2,y:3.5,w:10.9,h:0.8,fontSize:20,color:'FFFFFF',align:'center',valign:'top'});await strip(6.75);
s.addNotes('End of lesson.');
const f=`${W}/out/${u.id}.pptx`;await pres.writeFile({fileName:f});await applyTheme(f,THEME);console.log(f)}})();
