# zipimport runtime API

- Module: zipimport
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:16:00Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### zipimport

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

zipimport provides support for importing Python modules from Zip archives.

This module exports three objects:
- zipimporter: a class; its constructor takes a path to a Zip archive.
- ZipImportError: exception raised by zipimporter objects. It's a
  subclass of ImportError, so it can be caught as ImportError, too.
- _zip_directory_cache: a dict, mapping archive paths to zip directory
  info dicts, as used in zipimporter._files.

It is usually not needed to use the zipimport module explicitly; it is
used by the builtin import mechanism for sys.path items that are paths
to Zip archives.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ZipImportError", 
    "_zip_directory_cache", 
    "zipimporter"
  ]
}

### zipimport.ZipImportError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.ImportError"
  ]
}

### zipimport.zipimporter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

zipimporter(archivepath) -> zipimporter object

Create a new zipimporter instance. 'archivepath' must be a path to
a zipfile, or to a specific path inside a zipfile. For example, it can be
'/tmp/myimport.zip', or '/tmp/myimport.zip/mydirectory', if mydirectory is a
valid directory inside the archive.

'ZipImportError is raised if 'archivepath' doesn't point to a valid Zip
archive.

The 'archive' attribute of zipimporter objects contains the name of the
zipfile targeted.

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_files", 
    "archive", 
    "find_module", 
    "get_code", 
    "get_data", 
    "get_filename", 
    "get_source", 
    "is_package", 
    "load_module", 
    "prefix"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- zipimport.ZipImportError — INHERITS → exceptions.ImportError (Runtime class __bases__)
- zipimport.zipimporter — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:16:00Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
