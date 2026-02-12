from qiskit import QuantumCircuit
import numpy as np
import matplotlib.pyplot as plt

qc = QuantumCircuit(10)

# --- Phase-flip protection (repetition in X-basis) ---
qc.h(0)
qc.cx(0, 1)
qc.h(1)
qc.cx(1, 4)
qc.cx(1, 7)
qc.h(1)
qc.h(4)
qc.h(7)
for i in [1, 4, 7]:
    qc.cx(i, i + 1)
    qc.cx(i, i + 2)
qc.barrier(label="expose logical")
qc.h(0)
qc.draw("mpl")
plt.show()

from qiskit.qasm2 import dump
dump(qc, "shor9qubits.qasm")  # writes QASM2 to file