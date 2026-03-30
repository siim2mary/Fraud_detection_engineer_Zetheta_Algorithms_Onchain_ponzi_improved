from graphviz import Digraph

def generate_arch_map():
    dot = Digraph(comment='Zetheta Ponzi Detection Architecture')
    dot.attr(rankdir='LR', size='10,5')

    # Define Styles
    dot.attr('node', shape='box', style='filled', fontname='Arial')

    # Layer 1: Data Source
    with dot.subgraph(name='cluster_0') as c:
        c.attr(label='Data Ingestion Layer', color='blue')
        c.node('A', 'Raw Transaction Ledger\n(JSON/CSV)', fillcolor='lightsteelblue')

    # Layer 2: Core Engine (Logic)
    with dot.subgraph(name='cluster_1') as c:
        c.attr(label='Zetheta Forensic Engine', color='red')
        c.node('B', 'Graph Construction\n(NetworkX)', fillcolor='salmon')
        c.node('C', 'Sustainability Heuristic', fillcolor='salmon')
        c.node('D', 'Topological Cycle Detection', fillcolor='salmon')
        c.node('E', 'Concentration Analysis', fillcolor='salmon')

    # Layer 3: Presentation (UI)
    with dot.subgraph(name='cluster_2') as c:
        c.attr(label='Presentation Layer', color='green')
        c.node('F', 'Streamlit Dashboard\n(app3.py)', fillcolor='lightgreen')
        c.node('G', 'Audit Report\n(JSON Export)', fillcolor='lightgreen')

    # Define Connections (The Flow)
    dot.edge('A', 'B')
    dot.edge('B', 'C')
    dot.edge('B', 'D')
    dot.edge('B', 'E')
    dot.edge('C', 'F')
    dot.edge('D', 'F')
    dot.edge('E', 'F')
    dot.edge('F', 'G')

    # Save and Render
    dot.render('zetheta_architecture', format='png', cleanup=True)
    print("✅ Architecture Map 'zetheta_architecture.png' has been generated!")

if __name__ == "__main__":
    generate_arch_map()