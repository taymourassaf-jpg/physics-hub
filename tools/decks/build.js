const pptxgen=require('pptxgenjs');const React=require('react');const RDS=require('react-dom/server');const sharp=require('sharp');
const fa=require('react-icons/fa');const {applyTheme}=require(process.env.SKILL+'/scripts/apply_theme.js');
const data=require('./data.json');const only=process.argv[2];
const THEME={name:'Physics Hub',headFontFace:'Calibri',bodyFontFace:'Calibri',colors:{dk1:'14203F',lt1:'FFFFFF',dk2:'1B2A6B',lt2:'EEF2FF',accent1:'2340D8',accent2:'FF6B4A',accent3:'14A06B',accent4:'F2B230',accent5:'7A8BD8',accent6:'5B6478',hlink:'2340D8',folHlink:'6B4ADB'}};
const TR={gen:'General Physics',ap1:'AP Physics 1',ap2:'AP Physics 2',apcm:'AP C: Mechanics',apce:'AP C: E&M',ibsl:'IB SL',ibhl:'IB HL'};
const ic={};async function icon(name,color){const k=name+color;if(ic[k])return ic[k];const svg=RDS.renderToStaticMarkup(React.createElement(fa[name],{color:'#'+color,size:256}));const b=await sharp(Buffer.from(svg)).png().toBuffer();return ic[k]='image/png;base64,'+b.toString('base64')}
function sub(txt,base){const out=[];let last=0;const re=/_([A-Za-z0-9,½]+)/g;let m;while((m=re.exec(txt))){if(m.index>last)out.push({text:txt.slice(last,m.index),options:{...base}});out.push({text:m[1],options:{...base,subscript:true}});last=re.lastIndex}if(last<txt.length)out.push({text:txt.slice(last),options:{...base}});return out}
function runs(txt,base){// **bold** -> runs
 const out=[];txt.split(/(\*\*[^*]+\*\*)/).forEach(p=>{if(!p)return;const b=p.startsWith('**');out.push({text:b?p.slice(2,-2):p,options:{...base,bold:b||!!base.bold}})});return out}
(async()=>{for(const u of data){if(only&&u.id!==only)continue;
 const pres=new pptxgen();pres.layout='LAYOUT_16x9';pres.theme={headFontFace:THEME.headFontFace,bodyFontFace:THEME.bodyFontFace};pres.title=u.title;pres.author='Physics Hub';
 const C=pres.SchemeColor;
 pres.defineSlideMaster({title:'Dark',background:{color:THEME.colors.dk2},objects:[
  {placeholder:{options:{name:'title',type:'title',x:0.6,y:1.55,w:6.2,h:1.5,fontSize:40,bold:true,color:C.background1,valign:'bottom',align:'left',margin:0},text:''}},
  {placeholder:{options:{name:'body',type:'body',x:0.6,y:3.2,w:6.0,h:0.9,fontSize:16,color:'C9D3FF',valign:'top',align:'left',margin:0},text:''}}]});
 pres.defineSlideMaster({title:'Content',background:{color:THEME.colors.lt1},
  objects:[{placeholder:{options:{name:'title',type:'title',x:0.5,y:0.3,w:8.2,h:0.75,fontSize:30,bold:true,color:C.text2,valign:'middle',align:'left',margin:0},text:''}},
   {text:{text:'Physics Hub · '+u.title,options:{x:0.5,y:5.2,w:7,h:0.3,fontSize:10,color:C.accent6,margin:0}}}],
  slideNumber:{x:9.0,y:5.2,w:0.5,h:0.3,fontSize:10,color:THEME.colors.accent6,align:'right'}});
 const S=(sec)=>pres.addSlide({masterName:'Content'});
 const card=(s,x,y,w,h,fill,name)=>s.addShape(pres.shapes.ROUNDED_RECTANGLE,{x,y,w,h,rectRadius:0.12,fill:{color:fill},line:{color:fill},objectName:name});
 const head=async(s,icn,title,col=THEME.colors.accent1)=>{s.addText(title,{placeholder:'title'});s.addShape(pres.shapes.OVAL,{x:8.95,y:0.32,w:0.62,h:0.62,fill:{color:col},line:{color:col},objectName:'icon circle'});s.addImage({data:await icon(icn,'FFFFFF'),x:9.1,y:0.47,w:0.32,h:0.32,altText:''})};
 // 1 title
 let s=pres.addSlide({masterName:'Dark'});
 s.addText(u.title,{placeholder:'title'});s.addText(u.blurb,{placeholder:'body'});
 let cx=0.6;for(const t of u.tracks){const w=0.22+TR[t].length*0.085;s.addShape(pres.shapes.ROUNDED_RECTANGLE,{x:cx,y:4.35,w,h:0.38,rectRadius:0.19,fill:{color:'2F3F8F'},line:{color:'2F3F8F'}});s.addText(TR[t],{x:cx,y:4.35,w,h:0.38,fontSize:12,color:'FFFFFF',align:'center',valign:'middle',margin:0,isTextBox:true});cx+=w+0.12}
 // motif: projectile arc of dots + coral ball
 for(let i=0;i<9;i++){const t=i/8;const x=7.0+t*2.4,y=3.9-Math.sin(t*Math.PI)*2.3;s.addShape(pres.shapes.OVAL,{x,y,w:0.09,h:0.09,fill:{color:'7A8BD8'},line:{color:'7A8BD8'}})}
 s.addShape(pres.shapes.OVAL,{x:8.1,y:1.45,w:0.42,h:0.42,fill:{color:THEME.colors.accent2},line:{color:THEME.colors.accent2},objectName:'ball'});
 s.addImage({data:await icon('FaAtom','FFFFFF'),x:0.6,y:0.55,w:0.5,h:0.5,altText:''});s.addText('PHYSICS HUB',{x:1.25,y:0.6,w:3,h:0.4,fontSize:14,bold:true,color:'FFFFFF',charSpacing:3,margin:0,isTextBox:true});
 // 2 goals
 s=S();await head(s,'FaBullseye','What you will learn');
 for(let i=0;i<u.goals.length;i++){const y=1.35+i*1.15;card(s,0.5,y,9.0,0.95,THEME.colors.lt2,'goal card');s.addShape(pres.shapes.OVAL,{x:0.75,y:y+0.18,w:0.6,h:0.6,fill:{color:THEME.colors.accent1},line:{color:THEME.colors.accent1}});s.addText(String(i+1),{x:0.75,y:y+0.18,w:0.6,h:0.6,fontSize:20,bold:true,color:'FFFFFF',align:'center',valign:'middle',margin:0,isTextBox:true});s.addText(u.goals[i],{x:1.6,y,w:7.7,h:0.95,fontSize:18,color:C.text1,valign:'middle',margin:0,isTextBox:true})}
 // 3 key ideas
 const paras=u.lesson.split('\n\n').filter(p=>!p.startsWith('= ')&&!/^Type large/.test(p));
 s=S();await head(s,'FaLightbulb','Key ideas',THEME.colors.accent4);
 const n=paras.length,cw=(9.0-(n-1)*0.3)/n;
 for(let i=0;i<n;i++){const x=0.5+i*(cw+0.3);card(s,x,1.3,cw,3.6,THEME.colors.lt2,'idea card');s.addText(runs(paras[i],{fontSize:n>2?14:16,color:THEME.colors.dk1}),{x:x+0.25,y:1.5,w:cw-0.5,h:3.2,valign:'top',margin:0,paraSpaceAfter:6,isTextBox:true})}
 // 4 equations
 const eqs=u.lesson.split('\n\n').filter(p=>p.startsWith('= ')).flatMap(p=>p.slice(2).split(/ {2}· {2}/)).map(e=>e.trim()).filter(Boolean);
 s=S();await head(s,'FaSquareRootAlt','Key equations');
 const cols=eqs.length<=2?eqs.length:eqs.length===4?2:3,rows=Math.ceil(eqs.length/cols),ew=(9.0-(cols-1)*0.3)/cols,eh=Math.min(1.5,(3.6-(rows-1)*0.3)/rows);
 eqs.forEach((e,i)=>{const r=Math.floor(i/cols),c=i%cols,x=0.5+c*(ew+0.3),y=1.35+r*(eh+0.3);card(s,x,y,ew,eh,THEME.colors.lt2,'equation card');s.addText(sub(e,{fontSize:e.length>34?15:e.length>24?18:22,bold:true,color:THEME.colors.accent1,fontFace:'Cambria Math'}),{x:x+0.15,y,w:ew-0.3,h:eh,align:'center',valign:'middle',margin:0,isTextBox:true})});
 // 5 worked example
 s=S();await head(s,'FaPencilAlt','Worked example',THEME.colors.accent3);
 card(s,0.5,1.3,3.9,3.6,THEME.colors.dk2,'problem card');s.addText([{text:'PROBLEM',options:{fontSize:11,bold:true,color:'C9D3FF',charSpacing:2,breakLine:true}},{text:u.ex.q,options:{fontSize:16,color:'FFFFFF'}}],{x:0.75,y:1.5,w:3.4,h:3.2,valign:'top',margin:0,paraSpaceAfter:8,isTextBox:true});
 const st=u.ex.steps;const sh=Math.min(0.8,(2.5-(st.length-1)*0.15)/st.length);
 st.forEach((t,i)=>{const y=1.3+i*(sh+0.15);s.addShape(pres.shapes.OVAL,{x:4.75,y:y+(sh-0.42)/2,w:0.42,h:0.42,fill:{color:THEME.colors.accent3},line:{color:THEME.colors.accent3}});s.addText(String(i+1),{x:4.75,y:y+(sh-0.42)/2,w:0.42,h:0.42,fontSize:14,bold:true,color:'FFFFFF',align:'center',valign:'middle',margin:0,isTextBox:true});s.addText(sub(t,{fontSize:14,color:THEME.colors.dk1}),{x:5.35,y,w:4.15,h:sh,valign:'middle',margin:0,isTextBox:true})});
 card(s,4.75,4.0,4.75,0.9,'FFE9E3','answer card');s.addText([{text:'Answer  ',options:{bold:true,color:THEME.colors.accent2}},...sub(u.ex.ans,{bold:true,color:THEME.colors.dk1})],{x:5.0,y:4.0,w:4.35,h:0.9,fontSize:17,valign:'middle',margin:0,isTextBox:true});
 // 6 mistakes
 s=S();await head(s,'FaExclamationTriangle','Common mistakes',THEME.colors.accent2);
 const warn=await icon('FaTimesCircle',THEME.colors.accent2);
 u.mistakes.forEach((t,i)=>{const x=0.5+i*3.1;card(s,x,1.35,2.8,2.9,'FFF1ED','mistake card');s.addImage({data:warn,x:x+0.25,y:1.6,w:0.5,h:0.5,altText:''});s.addText(t,{x:x+0.25,y:2.3,w:2.3,h:1.8,fontSize:15,color:THEME.colors.dk1,valign:'top',margin:0,isTextBox:true})});
 // 7 check
 s=S();await head(s,'FaQuestion','Check your understanding',THEME.colors.accent5);
 s.addText(u.chk.q,{x:0.5,y:1.2,w:9.0,h:0.9,fontSize:19,bold:true,color:THEME.colors.dk1,valign:'middle',margin:0,isTextBox:true});
 const L='ABCD';u.chk.o.forEach((o,i)=>{const r=Math.floor(i/2),c=i%2,x=0.5+c*4.6,y=2.3+r*1.35;card(s,x,y,4.4,1.1,THEME.colors.lt2,'option '+L[i]);s.addShape(pres.shapes.OVAL,{x:x+0.25,y:y+0.27,w:0.56,h:0.56,fill:{color:'FFFFFF'},line:{color:THEME.colors.accent1,width:1.5}});s.addText(L[i],{x:x+0.25,y:y+0.27,w:0.56,h:0.56,fontSize:16,bold:true,color:THEME.colors.accent1,align:'center',valign:'middle',margin:0,isTextBox:true});s.addText(o,{x:x+1.0,y,w:3.25,h:1.1,fontSize:16,color:THEME.colors.dk1,valign:'middle',margin:0,isTextBox:true})});
 s.addNotes('Answer: '+L[u.chk.c]+'. '+u.chk.why);
 // 8 answer + next
 s=S();await head(s,'FaCheck','Answer and next steps',THEME.colors.accent3);
 card(s,0.5,1.3,5.2,3.6,'E6F6EF','answer card');
 s.addText([{text:'Answer: '+L[u.chk.c],options:{fontSize:26,bold:true,color:THEME.colors.accent3,breakLine:true}},{text:u.chk.o[u.chk.c],options:{fontSize:18,bold:true,color:THEME.colors.dk1,breakLine:true}},{text:u.chk.why,options:{fontSize:15,color:THEME.colors.dk1}}],{x:0.8,y:1.5,w:4.6,h:3.2,valign:'top',margin:0,paraSpaceAfter:10,isTextBox:true});
 const nx=[...u.videos.slice(0,2).map(v=>'Watch: '+v.replace(/^Crash Course Physics #\d+:\s*/,'Crash Course: ')),'Practise the MCQ and FRQ on Physics Hub','Take the unit quiz for a grade'];
 card(s,6.0,1.3,3.5,3.6,THEME.colors.lt2,'next card');
 s.addText([{text:'Keep going',options:{fontSize:17,bold:true,color:THEME.colors.dk2,breakLine:true}},...nx.map((t,i)=>({text:t,options:{fontSize:13,color:THEME.colors.dk1,bullet:true,breakLine:i<nx.length-1}}))],{x:6.25,y:1.5,w:3.05,h:3.2,valign:'top',margin:0,paraSpaceAfter:8,isTextBox:true});
 const f=`out/${u.id}.pptx`;await pres.writeFile({fileName:f});await applyTheme(f,THEME);console.log(f)}})();
