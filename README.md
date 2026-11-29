# Démonstrateur Auto-évaluation SPV ENSOSP

Dépôt public isolé pour une démonstration exclusivement fictive. L'application fonctionnelle, ses données Grist, sa branche `main` et son déploiement Pages sont indépendants de ce dépôt.

- [Ouvrir le démonstrateur](https://yannpgt.github.io/ensosp-autoevaluation-spv-demo/) : l'entrée active automatiquement le mode démonstration (`?demo=1`).
- [Consulter les 13 fiches fictives](https://yannpgt.github.io/ensosp-autoevaluation-spv-demo/fiches/) : PDF A4, avec une version HTML pour les fiches 02 à 13.
- La fiche 01 conserve strictement les octets du PDF validé (SHA-256 `efc6cc5c6dcadc3eb9a9c51342867bf9706bc52b3135a1a5ef57b964b359e5e6`).
- Les douze déclinaisons utilisent des personnages, dossiers, chiffres et centres imaginaires ; elles sont sans valeur pédagogique ou institutionnelle.

Le workflow construit le code figé au commit `def9c952252d8d0b97b4ff588395982d3015fafd` du dépôt source, puis ajoute uniquement les ressources de démonstration du présent dépôt. Aucun secret, donnée nominative réelle, accès Grist ou ProConnect n'est nécessaire à la lecture des fiches.

Contrôles : `scripts/test_fiches.py` vérifie les 13 PDF, la correspondance des indicateurs, l'empreinte du PDF validé, les avertissements et les liens du catalogue. Le workflow exécute aussi les vérifications TypeScript et les tests de non-régression du widget avant publication.
