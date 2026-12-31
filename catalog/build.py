"""Rebuild the public, self-contained catalog from a pinned upstream CSV."""
import csv, json, re, sys, hashlib
from pathlib import Path
from urllib.parse import urlsplit
base=Path(__file__).resolve().parent
raw=Path(sys.argv[1])
if hashlib.sha256(raw.read_bytes()).hexdigest()!='8fc45bca0021c2eeb5bfb1bfa9b673c397ba26064f0291d83a368172a2b1ed7c':
    raise SystemExit('上游文件不匹配，请核实来源、许可、字段和记录数')
with raw.open(encoding='utf-8-sig',newline='') as f:
    rows=list(csv.DictReader(f))
industries='农业 汽车 跨行业 网络安全 教育 能源 金融 公共服务 医疗 旅游酒店 法务合规 制造业 广告营销 文娱体育 公益 其他 专业服务 房地产建筑 零售电商 机器人 机器人自动化 科技 通信 交通物流'.split()
labels=dict(zip(sorted({r['Use Case Industry'] for r in rows}),industries))
terms={
 '工厂 生产 制造业':r'manufactur|factory|industrial',
 '询价 报价 核价':r'\bquote[s]?\b|quoting|quotation|\brfq\b',
 '定价 价格':r'pricing|price optim',
 '质检 检测 缺陷':r'inspection|defect|quality control|quality assurance',
 '销售 跟进 商机':r'\bsales\b|lead scoring|crm',
 '会议 录音 转写':r'transcri|meeting summar|speech.to.text',
 '供应链 采购 库存':r'supply chain|procurement|inventory',
 '客服 客户服务':r'customer (service|support)|contact cent',
 '知识库 检索':r'knowledge base|retrieval|\brag\b',
 '单据 文档 提取':r'document|invoice|\bocr\b',
 '巡检 维护 设备':r'maintenance|equipment|inspection',
 '排产 调度':r'scheduling|production planning',
 '财务 对账':r'accounting|reconciliation|financial reporting',
 '外贸 跨境':r'cross.border|international trade',
 '智能体':r'agentic|ai agent'}
items=[]
for i,line in enumerate((base/'resources.tsv').read_text().splitlines(),1):
    repo,name,note,tags=line.split('|')
    items.append([f'REF-{i:02}','技术参考','跨行业',repo,name,tags,note,'https://github.com/'+repo])
for r in rows:
    url=r['Source URL'].splitlines()[0].split()[-1]
    if url.startswith('www.'):url='https://'+url
    if urlsplit(url).scheme not in ('https','http') or not urlsplit(url).hostname:url=''
    text=' '.join(r[k] for k in ['Use Case Title','Description','Subindustry Tags','Use Case Domain']).lower()
    tags=' '.join(k for k,v in terms.items() if re.search(v,text))
    items.append([r['CaseID'],'外部案例',labels[r['Use Case Industry']],r['Organization'],r['Use Case Title'],tags,r['Use Case Domain']+' · '+r['Use Case Industry'],url])
assert len(rows)==3023 and len(set(x[0] for x in items))==len(items)
payload=json.dumps(items,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
(base/'index.html').write_text((base/'page.tpl').read_text().replace('/*CATALOG*/',payload))
