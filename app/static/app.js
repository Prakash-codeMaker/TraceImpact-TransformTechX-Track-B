const $ = (id) => document.getElementById(id);
let requests = [];
const esc = (s) => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const linkIds = (ids=[]) => ids.map(id => `<a class="source-link" target="_blank" rel="noreferrer" href="/api/records/${encodeURIComponent(id)}">${esc(id)}</a>`).join('');
async function init(){
  try {
    const [r,h] = await Promise.all([fetch('/api/change-requests'),fetch('/api/health')]);
    if (!r.ok || !h.ok) throw new Error('API initialization failed');
    requests = await r.json(); const health = await h.json();
    $('requestSelect').innerHTML = requests.map(x => `<option value="${esc(x.request_id)}">${esc(x.request_id)} · ${esc(x.part_number)} · ${esc(x.change_type)}</option>`).join('');
    $('datasetMeta').textContent = `${health.request_count} requests · synthetic dataset`;
    updateDescription();
    $('requestSelect').addEventListener('change',updateDescription);
    $('runButton').addEventListener('click',runAnalysis);
    $('restoreRequest').addEventListener('click',updateDescription);
  } catch(e){ $('datasetMeta').textContent='Unable to load API'; $('requestDescription').textContent='Start the FastAPI server and refresh.'; }
}
function updateDescription(){
  const r=requests.find(x=>x.request_id===$('requestSelect').value); if(!r)return;
  const detail = r.change_type==='new supplier, same spec' ? 'Supplier changes while specification remains unchanged; test/document scope is deliberately restricted.' : 'Part replacement/removal; all four impact rules apply.';
  $('requestDescription').textContent = `${r.request_id} changes ${r.part_number} (${r.component_id}) · ${r.change_type}. ${detail}`;
  $('requestJson').value = JSON.stringify(r.request_json, null, 2);
  $('requestStatus').textContent = 'Loaded selected synthetic example. Edit the JSON or paste another request, then analyze.';
  $('requestStatus').className = 'request-status';
}
function renderList(target,items,kind){
  if(!items.length){$(target).innerHTML='<div class="empty-list">No items matched the supplied rules.</div>';return;}
  $(target).innerHTML=items.map(item=>{
    const id=kind==='assemblies'?item.assembly_id:kind==='tests'?item.test_id:item.doc_id;
    const title=kind==='assemblies'?item.name:kind==='tests'?item.name:item.title;
    const sub=kind==='assemblies'?`${item.product_name} · ${item.product_id} · Rev ${item.revision}`:kind==='tests'?item.type:item.type;
    const level=kind==='assemblies'?`<span class="level ${item.impact_level}">${item.impact_level}</span>`:'';
    return `<article class="impact-item"><div class="item-top"><div><div class="item-name">${esc(title)} <span style="color:#8a96a5;font:10px ui-monospace,monospace">${esc(id)}</span></div><div class="item-sub">${esc(sub)}</div></div>${level}</div><p class="reason">${esc(item.explanation)}</p><div class="source-row">${linkIds(item.evidence_ids||[])}</div></article>`;
  }).join('');
}
async function runAnalysis(){
  const raw=$('requestJson').value;
  let payload;
  try { payload = JSON.parse(raw); }
  catch(e) { $('requestStatus').textContent = `Invalid JSON: ${e.message}`; $('requestStatus').className='request-status error'; return; }
  $('runButton').disabled=true;$('runButton').textContent='Analyzing…';
  $('requestStatus').textContent='Validating request and computing impact…';$('requestStatus').className='request-status';
  try{
    const response=await fetch('/api/impact', {method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)});
    const responseBody=await response.json();
    if(!response.ok) throw new Error(responseBody.detail || 'Request was rejected');
    const data=responseBody;
    $('emptyState').classList.add('hidden');$('results').classList.remove('hidden');
    $('metrics').innerHTML=[
      ['Assemblies',data.summary.assemblies,'Direct + all parents'],
      ['Tests',data.summary.tests,'Applicable under change rules'],
      ['Documents',data.summary.documents,'Controlled records in scope'],
      ['Runtime',`${data.run_metadata.elapsed_ms} ms`,'End-to-end local run']
    ].map(m=>`<div class="metric"><span>${esc(m[0])}</span><strong>${esc(m[1])}</strong><small>${esc(m[2])}</small></div>`).join('');
    const policyText = data.policy_applied==='full_rules_1_to_4' ? 'Policy: Replace/remove part - direct use, upward parent propagation, assembly/class test rules and assembly/class document rules are applied.' : 'Policy: New supplier, same spec - assemblies remain in scope; only incoming-inspection tests and supplier-qualification documents are included.';
    $('policyStrip').textContent = policyText + (data.review_warnings?.length ? ` Review warning: ${data.review_warnings.join(' ')}` : '');
    $('assemblyCount').textContent=data.summary.assemblies;$('testCount').textContent=data.summary.tests;$('documentCount').textContent=data.summary.documents;
    renderList('assemblyList',data.assemblies,'assemblies');renderList('testList',data.tests,'tests');renderList('documentList',data.documents,'documents');
    $('traceability').textContent=`Direct BOM evidence: ${data.traceability.direct_bom_line_ids.length} record(s). Affected hierarchy nodes: ${data.traceability.affected_assembly_ids.length}. Every listed item carries source IDs.`;
    $('evidenceLinks').innerHTML=linkIds(data.traceability.direct_bom_line_ids.concat(data.traceability.affected_assembly_ids));
    $('datasetHash').textContent=data.run_metadata.dataset_hash.slice(0,16)+'…';
    const u=data.run_metadata.llm_usage;
    const tokenLabel=(u.input_tokens===null||u.output_tokens===null)?'usage unknown':`${u.input_tokens+u.output_tokens} tokens`;
    const validationLabel = Number.isFinite(u.expected_explanations) ? ` · model accepted ${u.model_explanations_accepted}/${u.expected_explanations} · fallback ${u.fallback_explanations}` : '';
    $('runMeta').textContent=`${u.provider} explanation · ${tokenLabel} · ${u.cost_usd===null?'cost unknown':'$'+Number(u.cost_usd).toFixed(5)}${validationLabel}`;
    $('requestDescription').textContent = `${data.request_id} changes ${data.component.part_number} (${data.component.component_id}) · ${data.change_type}. Results computed from the validated pasted request.`;
    $('requestStatus').textContent=`Request ${data.request_id} validated. ${data.summary.assemblies + data.summary.tests + data.summary.documents} impact records returned.`;
    $('requestStatus').className='request-status success';
    $('results').scrollIntoView({behavior:'smooth',block:'start'});
  }catch(e){$('requestStatus').textContent=`Analysis failed: ${e.message}`;$('requestStatus').className='request-status error'}finally{$('runButton').disabled=false;$('runButton').innerHTML='Analyze impact <span>→</span>';}
}
init();
