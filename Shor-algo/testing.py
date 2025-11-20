from qiskit import Aer
from qiskit.algorithms import Shor
from qiskit.utils import QuantumInstance

N = 15
print(f"Attempting to factor the number: {N}")
backend = Aer.get_backend('qasm_simulator')
quantum_instance = QuantumInstance(backend, shots=1024)
shor = Shor(quantum_instance=quantum_instance)
result = shor.factor(N)
factors = result.factors[0]
print(f"The prime factors found by Shor's algorithm are: {factors[0]} and {factors[1]}")
print(f"Verification: {factors[0]} * {factors[1]} = {factors[0] * factors[1]}")