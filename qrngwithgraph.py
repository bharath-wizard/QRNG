from qiskit import QuantumCircuit, transpile
from qiskit_ibm_runtime import QiskitRuntimeService, Sampler
import matplotlib.pyplot as plt

# Load stored credentials
service = QiskitRuntimeService()

# Select real backend
backend = service.least_busy(simulator=False)
print("Backend:", backend.name)

# Create circuit
qc = QuantumCircuit(1,1)
qc.h(0)
qc.measure(0,0)

# Transpile for hardware
qc = transpile(qc, backend)

# Increase shots
shots = 1024

sampler = Sampler(backend)
job = sampler.run([qc], shots=shots)

result = job.result()

# Extract counts
counts = result[0].data.c.get_counts()

print("Counts:", counts)

# Plot graph
labels = list(counts.keys())
values = list(counts.values())

plt.bar(labels, values)
plt.xlabel("Quantum Bit")
plt.ylabel("Counts")
plt.title("Quantum Random Number Distribution")
plt.show()