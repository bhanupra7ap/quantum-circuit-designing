"""
Bell state circuit example.

Output reference: ![coin flip output](assets/coin_flip.png)
"""


from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

# 1. Create a circuit with 1 qubit and 1 classical bit
qc = QuantumCircuit(1, 1)

# 2. Apply a Hadamard gate (H) to put qubit 0 into superposition
qc.h(0)

# 3. Measure qubit 0 into classical bit 0
qc.measure(0, 0)

# Print the circuit diagram
print(qc.draw())

# 4. Run the circuit on a local simulator for 1,000 shots
sampler = StatevectorSampler()
job = sampler.run([qc], shots=1000)
result = job.result()[0]

# 5. Extract and print the measurement counts
counts = result.data.c.get_counts()
print("\nMeasurement results (1,000 shots):", counts)

# The Hadamard gate (H) takes a qubit in state $\vert{}0\rangle$ and puts it into an equal 50/50 superposition of $\vert{}0\rangle$ and $\vert{}1\rangle$.Think of it like spinning a coin: while it's spinning, it isn't strictly heads or tails.The moment you measure it, the superposition collapses into either 0 or 1 at random.Because quantum outcomes are probabilistic, we don't just run a circuit once—we run it many times (called shots) and count the results.
# The diagram: Your qubit wire now passes through an [ H ] box before hitting the measurement meter.
# The counts: Something like {'0': 492, '1': 508} (your exact numbers will vary every time you run the script, just like flipping a real coin 1,000 times).