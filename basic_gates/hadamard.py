import os
import cirq
from utils.quantum_helpers import simulate_circuit, save_counts_and_state, save_circuit_diagram, plot_bloch


folder = os.path.join(os.path.dirname(__file__), 'outputs')
os.makedirs(folder, exist_ok=True)

q = cirq.LineQubit(0)

circuit = cirq.Circuit()
circuit.append(cirq.H(q))

state_vector, counts = simulate_circuit(circuit, [q], repetitions=1000)

save_counts_and_state(state_vector, counts, os.path.join(folder, 'results.json'))
save_circuit_diagram(circuit, folder)
plot_bloch(state_vector, folder)
print("Measurement results:", counts)
print("Circuit, results, and Bloch sphere saved in:", folder)
