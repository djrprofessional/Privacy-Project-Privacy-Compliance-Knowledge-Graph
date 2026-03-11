from fastapi import FastAPI, HTTPException
import networkx as nx

app = FastAPI(title='Privacy Compliance Knowledge Graph', version='1.0.0')
G = nx.DiGraph()

EDGES = [
    ('GDPR', 'requires', 'Data Minimization'),
    ('GDPR', 'requires', 'Lawful Basis'),
    ('GDPR', 'requires', 'Access Rights'),
    ('CCPA/CPRA', 'requires', 'Consumer Notice'),
    ('CCPA/CPRA', 'requires', 'Access Rights'),
    ('HIPAA', 'requires', 'Access Control'),
    ('HIPAA', 'requires', 'Audit Logging'),
    ('Data Minimization', 'implemented_by', 'Field-Level Review'),
    ('Lawful Basis', 'implemented_by', 'Purpose Registry'),
    ('Access Rights', 'implemented_by', 'DSAR Workflow'),
    ('Consumer Notice', 'implemented_by', 'Privacy Notice Management'),
    ('Access Control', 'implemented_by', 'Role-Based Access Control'),
    ('Audit Logging', 'implemented_by', 'Immutable Event Log'),
]
for source, relation, target in EDGES:
    G.add_edge(source, target, relation=relation)

@app.get('/')
def root():
    return {'message': 'Privacy Compliance Knowledge Graph is running.'}

@app.get('/regulations')
def regulations():
    return sorted([n for n in G.nodes if n in {'GDPR', 'CCPA/CPRA', 'HIPAA'}])

@app.get('/controls/{regulation}')
def controls(regulation: str):
    if regulation not in G.nodes:
        raise HTTPException(status_code=404, detail='Regulation not found')
    principles = list(G.successors(regulation))
    mapped = {}
    for principle in principles:
        mapped[principle] = list(G.successors(principle))
    return {'regulation': regulation, 'controls': mapped}
