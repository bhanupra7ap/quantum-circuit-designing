"""
Bell state circuit example.

Output reference: ![NOT gate output](assets/not_gate.png)
"""

from qiskit import QuantumCircuit

# 1. Create a circuit with 1 qubit and 1 classical bit
qc = QuantumCircuit(1, 1)

# 2. Apply an X-gate (NOT gate) to qubit 0
qc.x(0)

# 3. Measure qubit 0 and store the result in classical bit 0
qc.measure(0, 0)

# 4. Print the circuit diagram directly in your WSL terminal
print(qc.draw())

# q: Your qubit wire, passing through an [ X ] box, then a measurement meter M.
# c: Your classical bit wire, receiving the arrow from the measurement.