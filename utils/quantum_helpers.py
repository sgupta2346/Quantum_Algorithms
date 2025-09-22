import os
import json
import numpy as np
import cirq
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

def simulate_circuit(circuit, qubits, repetitions=1000):
    sim = cirq.Simulator()
    circuit_copy = circuit.copy()
    for q in qubits:
        circuit_copy.append(cirq.measure(q))
    result = sim.run(circuit_copy, repetitions=repetitions)
    counts = {}
    for k, v in result.data.items():
        bitstring = ''.join(str(b) for b in v.values)
        counts[bitstring] = counts.get(bitstring, 0) + 1
    final_state = sim.simulate(circuit).final_state_vector
    return final_state, counts

def save_counts_and_state(state_vector, counts, filepath):
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    state_list = [[float(c.real), float(c.imag)] for c in state_vector]
    counts_dict = {str(k): int(v) for k, v in counts.items()}
    data = {
        'state_vector': state_list,
        'counts': counts_dict
    }
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)


def save_circuit_diagram(circuit, folder_path, filename='circuit.txt'):
    os.makedirs(folder_path, exist_ok=True)
    path = os.path.join(folder_path, filename)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(str(circuit))

def plot_bloch(state_vector, folder_path, filename='bloch.png'):
    os.makedirs(folder_path, exist_ok=True)
    alpha, beta = state_vector
    x = 2 * (alpha.conjugate()*beta).real
    y = 2 * (alpha.conjugate()*beta).imag
    z = abs(alpha)**2 - abs(beta)**2
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')
    u, v = np.mgrid[0:2*np.pi:100j, 0:np.pi:50j]
    xs = np.cos(u) * np.sin(v)
    ys = np.sin(u) * np.sin(v)
    zs = np.cos(v)
    ax.plot_wireframe(xs, ys, zs, color='lightgray', alpha=0.3)
    ax.quiver(0, 0, 0, x, y, z, color='r', linewidth=2, arrow_length_ratio=0.1)
    ax.set_xlim([-1,1]); ax.set_ylim([-1,1]); ax.set_zlim([-1,1])
    ax.set_xlabel('X'); ax.set_ylabel('Y'); ax.set_zlabel('Z')
    ax.set_title('Bloch Sphere')
    plt.savefig(os.path.join(folder_path, filename))
    plt.close()
