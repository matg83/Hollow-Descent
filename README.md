# Hollow Descent
Un jeu de puzzle et d'exploration de donjon qui se joue entièrement dans le terminal.
Explorez les salles une à une, trouvez des clés, ouvrez les portes fermées et descendez d'étage en étage pour faire le meilleur score.
Le README a été fait avec Claude HAHAHAHHAHAHAH

Ceci est un projet que je compte continuer par la suite, voici donc la V0 qui constitue l'idée du jeu en lui-même, qui, bien sur, ne sera en rien semblable à ce que vous allez jouez dans cette version.

## Prérequis
- **Windows** (le jeu utilise le module `msvcrt` pour lire les touches)
- **Python 3.10 ou plus récent**
- Un terminal d'au moins **120 colonnes de large** (Windows Terminal conseillé, en plein écran) pour que le titre et les couleurs s'affichent correctement

## Lancer le jeu
Ouvrez un terminal dans le dossier du jeu, puis tapez :

```
python main.py
```

> Lancez toujours le jeu depuis le dossier `Hollow Descent`, sinon les fichiers de sauvegarde ne seront pas trouvés.
> Utilisez un vrai terminal (PowerShell, Windows Terminal ou le terminal de VS Code), pas le panneau de sortie d'un éditeur.

## Profils
Au lancement, connectez-vous ou créez un profil avec un **identifiant** et un **mot de passe**.
Chaque profil a sa propre sauvegarde, son inventaire et son nom affiché.
Les mots de passe ne sont jamais stockés en clair : seule leur empreinte SHA-256 est enregistrée.

## Menu principal
| Choix | Action |
|---|---|
| 1 | Nouvelle partie |
| 2 | Continuer la partie sauvegardée |
| 3 | Classement (top 10) |
| 4 | Changer de nom |
| 5 | Changer de mot de passe |
| 6 | Supprimer le profil |
| 7 | Quitter |

## Commandes
| Touche | Action |
|---|---|
| `Z` | Monter |
| `Q` | Aller à gauche |
| `S` | Descendre |
| `D` | Aller à droite |
| `X` | Revenir au menu (la partie est sauvegardée) |

Pas besoin d'appuyer sur Entrée : le personnage bouge dès qu'on appuie sur une touche.

## Symboles
| Symbole | Signification |
|---|---|
| `♥` (rouge) | Vous |
| `▧` | Porte ouverte |
| `▧` (jaune) | Porte fermée, il faut une clé |
| `k` (jaune) | Clé |
| `■` (magenta) | Coffre : contient une potion ou une clé |
| `^` | Pics : -1 PV |
| `M` (vert) | Monstre |
| `▼` (cyan) | Escalier vers l'étage suivant |

Sur la carte : `[$]` est votre salle, `[R]` une salle visitée, `[▼]` la salle de l'escalier une fois trouvée, `[?]` une salle pas encore explorée à côté d'une salle visitée.
Les salles jamais vues restent cachées.

## Règles
- Vous commencez avec **5 PV**. À 0 PV, c'est la fin de la partie, et votre score entre dans le classement.
- La salle de l'escalier est toujours derrière une **porte fermée**. Une clé vous attend toujours dans la salle de départ.
- Les **coffres** contiennent soit une potion (+1 PV, 5 maximum), soit une clé de secours. Les clés non utilisées sont gardées pour les étages suivants.
- Les **monstres** vous poursuivent, d'une case tous les deux tours. S'ils vous touchent, vous perdez 1 PV. On ne peut pas les battre : semez-les !
- Plus on descend, plus c'est difficile : plus de salles, plus de pics et plus de monstres.

## Score
À chaque escalier pris, vous gagnez :
- `100 × (numéro de l'étage + 1)` points ;
- un **bonus de rapidité** : `10 × nombre de salles − nombre de pas` (jamais négatif).

## Sauvegardes
Le jeu sauvegarde automatiquement après chaque déplacement. Choisissez **Continuer** pour reprendre exactement là où vous vous étiez arrêté.

Bon jeu !
