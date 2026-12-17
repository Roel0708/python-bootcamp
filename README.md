# python-bootcamp

## Virtuele omgeving

Maak vanuit de hoofdmap van het project een virtuele omgeving aan met het volgende terminalcommando:

py -m venv .venv

Selecteer vervolgens in Visual Studio Code de juiste Python-interpreter via 'Ctrl+Shift+P' → 'Python: Select Interpreter' en kies de interpreter in de '.venv'-map.

Activeer indien nodig de virtuele omgeving in PowerShell:

.\.venv\Scripts\Activate.ps1

Voor dit voorraadproject hoeven geen externe packages geïnstalleerd te worden. Het programma maakt uitsluitend gebruik van de standaardbibliotheek van Python.

## Tests\

Door middel van 'py -m unittest -v', voer je tests uit over alle bestanden die beginnen met 'test_'.
Bij elke test wordt de werkelijke uitkomst vergeleken met de verwachte uitkomst.
De output geeft aan hoeveel tests er gedaan zijn.