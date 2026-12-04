#!/usr/bin/env python3
"""Consulta de solo lectura de un catálogo local. Solo biblioteca estándar."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
import unicodedata

ROOT = Path(__file__).resolve().parent.parent
ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
MAX_BYTES = 128 * 1024


class CatalogError(Exception):
    pass


def read_local(relative):
    """Rechazar enlaces y rutas fuera del recurso antes de leer."""
    path = ROOT / relative
    if any(part.is_symlink() for part in [path, *path.parents] if part != ROOT.parent):
        raise CatalogError("No se permiten enlaces simbólicos en los recursos.")
    if ROOT not in path.resolve().parents or not path.is_file():
        raise CatalogError("Recurso local ausente o fuera de la skill.")
    if path.stat().st_size > MAX_BYTES:
        raise CatalogError("Recurso demasiado grande.")
    with path.open("rb") as stream:
        data = stream.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise CatalogError("Recurso demasiado grande.")
    return data


def load_catalog():
    catalog = json.loads(read_local("references/catalogo.json"))
    if not isinstance(catalog, dict) or catalog.get("schema") != 1:
        raise CatalogError("Formato de catálogo no reconocido.")
    guides = catalog.get("guides")
    if not isinstance(guides, list) or not 1 <= len(guides) <= 100:
        raise CatalogError("Número de guías no válido.")
    seen = set()
    for item in guides:
        if not isinstance(item, dict):
            raise CatalogError("Entrada de catálogo no válida.")
        ident = item.get("id", "")
        if not isinstance(ident, str) or not ID.fullmatch(ident) or ident in seen:
            raise CatalogError("ID no válido o repetido.")
        seen.add(ident)
        for field in ("title", "summary", "keywords"):
            value = item.get(field)
            if not isinstance(value, str) or not value.strip() or len(value) > 2000:
                raise CatalogError("Metadatos no válidos.")
        digest = item.get("sha256", "")
        if not isinstance(digest, str) or not re.fullmatch(r"[a-f0-9]{64}", digest):
            raise CatalogError("Hash no válido.")
        # La ruta se construye desde el ID, nunca desde una ruta del catálogo/usuario.
        content = read_local("references/guides/" + ident + ".md")
        if hashlib.sha256(content).hexdigest() != digest:
            raise CatalogError("Integridad de guía incorrecta; revisar la copia local.")
        item["content"] = content.decode("utf-8")
    return guides


def tokens(text):
    normal = unicodedata.normalize("NFKD", text.casefold())
    normal = "".join(c for c in normal if not unicodedata.combining(c))
    return set(re.findall(r"[a-z0-9]+", normal))


def positive_limit(value):
    number = int(value)
    if not 1 <= number <= 10:
        raise argparse.ArgumentTypeError("El límite debe estar entre 1 y 10.")
    return number


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    search = sub.add_parser("search", help="Buscar términos en español o inglés")
    search.add_argument("query")
    search.add_argument("--limit", type=positive_limit, default=5)
    sub.add_parser("list", help="Listar las guías locales")
    retrieve = sub.add_parser("retrieve", help="Leer una guía por ID exacto")
    retrieve.add_argument("id")
    sub.add_parser("verify", help="Verificar la integridad del catálogo de guías")
    args = parser.parse_args()
    if args.command == "search" and (not args.query.strip() or len(args.query) > 300):
        parser.error("Usar una consulta de 1 a 300 caracteres.")
    if args.command == "retrieve" and not ID.fullmatch(args.id):
        parser.error("Usar un ID del catálogo, no una ruta.")
    guides = load_catalog()
    if args.command == "verify":
        print(json.dumps({"ok": True, "guides": len(guides)}, ensure_ascii=False))
        return 0
    if args.command == "retrieve":
        match = next((g for g in guides if g["id"] == args.id), None)
        if match is None:
            raise CatalogError("ID desconocido. Consultar list.")
        print(match["content"], end="")
        return 0
    if args.command == "search":
        query = tokens(args.query)
        ranked = []
        for guide in guides:
            terms = tokens(guide["id"] + " " + guide["title"] + " " + guide["keywords"])
            score = 3 * len(query & terms) + len(query & tokens(guide["summary"]))
            if score:
                ranked.append((score, guide))
        guides = [g for _, g in sorted(ranked, key=lambda pair: (-pair[0], pair[1]["id"]))[:args.limit]]
    print(json.dumps([{k: g[k] for k in ("id", "title", "summary")} for g in guides], ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (CatalogError, OSError, ValueError, UnicodeError, TypeError) as exc:
        # Mensaje genérico para errores de lectura/JSON: no volcar entrada o rutas.
        message = str(exc) if isinstance(exc, CatalogError) else "No se pudo validar el recurso local."
        print("Error: " + message, file=sys.stderr)
        sys.exit(1)
