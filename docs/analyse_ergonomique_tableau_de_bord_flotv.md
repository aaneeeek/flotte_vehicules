# Analyse ergonomique du tableau de bord — Flot V

## 1. Contexte

Flot V est une application de bureau de gestion de flotte développée avec PySide6 et PostgreSQL. Elle fonctionne hors ligne sur un réseau local. Le Super Administrateur gère notamment le serveur et la validation des comptes. Les administrateurs peuvent consulter, ajouter, modifier et supprimer les véhicules, les maintenances et les trajets.

Cette analyse porte principalement sur le tableau de bord visible dans l'application. Les captures des pages **Véhicules** et **Trajets** ont également été examinées afin de tenir compte de la cohérence générale de l'interface.

## 2. Objectif de l'analyse

Évaluer la lisibilité, l'organisation de l'information et la facilité de repérage des fonctions du tableau de bord, puis identifier des pistes d'amélioration ergonomique. Il s'agit d'une analyse de l'interface existante, et non de l'affirmation que des modifications du code ont déjà été réalisées.

## 3. Description de l'interface observée

Le tableau de bord présente :
- une barre latérale avec l'identité de l'application, le profil connecté et les principales rubriques ;
- un bloc indiquant l'état du serveur et proposant la déconnexion ;
- des indicateurs synthétiques concernant le nombre de véhicules, les interventions à suivre, les trajets en cours et les véhicules en panne ;
- un graphique circulaire présentant la répartition des véhicules selon leur état ;
- une zone d'alertes actives ;
- un aperçu d'un trajet en cours, avec une photo du véhicule, l'itinéraire et des informations associées.

## 4. Points positifs

### 4.1 Organisation générale
La navigation latérale reste visible et regroupe les rubriques principales : tableau de bord, véhicules, maintenance, trajets, validation des comptes et serveur et postes. La rubrique active est mise en évidence, ce qui aide l'utilisateur à se situer.

### 4.2 Accès rapide aux indicateurs
Les cartes statistiques placées en haut de la page permettent de repérer rapidement plusieurs informations importantes sur la flotte.

### 4.3 Lecture de l'état de la flotte
Le graphique en anneau, accompagné d'une légende et de valeurs numériques, permet de distinguer les véhicules en service, en maintenance et en panne.

### 4.4 Repérage des alertes
Les alertes utilisent des libellés et des couleurs distinctes pour signaler les situations de maintenance et de panne.

### 4.5 Informations sur les trajets
La présence d'une photo du véhicule, de l'itinéraire et des informations du trajet facilite l'identification visuelle du déplacement présenté.

### 4.6 Cohérence avec les autres pages
Les captures des pages Véhicules et Trajets montrent une organisation visuelle cohérente : même barre latérale, même mise en évidence de la rubrique active, cartes ou tableaux structurés, statuts visuellement identifiables et actions principales accessibles.

## 5. Points de vigilance et pistes d'amélioration

Les éléments ci-dessous sont des pistes à examiner lors des tests avec les utilisateurs. Ils ne constituent pas nécessairement des défauts confirmés.

| Élément | Point de vigilance | Piste d'amélioration |
|---|---|---|
| Indicateurs statistiques | Les chiffres sont visibles, mais leur période de référence ou leur fréquence d'actualisation n'est pas précisée sur la capture. | Préciser, si cela correspond au fonctionnement réel, la période couverte et le moment de la dernière actualisation. |
| Graphique de répartition | La lecture dépend à la fois des couleurs et de la légende. | Conserver les libellés et les valeurs numériques en complément des couleurs afin que l'information reste compréhensible sans distinguer uniquement les couleurs. |
| Alertes actives | Les alertes sont visibles, mais la capture ne permet pas de déterminer si elles conduisent directement à la fiche du véhicule concerné. | Vérifier avec les utilisateurs si un accès direct à la fiche du véhicule ou à la maintenance correspondante serait utile. |
| Trajet en cours | Une seule carte de trajet est visible dans la zone présentée. | Vérifier le comportement de la page lorsqu'il existe plusieurs trajets en cours et s'assurer que les informations prioritaires restent faciles à repérer. |
| Densité et lisibilité | Certains textes secondaires sont de petite taille dans la capture. | Tester la lisibilité sur les écrans utilisés dans l'entreprise et ajuster la taille des textes secondaires si nécessaire. |
| Actualisation des données | La capture ne permet pas de confirmer si les indicateurs se mettent à jour automatiquement. | Clarifier le mécanisme d'actualisation et, si nécessaire, indiquer à l'utilisateur quand les données ont été mises à jour. |

## 6. Recommandations ergonomiques

1. Préserver la structure de navigation commune aux différentes pages pour faciliter les déplacements dans l'application.
2. Maintenir des libellés explicites et associer les couleurs des statuts à du texte ou à des icônes.
3. Veiller à ce que les informations les plus importantes restent visibles et hiérarchisées.
4. Vérifier la lisibilité des textes secondaires sur les postes réellement utilisés.
5. Tester le tableau de bord avec des volumes de données différents, notamment lorsqu'il y a plusieurs alertes ou plusieurs trajets en cours.
6. S'assurer que les indicateurs affichés correspondent clairement aux données et aux règles de gestion de l'application.

## 7. Périmètre et limites

Cette analyse est fondée sur les captures d'écran communiquées et sur le README du projet. Elle ne constitue pas un audit du code source ni un test fonctionnel complet. Les captures ne permettent pas, à elles seules, de confirmer le comportement des boutons, les règles d'actualisation, les temps de réponse ou l'accessibilité au clavier.

Les recommandations formulées doivent donc être considérées comme des points à vérifier et des possibilités d'amélioration, et non comme des anomalies techniques avérées.

## 8. Conclusion

Le tableau de bord de Flot V regroupe les indicateurs essentiels de la flotte, les alertes et un aperçu des trajets en cours dans une interface organisée autour d'une navigation latérale commune aux autres pages. Les captures des pages Véhicules et Trajets confirment une cohérence visuelle générale entre les principaux écrans.

Les pistes proposées visent surtout à renforcer la compréhension des indicateurs, la lisibilité des informations secondaires et l'accès aux détails utiles. Elles pourront être priorisées à partir des retours des utilisateurs et de tests réalisés sur l'application.

---

**Nature du document :** analyse ergonomique fondée sur les captures de l'application et la documentation du projet.  
**Périmètre :** tableau de bord, avec observations de cohérence sur les pages Véhicules et Trajets.
