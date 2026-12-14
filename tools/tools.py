from qat.core.circuit_builder.matrix_util import circ_to_np
import numpy as np

def print_state(state, ignore_zeros=True):
    """Prints amplitudes of a state |psi>>."""
    d = len(state)
    N = np.log2(d)
    for i, amp in enumerate(state):
        if (not ignore_zeros) or (abs(amp) > 1e-14):
            print(f'|{bin(i + d)[3:]}> {amp}')
    print()

def get_matrix_from_gate(circuit, index):
    """
    Return the matrix of the gate at index i from given circuit

    Args:
    * circuit (Circuit): a myQLM circuit
    * index (int): index of wanted gate in the circuit

    Return:
    (2D numpy array): the matrix correpsonding to the said gate
    """
    gate_name = circuit.ops[index].gate
    return circ_to_np(circuit.gateDic[gate_name].matrix)
