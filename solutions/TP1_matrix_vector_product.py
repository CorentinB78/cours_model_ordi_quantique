import numpy as np
from tools import get_matrix_from_gate
from tools import print_state

SWAP_GATE = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]])

def apply_1qb_gate(state, gate, qubit, nb_qubits):
    assert 0 <= qubit < nb_qubits
    unitary = gate
    if qubit > 0:
        unitary = np.kron(np.eye(2**qubit), unitary)
    if qubit < nb_qubits - 1:
        unitary = np.kron(unitary, np.eye(2**(nb_qubits - qubit - 1)))

    return unitary @ state


def apply_adj_2qb_gate(state, gate, qubit1, qubit2, nb_qubits):
    assert qubit1 != qubit2
    assert 0 <= qubit1 < nb_qubits
    assert 0 <= qubit2 < nb_qubits
    assert abs(qubit1 - qubit2) == 1
    unitary = gate

    if qubit1 > qubit2:
        unitary = SWAP_GATE @ unitary @ SWAP_GATE
        qubit1, qubit2 = qubit2, qubit1

    # now we have qubit1 < qubit2
    
    if qubit1 > 0:
        unitary = np.kron(np.eye(2**qubit1), unitary)
    if qubit2 < nb_qubits - 1:
        unitary = np.kron(unitary, np.eye(2**(nb_qubits - qubit2 - 1)))

    return unitary @ state


def emulate_circuit(circuit):
    nb_qubits = circuit.nbqbits
    if nb_qubits <= 0:
        raise ValueError("Nb of qubits must be > 0")
    if nb_qubits > 12:
        raise ValueError("Statevector emulation for more than 12 qubits takes a lot of memory. Try something else.")

    psi = np.zeros((2 ** nb_qubits,), dtype=complex)
    psi[0] = 1.
    outcome = []

    for k, op in enumerate(circuit):
        matrix = get_matrix_from_gate(circuit, k)
        qubits = op.qbits
        if len(qubits) == 1:
            psi = apply_1qb_gate(psi, matrix, qubits[0], nb_qubits)
        elif len(qubits) == 2:
            psi = apply_adj_2qb_gate(psi, matrix, qubits[0], qubits[1], nb_qubits)

    return psi


if __name__ == '__main__':
    ## testing on GHZ circuit
    from qat.lang import Program, X, Y, Z, H, CNOT, CSIGN, RX, RY, RZ
    
    prog = Program()
    qubits = prog.qalloc(4)
    
    H(qubits[0])
    CNOT(qubits[0], qubits[1])
    CNOT(qubits[1], qubits[2])
    CNOT(qubits[2], qubits[3])
    
    circuit = prog.to_circ()

    psi = emulate_circuit(circuit)
    print_state(psi)
    print(np.linalg.norm(psi))