import cirq
import os
import numpy as np
from utils.quantum_helpers import simulate_circuit, save_counts_and_state, save_circuit_diagram

q = cirq.LineQubit(0)
# Alice encodes random bit in X or Z basis
bit = np.random.randint(2)
basis = np.random.choice(['X', 'Z'])

circuit = cirq.Circuit()
if basis == 'X':
    if bit:
        circuit.append(cirq.X(q))
else:  
    if bit:
        circuit.append(cirq.H(q))
bob_basis = np.random.choice(['X', 'Z'])
if bob_basis == 'X':
    circuit.append(cirq.H(q))

circuit.append(cirq.measure(q, key='bob'))
state_vector, counts = simulate_circuit(circuit, [q])
folder = os.path.join(os.path.dirname(__file__), 'outputs')
save_counts_and_state(state_vector, counts, os.path.join(folder, 'results.json'))
save_circuit_diagram(circuit, folder)
print("BB84 completed!")
print("Counts:", counts)
