"""Valida as duas representações do Cliente contra os respetivos schemas."""
import json
from lxml import etree
from jsonschema import Draft202012Validator, FormatChecker

xsd = etree.XMLSchema(etree.parse("cliente.xsd"))
for f in ["cliente.xml", "cliente_invalido.xml"]:
    ok = xsd.validate(etree.parse(f))
    print(f"[XSD]  {f}: {'válido' if ok else 'INVÁLIDO'}")
    for e in xsd.error_log:
        print(f"       linha {e.line}: {e.message}")

schema = json.load(open("cliente.schema.json"))
v = Draft202012Validator(schema, format_checker=FormatChecker())
for f in ["cliente.json", "cliente_invalido.json"]:
    erros = list(v.iter_errors(json.load(open(f))))
    print(f"[JSON] {f}: {'válido' if not erros else 'INVÁLIDO'}")
    for e in erros:
        print(f"       {'/'.join(map(str, e.path))}: {e.message}")
