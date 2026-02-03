# TP - Matrix Product Operator (MPO)

## I/ Classe `MPO`
On va écrire une classe `MPO` qui reprend dans les grandes lignes votre classe `MPS`. Le plus simple est de copier le code de `MPS` et de le modifier.

1. Adapter `__init__` pour avoir des tenseurs de dimension externe $d=4$, et initialiser votre MPO sur l'état $|00...00\rangle\langle 00...00|$.

2. Adapter la méthode `contract`, si besoin.

3. Adapter les méthodes `move_ortho_left` et `move_ortho_right`. Seul devrait changer la dimension externe $d=2 \rightarrow 4$.

4. Supprimer les éventueles méthodes qui calculent la norme, les observables, ou font des mesures. Elles sont très différentes pour les MPO.

5. Tester l'initialisation d'un `MPO`, et sa contraction. Vérifier que le vecteur obtenu représente bien l'état $|00...00\rangle\langle 00...00|$. On pourra utiliser `tools.display.print_density_matrix` pour afficher la matrice densité vectorisée de façon lisible.

## II/ Application des portes et du bruit

1. Adapter la méthode `apply_1qb_gate`

2. Adpater la méthode `apply_adj_2qb_gate`

3. Adapter la méthode `apply_1qb_gate` pour l'application. Dans ce TP, le bruit est représenté par une "porte" à un qubit `'Noise'` qui produit une matrice $4\times 4$ de sorte que $|\rho_{après}\rangle\rangle = N |\rho_{avant}\rangle\rangle$.

## III/ Tester sur des circuits

1. Appliquer le circuit `tools.circuits.make_single_qubit_noise_circuit` avec différents temps sur une matrice densité à un qubit. Que voyez-vous?

2. GHZ