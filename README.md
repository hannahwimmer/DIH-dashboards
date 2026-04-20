# DIH-dashboards
Code, der den Workshop 'Von Zahlen zu Bildern: Interaktive Dashboards in Python' unterstützen soll.

## Package management
Für Package Management verwenden wir uv (Download [hier](https://docs.astral.sh/uv/getting-started/installation/)).  
Die Dependencies aus pyproject.toml können über den Befehl `uv sync` eine virtuelle Umgebung erzeugen.

Neue Packages können über `uv add <package_name>` hinzugefügt bzw. über `uv remove <package_name>` wieder entfernt werden.


## Beispiele in Streamlit starten...
Das aktuelle Repo enthält drei Beispiele sowie das im Workshop "interaktiv" erstellte
Dashboard. Um die einzelnen Beispiele durchzusehen, einfach die folgenden Befehle im
Terminal ausführen:

- Zum Starten von Beispiel 1 (sehr "abgespeckte" Dashboard-Version):
`uv run streamlit run Examples/example01.py`

- Zum Starten von Beispiel 2 (etwas ausführlichere Dashboard-Version):
`uv run streamlit run Examples/example02.py`

- Zum Starten von Beispiel 3 (ein Beispiel für ein Pages-Setup):
`uv run streamlit run Examples/example03/Home.py`

- Zum Starten unseres (finalen) Beispiels vom Workshop:
`uv run streamlit run Examples/demo_workshop/Home.py`
