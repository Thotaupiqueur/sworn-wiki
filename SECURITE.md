# Relecture d'un mod
1. Récupérer le code au commit indiqué. Ne rien compiler avant lecture : un .csproj peut lancer des commandes.
2. `python3 -I tools/check.py scan <dossier>` puis lire chaque ligne signalée et le reste du code.
3. Compiler dans une machine virtuelle ou un environnement jetable.
4. Publier ce fichier compilé, avec son empreinte SHA-256. Toute nouvelle version repasse la relecture.
