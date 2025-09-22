import cirq
import os
from utils.quantum_helpers import simulate_circuit, save_counts_and_state, save_circuit_diagram

q = cirq.LineQubit(0)
circuit = cirq.Circuit(cirq.Z(q))

state_vector, counts = simulate_circuit(circuit, [q])
folder = os.path.join(os.path.dirname(__file__), 'outputs')
save_counts_and_state(state_vector, counts, os.path.join(folder, 'results.json'))
save_circuit_diagram(circuit, folder)
print("Pauli-Z completed!")
print("Counts:", counts)
