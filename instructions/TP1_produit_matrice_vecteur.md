# TP1: Emulation par produit matrice-vecteur

L'objectif de ce TP est de vous faire écrire votre premier émulateur/simulateur d'ordinateur quantique.
Nous allons utiliser une approche simple, quoique naïve, qui consiste à considérer chaque porte comme une matrice de tailles $2^N \times 2^N$, où $N$ est le nombre de qubits total, et à les appliquer successivement au vecteur d'état.

## Mise en place (utile pour tous les TPs suivant ausi)

1. Télécharger le TP sur https://github.com/CorentinB78/cours_model_ordi_quantique.git. Vous aurez besoin de `Python`, `numpy`,`myQLM` et `matplotlib`. `myQLM` s'installe par exemple avec `pip`. Plus d'information dans la documentation officielle: https://myqlm.github.io/.

*Attention*, myQLM ne fonctionne pas encore avec Python 3.15. Python 2 n'est plus supporté. Numpy 2 au moins est souhaitable.

2. Regarder le notebook `get_started.ipynb` et se familiariser avec la construction et l'émulation de circuits avec `myQLM`.

3. Chercher un circuit pour créer une superposition de tous les états de la base canonique à égale amplitude. Tester vos idées avec l'émulateur myQLM.

4. Cherchez les circuits pour créer les 4 états de Bell. Tester vos idées avec l'émulateur myQLM.

## Portes à un qubit

À présent, on va s'affranchir de l'émulateur myQLM en écrivant notre propre émulateur.

1. Écrire une fonction qui applique une porte à un qubit à un état. On suggère la signature suivante:
```
apply_1qb_gate(statevector, gate_matrix, qubit, nb_of_qubits) -> new_statevector
```

2. Tester votre fonction sur des cas simples.

## Portes à deux qubits

Pour commencer simple, on ne considére que des portes à deux qubits qui agissent sur des qubits *adjacents*.

1. Écrire une fonction qui applique une porte à deux qubits adjacents à un état. On suggère la signature suivante:
```
apply_2qb_adj_gate(statevector, gate_matrix, qubit1, qubit2, nb_of_qubits) -> new_statevector
```

2. Tester votre fonction sur des cas simples.

## Emulation d'un circuit complet

1. Écrire une fonction qui utilise les deux précédantes pour émuler un circuit complet (on suppose toujours que les portes à deux qubits agissent sur des qubits adjacents). Signature suggérée:
```
emulate_circuit(myqlm_circuit, nb_of_qubits) -> statevector
```
Pour récupérer les matrices des portes, on utilisera `get_matrix_from_gate`, fournie dans ce repository.
L'état initial est toujours par défaut l'état $|00\ldots00\rangle$.

2. Tester votre fonction en émulant un circuit myQLM qui prépare un état GHZ.

## Amélioration 1: portes sur des qubits non-adjacents

1. Comment gérer les portes à deux qubits sur des qubits non-adjacents en utilisant des portes SWAP et la fonction `apply_2qb_adj_gate`?

2. Implémenter votre idée dans une fonction `apply_2qb_gate`, et mettre à jour `emulate_circuit`.

## Amélioration 2: mesure

1. Écrire une fonction qui applique la mesure de tous les qubits du registre. Signature suggérée:
```
mesure_register(statevector, nb_of_qubits) -> bitstring
```

Il peut arriver qu'on mesure un seul qubit au milieu d'un circuit, comme pour le circuit de téléportatoin d'état. Mathématiquement cela correspond à l'application du projecteur $|0\rangle\langle 0 |$ sur le qubit en question, suivit d'une renormalisation de l'état.

2. En suivant cette idée, écrire une fonction qui applique la mesure à un seul qubit. Signature suggérée:
```
mesure_single_qubit(statevector, qubit, nb_of_qubits) -> new_statevector
```

## Complexité

Observez comment le temps de calcul augmente avec le nomber de qubits (par exemple sur un circuit GHZ). Cela correspond-t-il à ce qui est attendu? *Attention* à ne pas dépasser une 15aine de qubits, pour éviter de consommer toute la mémoire de votre machine.
