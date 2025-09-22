import cirq
import os
from utils.quantum_helpers import simulate_circuit, save_counts_and_state, save_circuit_diagram

q0, q1 = cirq.LineQubit.range(2)
circuit = cirq.Circuit([
    cirq.H(q0),
    cirq.CNOT(q0, q1),
    cirq.X(q0),
    cirq.X(q1),
    cirq.CNOT(q0, q1),
    cirq.H(q0),
    cirq.measure(q0, q1)
])

state_vector, counts = simulate_circuit(circuit, [q0, q1])
folder = os.path.join(os.path.dirname(__file__), 'outputs')
save_counts_and_state(state_vector, counts, os.path.join(folder, 'results.json'))
save_circuit_diagram(circuit, folder)
print("Superdense coding completed!")
print("Counts:", counts)
