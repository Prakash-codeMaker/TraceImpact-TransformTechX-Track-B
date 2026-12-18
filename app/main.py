from __future__ import annotations
import base64, gzip, hashlib, json, time
from pathlib import Path
from typing import Any, Literal
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from .impact_engine import ImpactEngine
from .explanation import generate_explanations

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / 'data'
RESULTS_DIR = ROOT / 'results'
RESULTS_DIR.mkdir(exist_ok=True)
TABLE_NAMES = ['products','assemblies','components','bom_lines','tests','documents','change_requests']

def load_data():
    """Load the compact, deterministic synthetic dataset bundle."""
    bundle_path = DATA_DIR / 'dataset_bundle.json.gz.b64'
    if bundle_path.exists():
        encoded = bundle_path.read_text(encoding='ascii').strip()
        return json.loads(gzip.decompress(base64.b64decode(encoded)).decode('utf-8'))
    # Fallback for developers who unpack the original source ZIP.
    return {name: json.loads((DATA_DIR / f'{name}.json').read_text(encoding='utf-8')) for name in TABLE_NAMES}

DATA = load_data()
ENGINE = ImpactEngine(DATA)
REQUESTS = {r['request_id']: r for r in DATA['change_requests']}
DATASET_HASH = hashlib.sha256(
    json.dumps({name: DATA[name] for name in sorted(TABLE_NAMES)}, sort_keys=True, separators=(',', ':')).encode('utf-8')
).hexdigest()
app = FastAPI(title='TraceImpact - TTX Track B', version='1.1.0', description='Synthetic, auditable engineering change-impact analysis demo')
app.mount('/static', StaticFiles(directory=ROOT / 'app' / 'static'), name='static')


class ChangeRequestInput(BaseModel):
    """Strict JSON input for the paste/edit request workflow."""
    model_config = ConfigDict(extra='forbid')

    request_id: str = Field(min_length=1, max_length=40)
    change_type: Literal['replace part', 'remove part', 'new supplier, same spec']
    component_id: str = Field(min_length=1, max_length=40)
    requested_by: str | None = Field(default=None, max_length=80)
    replacement_component_id: str | None = Field(default=None, max_length=40)
    replacement_part_number: str | None = Field(default=None, max_length=80)
    current_supplier: str | None = Field(default=None, max_length=120)
    proposed_supplier: str | None = Field(default=None, max_length=120)
    specification_unchanged: bool | None = None


@app.get('/')
def index():
    return FileResponse(ROOT / 'app' / 'static' / 'index.html')


@app.get('/api/health')
def health():
    return {'status': 'ok', 'dataset_hash': DATASET_HASH, 'synthetic_only': True, 'request_count': len(REQUESTS)}


@app.get('/api/change-requests')
def change_requests():
    component_by_id = {c['component_id']: c for c in DATA['components']}
    return [
        {**r, 'part_number': component_by_id[r['component_id']]['part_number'], 'request_json': r}
        for r in REQUESTS.values()
    ]


def _run_impact(request: dict[str, Any], request_source: str):
    start = time.perf_counter()
    try:
        result = ENGINE.analyze(request)
    except ValueError as exc:
        raise HTTPException(422, str(exc)) from exc
    explanations, usage = generate_explanations(result)
    for group in ('assemblies', 'tests', 'documents'):
        key = {'assemblies': 'assembly_id', 'tests': 'test_id', 'documents': 'doc_id'}[group]
        for item in result[group]:
            item['explanation'] = explanations.get(item[key], 'No explanation generated.')
    elapsed_ms = round((time.perf_counter() - start) * 1000, 3)
    result['run_metadata'] = {
        'elapsed_ms': elapsed_ms,
        'llm_usage': usage,
        'dataset_hash': DATASET_HASH,
        'engine': 'deterministic_rules_plus_explanation_layer',
        'timestamp_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
        'request_source': request_source,
    }
    with (RESULTS_DIR / 'run_log.jsonl').open('a', encoding='utf-8') as f:
        f.write(json.dumps({'request_id': request['request_id'], 'elapsed_ms': elapsed_ms,
                            'llm_usage': usage, 'dataset_hash': DATASET_HASH}) + '\n')
    return result


@app.get('/api/impact/{request_id}')
def impact(request_id: str):
    if request_id not in REQUESTS:
        raise HTTPException(404, 'Unknown change request')
    return _run_impact(REQUESTS[request_id], 'predefined_synthetic')


@app.post('/api/impact')
def analyze_pasted_change_request(request: ChangeRequestInput):
    """Analyze a pasted JSON change request after strict schema and catalogue validation."""
    return _run_impact(request.model_dump(exclude_none=True), 'pasted_json')


@app.get('/api/records/{record_id}')
def record(record_id: str):
    key_map = {'products': 'product_id', 'assemblies': 'assembly_id', 'components': 'component_id',
               'bom_lines': 'bom_line_id', 'tests': 'test_id', 'documents': 'doc_id'}
    for table, key in key_map.items():
        for row in DATA[table]:
            if row.get(key) == record_id:
                return {'table': table, 'record': row}
    raise HTTPException(404, 'Record ID not found in synthetic dataset')


@app.get('/api/evaluation')
def evaluation():
    path = RESULTS_DIR / 'metrics.json'
    if not path.exists():
        return {'status': 'not_run', 'how_to_run': 'python scripts/evaluate.py'}
    return json.loads(path.read_text(encoding='utf-8'))
