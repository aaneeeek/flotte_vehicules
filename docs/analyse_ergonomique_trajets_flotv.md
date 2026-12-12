# Analyse ergonomique et évaluation de l'interface de la page Trajets de Flot V

**Projet :** Flot V, gestion de flotte de véhicules (PySide6 + PostgreSQL)
**Écran analysé :** page *Trajets*
**Auteure :** Flora
**Date :** 12/12/2026

---

## 1. Contexte et objectifs de l'analyse

Flot V est une application de bureau hors ligne, utilisable sur le réseau local d'une entreprise. Elle distingue deux types de comptes :

- le **Super Administrateur**, sur le poste central (serveur, base de données, validation des comptes) ;
- l'**Administrateur**, sur les autres postes, qui consulte, ajoute, modifie et supprime les véhicules, les maintenances et les trajets.

La page *Trajets* permet de suivre les déplacements effectués avec les véhicules de la flotte. Elle est utilisée par **les deux types d'administrateurs**.

Cette analyse a pour objectifs :

1. de décrire l'interface telle qu'elle existe réellement ;
2. d'identifier ses points forts ;
3. de proposer des pistes d'amélioration ergonomiques.

### Périmètre et méthode

L'analyse repose sur **une capture d'écran de la page Trajets** (session du Super Administrateur) et sur **le README du projet**. Ce n'est pas un audit du code source ni un test avec des utilisateurs. Les critères s'inspirent des heuristiques d'utilisabilité de Nielsen (visibilité de l'état du système, cohérence, reconnaissance plutôt que rappel, prévention des erreurs, esthétique minimaliste).

D'après les précisions de l'auteure :

- les données de la page sont **actualisées automatiquement** ;
- **aucune difficulté d'utilisation** n'a été constatée à l'usage.

Les pistes d'amélioration de la section 4 sont donc des **suggestions d'évolution**, et non des défauts relevés à l'usage.

---

## 2. Description de l'interface existante

### 2.1 Structure générale

La fenêtre est organisée en deux zones :

- **Un menu latéral gauche** contenant :
  - le logo *flot_v* ;
  - une carte de profil indiquant le rôle et le nom (« Super Administrateur », « VICTOR ») ;
  - les rubriques : Tableau de bord, Véhicules, Maintenance, **Trajets** (rubrique active, mise en évidence par un fond violet), Validation des comptes, Serveur et postes ;
  - en bas, l'état du serveur (« En ligne », adresse `127.0.0.1:8765`, nom de l'appareil) et le bouton **Se déconnecter**.
- **Une zone de contenu** à droite, consacrée à la liste des trajets.

### 2.2 Zone de contenu

De haut en bas :

1. **En-tête** : titre « Trajets » et un résumé sous le titre (« 5 trajet(s) terminé(s), 1 250 km parcourus »). À droite, le bouton principal **« + Enregistrer un trajet »**.
2. **Barre d'outils** : champ de recherche (« Rechercher un trajet ou un véhicule ») et quatre filtres de statut sous forme de pastilles : **Tous** (actif), **Planifiés**, **En cours**, **Terminés**.
3. **Tableau des trajets**, avec les colonnes :

| Colonne | Contenu |
|---|---|
| N° | Identifiant du trajet (T001, T002, ...) |
| Date | Date au format JJ/MM/AAAA |
| Trajet | Ville de départ → ville d'arrivée, en gras |
| Véhicule | Miniature, immatriculation (en gras) et modèle |
| Distance | Distance en km |
| Statut | Pastille avec icône : Planifié, En cours, Terminé |
| Actions | Boutons **Modifier** (crayon) et **Supprimer** (corbeille, en rouge) |

Les trajets sont triés **du plus récent au plus ancien**. Neuf trajets sont visibles : trois planifiés, un en cours et cinq terminés. Lorsqu'un véhicule n'a pas de photo, une illustration de son type est affichée (cas de la Hyundai Elantra), conformément à la règle du README « aucun véhicule sans image ».

---

## 3. Points forts

1. **Hiérarchie visuelle claire.** Le titre, le bouton d'action principal, les filtres puis le tableau suivent un ordre de lecture naturel. Le bouton « Enregistrer un trajet » est le seul élément plein et coloré de l'en-tête, ce qui le rend immédiatement repérable.
2. **Visibilité de l'état du système.** Le menu actif est mis en évidence, l'état du serveur est affiché en permanence, et le rôle de la personne connectée est rappelé dans le menu. Le résumé sous le titre donne un bilan immédiat (nombre de trajets terminés, kilomètres parcourus).
3. **Statuts lisibles sans dépendre de la seule couleur.** Chaque statut combine une couleur, une icône et un libellé texte. Cela aide la lecture rapide et reste compréhensible pour les personnes qui distinguent mal les couleurs.
4. **Recherche et filtres complémentaires.** La recherche libre (trajet ou véhicule) et les filtres par statut permettent de retrouver rapidement une information dans une liste qui grandira avec le temps.
5. **Reconnaissance plutôt que rappel.** Le véhicule est identifié par sa miniature, son immatriculation et son modèle, sans qu'il soit nécessaire de mémoriser des codes. La notation « Yaoundé → Douala » se lit d'un coup d'œil.
6. **Cohérence graphique avec le reste de l'application.** Palette violette, cartes arrondies, boutons et pastilles de même style que le tableau de bord et les autres pages. Les couleurs d'état restent distinctes de la couleur principale, comme le prévoit le README.
7. **Actions regroupées par ligne.** Modifier et Supprimer sont alignés à droite de chaque ligne, avec des icônes universelles, ce qui garde le tableau sobre.
8. **Mise en page aérée.** Les marges, l'espacement des lignes et la fine séparation entre les lignes rendent le tableau lisible malgré le nombre de colonnes.

---

## 4. Pistes d'amélioration

Ces points sont des suggestions pour faire évoluer l'interface. Ils ne correspondent à aucune difficulté constatée à l'usage.

1. **Noms de véhicules tronqués.** Certains modèles sont coupés (« Mercedes Actros 1... », « Toyota Land Cruiser... »). Une infobulle au survol, ou une largeur de colonne un peu plus grande, permettrait de lire le nom complet.
2. **Confirmation de suppression.** Le bouton de suppression est rouge et placé juste à côté du bouton de modification. La capture ne permet pas de savoir si une confirmation est demandée. Si ce n'est pas le cas, une boîte de dialogue de confirmation (« Supprimer le trajet T005 ? ») préviendrait les suppressions accidentelles.
3. **Trajets planifiés dont la date est passée.** Plusieurs trajets « Planifié » portent une date antérieure à la date du jour (11/12, 08/12, 06/12). Un signal visuel discret (date en couleur d'alerte, mention « en retard ») aiderait à repérer les trajets à démarrer ou à clôturer.
4. **Tri des colonnes.** La liste est triée par date décroissante, mais rien n'indique qu'on peut trier par distance, véhicule ou statut. Des en-têtes cliquables avec une flèche de tri amélioreraient le contrôle de l'utilisateur.
5. **Compteurs sur les filtres.** Afficher le nombre de trajets sur chaque pastille (« Planifiés 3 », « En cours 1 », « Terminés 5 ») donnerait une vue d'ensemble sans cliquer. Le résumé sous le titre ne parle aujourd'hui que des trajets terminés.
6. **Numérotation et ordre d'affichage.** Les numéros (T001 à T009) ne suivent pas l'ordre des dates : T001 est le trajet le plus récent et T002 le plus ancien. Cela vient probablement des données d'exemple, mais en usage réel il serait préférable que la numérotation suive l'ordre de création.
7. **Volume de données.** Avec neuf lignes, la liste tient sur un écran. Pour une flotte plus active, prévoir une pagination ou un chargement progressif, ainsi qu'un filtre par période.
8. **Accessibilité des boutons d'action.** Les boutons Modifier et Supprimer n'ont que des icônes. Une infobulle (« Modifier le trajet », « Supprimer le trajet ») les rendrait plus explicites, notamment pour les nouveaux utilisateurs.
9. **Vue de l'Administrateur.** La capture correspond au Super Administrateur (le menu contient *Validation des comptes* et *Serveur et postes*). Il serait utile de vérifier que le menu de l'Administrateur n'affiche que les rubriques qui le concernent, avec la même disposition pour la page Trajets.

---

## 5. Recommandations ergonomiques

Par ordre de priorité :

| Priorité | Recommandation | Bénéfice |
|---|---|---|
| Haute | Confirmation avant suppression d'un trajet | Prévention des erreurs |
| Haute | Signaler les trajets planifiés dont la date est dépassée | Meilleur suivi de l'activité |
| Moyenne | Infobulles sur les noms tronqués et sur les icônes d'action | Lisibilité et apprentissage |
| Moyenne | Compteurs sur les filtres de statut | Vue d'ensemble immédiate |
| Moyenne | Tri par colonne | Contrôle et efficacité |
| Basse | Pagination et filtre par période | Passage à l'échelle |
| Basse | Numérotation suivant l'ordre de création | Cohérence des données |

À conserver tel quel : la hiérarchie de l'en-tête, les pastilles de statut avec icône, la recherche combinée aux filtres, et la cohérence graphique avec le reste de l'application.

---

## 6. Conclusion

La page Trajets de Flot V est claire, cohérente avec le reste de l'application et adaptée à ses deux types d'utilisateurs. Elle permet de consulter, rechercher, filtrer, ajouter, modifier et supprimer des trajets sans difficulté d'usage signalée, et les données y sont actualisées automatiquement.

Les évolutions proposées visent surtout à **prévenir les erreurs** (confirmation de suppression), à **améliorer la lisibilité** (noms tronqués, infobulles) et à **préparer la montée en charge** (tri, compteurs, pagination). Elles pourront être intégrées progressivement, sans remettre en cause la structure actuelle de l'interface.

*Analyse réalisée à partir d'une capture d'écran et du README du projet ; elle ne constitue pas un audit du code ni une étude menée avec des utilisateurs.*
