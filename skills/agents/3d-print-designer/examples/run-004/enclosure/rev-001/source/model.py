"""Diseño editable en mm. Editar parameters.json y exportar a otra revisión."""
import json
from pathlib import Path
from design_templates import build
parameters=json.loads(Path(__file__).with_name("parameters.json").read_text())
parts,parameters=build('enclosure',parameters)
result=next(iter(parts.values()))
