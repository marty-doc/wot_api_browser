# gui.doc_loaders.manual_xml_data_reader runtime API

- Module: gui.doc_loaders.manual_xml_data_reader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:45:18Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### gui.doc_loaders.manual_xml_data_reader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "MANUAL_TEMPLATES", 
    "ManualPageTypes", 
    "R", 
    "_CHAPTERS_DATA_PATH", 
    "_CHAPTERS_LIST_XML", 
    "_MANUAL_LESSON_TEMPLATES", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "getChapterData", 
    "getChapters", 
    "getChaptersIndexesList", 
    "getPagesIndexesList", 
    "itertools", 
    "logging", 
    "makeTooltip", 
    "resource_helper", 
    "translation"
  ]
}

### gui.doc_loaders.manual_xml_data_reader.MANUAL_TEMPLATES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HINTS", 
    "MAPS_TRAINING", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.doc_loaders.manual_xml_data_reader.ManualPageTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HINTS_PAGE", 
    "MAPS_TRAINING_PAGE", 
    "VIDEO_PAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.doc_loaders.manual_xml_data_reader._CHAPTERS_DATA_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.doc_loaders.manual_xml_data_reader._CHAPTERS_LIST_XML

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.doc_loaders.manual_xml_data_reader._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.doc_loaders.manual_xml_data_reader.getChapterData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.doc_loaders.manual_xml_data_reader.getChapters

- Kind: function
- Signature: (filterFunction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.doc_loaders.manual_xml_data_reader.getChaptersIndexesList

- Kind: function
- Signature: (filterFunction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.doc_loaders.manual_xml_data_reader.getPagesIndexesList

- Kind: function
- Signature: (filterFunction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.doc_loaders.manual_xml_data_reader.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.doc_loaders.manual_xml_data_reader.translation

- Kind: function
- Signature: (text)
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

- gui.doc_loaders.manual_xml_data_reader.MANUAL_TEMPLATES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.doc_loaders.manual_xml_data_reader.ManualPageTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.doc_loaders.manual_xml_data_reader — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.doc_loaders.manual_xml_data_reader — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.doc_loaders.manual_xml_data_reader — IMPORTS → itertools (Runtime module namespace reference)
- gui.doc_loaders.manual_xml_data_reader — IMPORTS → logging (Runtime module namespace reference)
- gui.doc_loaders.manual_xml_data_reader — IMPORTS → resource_helper (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:18Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 7 relationships.
