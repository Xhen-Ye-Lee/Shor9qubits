This little project show the detail of famous Shor's 9 qubits, a typical example in the quantum error correction code(QECC). The encoder plays an important role in QECC, which absorb a general input state of $1$ qubit and output a state of $9$ qubit. The information the input state contained, the amplitude, is spread into $9$ qubits thus more susceptible to error.
I use Qiskit to build the main gate of the encoder in [encoder_qiskit](encoder_qiskit.py). This file do two functions: First, it generates the file [shor9qubits](shor9qubits.qasm), which writes the quantum gates into assembly level code. Second, it generate such figure, for visiability:
![Shor 9-qubit circuit](qc.png)
Qubit $q_0$ is for input and qubits $q_1\sim q_9$ is initially set to $\ket{0}$. At last, the qubit $q_0$ is measured in computational basis and $q_1\sim q_9$ is the output states. Without losing generality, the measured result of $q_0$ is always considered as $\ket{0}$.
What's more, recent research shows that in the sense of ZX-calculus of quantum tensor network, the QECC can be describe by concatenation of grpah. Therefore I use PyZX to import the encoder into ZX graph and simplify the graph with the re-write rules of ZX-calculus. The ZX-graph before simplified is
![ZX-graph before modified](ZX_before_modified.png)
and the graph after simplified is
![ZX-graph after modified](ZX_modified.png)
One can say that the information of the input state is distributed to the $9$ qubits.