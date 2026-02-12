import pyzx as zx
circ = zx.Circuit.from_qasm_file("shor9qubits.qasm")
graph = circ.to_graph()
graph.apply_state("/000000000")
graph.apply_effect("0")
zx.draw(graph)
zx.simplify.full_reduce(graph)
zx.draw(graph)
