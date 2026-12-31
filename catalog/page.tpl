<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="referrer" content="no-referrer"><title>FDE · 案例检索台</title>
<style>
*{box-sizing:border-box}body{background:#f6f5ef;color:#19372f;margin:auto;width:min(1140px,92%);font:15px/1.6 system-ui,sans-serif}header,nav,section,footer{display:flex;align-items:center;gap:10px;flex-wrap:wrap}header,footer{padding:20px 0;justify-content:space-between}header{border-bottom:1px solid #cad2c9}b{background:#caf17a;padding:4px 9px}small{color:#4a655c}h1{font-size:clamp(26px,4vw,44px);margin:22px 0 12px;letter-spacing:-.04em}input,select,button{font:inherit;color:inherit;border:1px solid #becdc4;border-radius:6px;padding:9px 13px;background:white;max-width:100%}input{flex:1;min-width:210px;font-size:17px}button{cursor:pointer}button:hover,button:focus{border-color:#145144}button:disabled{opacity:.5}nav{margin-top:14px}nav button{padding:6px 12px;background:transparent}.active{background:#16473b;color:white}a{color:#145746;text-underline-offset:3px}#meta{margin:20px 0 10px}main{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}article{min-width:0;padding:19px;background:white;border:1px solid #d8e0d7;border-radius:8px;display:flex;flex-direction:column;overflow-wrap:anywhere}h2{font-size:18px;line-height:1.4;margin:8px 0}article p{margin:6px 0 16px;color:#466258;font-size:14px}article a{margin-top:auto;align-self:start}article strong{margin-top:14px;font-size:14px}aside{padding:18px 0;border-top:1px solid #ccd5ce;font-size:13px}#mark{color:#854517} @media(max-width:850px){main{grid-template-columns:1fr 1fr}}@media(max-width:580px){main{grid-template-columns:1fr}input{flex-basis:100%}nav{gap:6px}}
</style>
<header><div><b>FDE</b>　案例检索台　<strong id="mark"></strong></div><small>本地搜索 · 仅打开来源时访问外部网站</small></header>
<h1>找一个做过类似事情的团队</h1>
<section><input id="q" type="search" aria-label="搜索案例" placeholder="输入关键词，用空格组合，例如 工厂 质检"><select id="industry" aria-label="应用行业"><option value="">全部应用行业</option></select><button id="reset">重置</button></section>
<nav id="tabs"></nav><nav id="hot"></nav>
<div id="meta" role="status"></div><main></main><footer><button id="prev">← 上一页</button><span id="num"></span><button id="next">下一页 →</button></footer>
<aside>外部案例来自 <a href="https://github.com/abbasmahdi-ai/ai-use-cases-library/tree/6e5ad2f807b100cbcd06ec04fdca3a476999612e">AI Use Cases Library · Abbas Al Mahdi</a>，按 <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a> 精简字段、整理首个来源链接并生成中文关键词。关键词仅用于召回，成效、行业适用性与来源有效性需另行核实。技术参考未做部署验证。</aside>
<script>
const rows=/*CATALOG*/;
const $=s=>document.querySelector(s), q=$('#q'),industry=$('#industry')
function el(tag,txt,parent){const e=document.createElement(tag);e.textContent=txt;parent.append(e);return e}
const internal=rows.some(r=>r[1]==='内部案例')
if(internal)$('#mark').textContent='内部使用 · 请勿转发'
let page=0,type='全部',size=12
for(const t of [...new Set(rows.map(r=>r[2]))].sort((a,b)=>a.localeCompare(b,'zh')))industry.add(new Option(t,t))
for(const t of ['全部',...new Set(rows.map(r=>r[1]))]){
 const b=el('button',t+' '+rows.filter(r=>t==='全部'||r[1]===t).length,$('#tabs'));b.dataset.kind=t;b.onclick=()=>{type=t;run()}
}
for(const t of ['询价','工厂 质检','销售','供应链','录音','知识库'])el('button',t,$('#hot')).onclick=()=>{q.value=t;industry.value='';type='全部';run()}
const keys=rows.map(r=>r.slice(0,7).join(' ').toLowerCase())
function run(newPage=0){
 page=newPage
 for(const b of $('#tabs').children)b.classList.toggle('active',b.dataset.kind===type)
 const words=q.value.toLowerCase().trim().split(/\s+/)
 const hits=rows.filter((r,i)=>(type==='全部'||r[1]===type)&&(!industry.value||r[2]===industry.value)&&words.every(w=>keys[i].includes(w)))
 const pages=Math.max(1,Math.ceil(hits.length/size))
 $('#meta').textContent=hits.length?'找到 '+hits.length+' 条 · 内外部案例与技术参考分开标注':'没有匹配项，试试减少关键词或重置筛选'
 $('#num').textContent=(page+1)+' / '+pages;$('#prev').disabled=!page;$('#next').disabled=page+1>=pages
 const box=$('main');box.replaceChildren()
 for(const [id,k,sector,org,title,tags,info,url] of hits.slice(page*size,page*size+size)){
 const a=el('article','',box);el('small',k+' / '+sector+' · '+id,a);el('strong',org,a);el('h2',title,a);el('p',info,a)
 if(/^https?:\/\//i.test(url)||k==='内部案例'&&/^\.\/library\/[A-Za-z0-9_-]+\.md$/.test(url)){const link=el('a',k==='内部案例'?'查看内部档案 →':'查看来源 ↗',a);link.href=url;link.target='_blank';link.rel='noopener noreferrer'}
 }
}
$('#reset').onclick=()=>{type='全部';q.value=industry.value='';run()}
q.oninput=industry.onchange=()=>run()
for(const [s,n] of [['prev',-1],['next',1]])$('#'+s).onclick=()=>{run(page+n);$('#meta').scrollIntoView()}
run()
</script></html>
