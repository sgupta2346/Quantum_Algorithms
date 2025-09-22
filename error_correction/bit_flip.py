import cirq
import os
from utils.quantum_helpers import simulate_circuit, save_counts_and_state, save_circuit_diagram

q0, q1, q2 = cirq.LineQubit.range(3)

circuit = cirq.Circuit([
    cirq.H(q0),
    cirq.CNOT(q0, q1),
    cirq.CNOT(q0, q2)
])
circuit.append(cirq.X(q1))
circuit.append([
    cirq.CNOT(q0, q1),
    cirq.CNOT(q0, q2),
    cirq.measure(q0, q1, q2)
])
state_vector, counts = simulate_circuit(circuit, [q0, q1, q2])
folder = os.path.join(os.path.dirname(__file__), 'outputs')
save_counts_and_state(state_vector, counts, os.path.join(folder, 'results.json'))
save_circuit_diagram(circuit, folder)
print("Quantum error detection completed!")
print("Counts:", counts)
