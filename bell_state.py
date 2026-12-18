"""
Bell state circuit example.

Output reference: ![Bell state output](assets/bell_state.png)
![with qc.x(1)](assets/bell_state_inversed.png)
"""

from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

# 1. Create a circuit with 2 qubits and 2 classical bits
qc = QuantumCircuit(2, 2)

# 2. Put qubit 0 into superposition
qc.h(0)

# to make the qubits anti-correlated make
# qc.x(1)
# 3. Entangle qubit 0 (control) with qubit 1 (target)
qc.cx(0, 1)

# 4. Measure both qubits into their matching classical bits
qc.measure([0, 1], [0, 1])

# Print the circuit diagram
print(qc.draw())

# 5. Simulate for 1,000 shots
sampler = StatevectorSampler()
job = sampler.run([qc], shots=1000)
result = job.result()[0]

counts = result.data.c.get_counts()
print("\nMeasurement results (1,000 shots):", counts)


# The diagram: Qubit q_0 goes through [ H ], then connects vertically with a dot (■) down to a plus-in-a-circle (⊕) on q_1—that's the CNOT gate.
# The counts: Something like {'00': 497, '11': 503}. Notice what is missing: '01' and '10' never appear. Even though each qubit looks random on its own, they always agree.
# Add qc.x(1) right before qc.cx(0, 1) and run it again. Now qubit 1 starts as 1, so the two qubits become anti-correlated—you'll only ever see '01' and '10'.