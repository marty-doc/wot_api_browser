# mimetypes runtime API

- Module: mimetypes
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:39Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### mimetypes

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "MimeTypes", 
    "_db", 
    "_default_mime_types", 
    "_winreg", 
    "add_type", 
    "common_types", 
    "encodings_map", 
    "guess_all_extensions", 
    "guess_extension", 
    "guess_type", 
    "init", 
    "inited", 
    "knownfiles", 
    "os", 
    "posixpath", 
    "read_mime_types", 
    "suffix_map", 
    "sys", 
    "types_map", 
    "urllib"
  ]
}

### mimetypes.MimeTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "add_type", 
    "guess_all_extensions", 
    "guess_extension", 
    "guess_type", 
    "read", 
    "read_windows_registry", 
    "readfp"
  ], 
  "bases": []
}

### mimetypes.MimeTypes.add_type

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "mimetypes.MimeTypes"
}

### mimetypes.MimeTypes.guess_all_extensions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "mimetypes.MimeTypes"
}

### mimetypes.MimeTypes.guess_extension

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "mimetypes.MimeTypes"
}

### mimetypes.MimeTypes.guess_type

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "mimetypes.MimeTypes"
}

### mimetypes.MimeTypes.read

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "mimetypes.MimeTypes"
}

### mimetypes.MimeTypes.read_windows_registry

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "mimetypes.MimeTypes"
}

### mimetypes.MimeTypes.readfp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "mimetypes.MimeTypes"
}

### mimetypes._default_mime_types

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### mimetypes.add_type

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### mimetypes.guess_all_extensions

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### mimetypes.guess_extension

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### mimetypes.guess_type

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### mimetypes.init

- Kind: function
- Signature: (files=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### mimetypes.inited

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### mimetypes.read_mime_types

- Kind: function
- Signature: (file)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- mimetypes.MimeTypes — DECLARES_METHOD → mimetypes.MimeTypes.add_type (Runtime class dictionary)
- mimetypes.MimeTypes — DECLARES_METHOD → mimetypes.MimeTypes.guess_all_extensions (Runtime class dictionary)
- mimetypes.MimeTypes — DECLARES_METHOD → mimetypes.MimeTypes.guess_extension (Runtime class dictionary)
- mimetypes.MimeTypes — DECLARES_METHOD → mimetypes.MimeTypes.guess_type (Runtime class dictionary)
- mimetypes.MimeTypes — DECLARES_METHOD → mimetypes.MimeTypes.read (Runtime class dictionary)
- mimetypes.MimeTypes — DECLARES_METHOD → mimetypes.MimeTypes.read_windows_registry (Runtime class dictionary)
- mimetypes.MimeTypes — DECLARES_METHOD → mimetypes.MimeTypes.readfp (Runtime class dictionary)
- mimetypes — IMPORTS → _winreg (Runtime module namespace reference)
- mimetypes — IMPORTS → os (Runtime module namespace reference)
- mimetypes — IMPORTS → posixpath (Runtime module namespace reference)
- mimetypes — IMPORTS → sys (Runtime module namespace reference)
- mimetypes — IMPORTS → urllib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:39Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 12 relationships.
