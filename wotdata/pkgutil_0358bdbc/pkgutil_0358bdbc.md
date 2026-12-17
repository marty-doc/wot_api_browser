# pkgutil runtime API

- Module: pkgutil
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:21Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### pkgutil

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ImpImporter", 
    "ImpLoader", 
    "ModuleType", 
    "extend_path", 
    "find_loader", 
    "get_data", 
    "get_importer", 
    "get_loader", 
    "imp", 
    "iter_importer_modules", 
    "iter_importers", 
    "iter_modules", 
    "iter_zipimport_modules", 
    "os", 
    "read_code", 
    "simplegeneric", 
    "sys", 
    "walk_packages", 
    "zipimport", 
    "zipimporter"
  ]
}

### pkgutil.ImpImporter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "find_module", 
    "iter_modules"
  ], 
  "bases": []
}

### pkgutil.ImpImporter.find_module

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pkgutil.ImpImporter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fullname", 
      "path"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/pkgutil.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pkgutil.ImpImporter.iter_modules

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pkgutil.ImpImporter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prefix"
    ], 
    "code_flags": 99, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/pkgutil.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pkgutil.ImpLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_fix_name", 
    "_get_delegate", 
    "_reopen", 
    "code", 
    "get_code", 
    "get_data", 
    "get_filename", 
    "get_source", 
    "is_package", 
    "load_module", 
    "source"
  ], 
  "bases": []
}

### pkgutil.ImpLoader._fix_name

- Kind: method
- Signature: (self, fullname)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pkgutil.ImpLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fullname"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pkgutil.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pkgutil.ImpLoader._get_delegate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pkgutil.ImpLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pkgutil.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pkgutil.ImpLoader._reopen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pkgutil.ImpLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pkgutil.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pkgutil.ImpLoader.get_code

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pkgutil.ImpLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fullname"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/pkgutil.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pkgutil.ImpLoader.get_data

- Kind: method
- Signature: (self, pathname)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pkgutil.ImpLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pathname"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pkgutil.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pkgutil.ImpLoader.get_filename

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pkgutil.ImpLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fullname"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/pkgutil.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pkgutil.ImpLoader.get_source

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pkgutil.ImpLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fullname"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/pkgutil.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pkgutil.ImpLoader.is_package

- Kind: method
- Signature: (self, fullname)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pkgutil.ImpLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fullname"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pkgutil.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pkgutil.ImpLoader.load_module

- Kind: method
- Signature: (self, fullname)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pkgutil.ImpLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fullname"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pkgutil.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pkgutil.ModuleType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

module(name[, doc])

Create a module object.
The name must be a string; the optional doc argument can have any type.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### pkgutil.extend_path

- Kind: function
- Signature: (path, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "path", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pkgutil.py", 
    "first_line": 480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pkgutil.find_loader

- Kind: function
- Signature: (fullname)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fullname"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pkgutil.py", 
    "first_line": 464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pkgutil.get_data

- Kind: function
- Signature: (package, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "package", 
      "resource"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pkgutil.py", 
    "first_line": 554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pkgutil.get_importer

- Kind: function
- Signature: (path_item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "path_item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pkgutil.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pkgutil.get_loader

- Kind: function
- Signature: (module_or_name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "module_or_name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pkgutil.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pkgutil.iter_importer_modules

- Kind: function
- Signature: (*args, **kw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pkgutil.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### pkgutil.iter_importers

- Kind: function
- Signature: (fullname=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fullname"
    ], 
    "code_flags": 99, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/pkgutil.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pkgutil.iter_modules

- Kind: function
- Signature: (path=, prefix=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "path", 
      "prefix"
    ], 
    "code_flags": 99, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/Lib/pkgutil.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pkgutil.iter_zipimport_modules

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "importer", 
      "prefix"
    ], 
    "code_flags": 99, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/pkgutil.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pkgutil.read_code

- Kind: function
- Signature: (stream)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "stream"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pkgutil.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pkgutil.simplegeneric

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pkgutil.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pkgutil.walk_packages

- Kind: function
- Signature: (path=, prefix=, onerror=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "path", 
      "prefix", 
      "onerror"
    ], 
    "code_flags": 99, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/common/Lib/pkgutil.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pkgutil.zipimporter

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

- pkgutil.ImpImporter — DECLARES_METHOD → pkgutil.ImpImporter.find_module (Runtime class dictionary)
- pkgutil.ImpImporter — DECLARES_METHOD → pkgutil.ImpImporter.iter_modules (Runtime class dictionary)
- pkgutil.ImpLoader — DECLARES_METHOD → pkgutil.ImpLoader._fix_name (Runtime class dictionary)
- pkgutil.ImpLoader — DECLARES_METHOD → pkgutil.ImpLoader._get_delegate (Runtime class dictionary)
- pkgutil.ImpLoader — DECLARES_METHOD → pkgutil.ImpLoader._reopen (Runtime class dictionary)
- pkgutil.ImpLoader — DECLARES_METHOD → pkgutil.ImpLoader.get_code (Runtime class dictionary)
- pkgutil.ImpLoader — DECLARES_METHOD → pkgutil.ImpLoader.get_data (Runtime class dictionary)
- pkgutil.ImpLoader — DECLARES_METHOD → pkgutil.ImpLoader.get_filename (Runtime class dictionary)
- pkgutil.ImpLoader — DECLARES_METHOD → pkgutil.ImpLoader.get_source (Runtime class dictionary)
- pkgutil.ImpLoader — DECLARES_METHOD → pkgutil.ImpLoader.is_package (Runtime class dictionary)
- pkgutil.ImpLoader — DECLARES_METHOD → pkgutil.ImpLoader.load_module (Runtime class dictionary)
- pkgutil.ModuleType — INHERITS → __builtin__.object (Runtime class __bases__)
- pkgutil.zipimporter — INHERITS → __builtin__.object (Runtime class __bases__)
- pkgutil — IMPORTS → imp (Runtime module namespace reference)
- pkgutil — IMPORTS → os (Runtime module namespace reference)
- pkgutil — IMPORTS → sys (Runtime module namespace reference)
- pkgutil — IMPORTS → zipimport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:21Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 17 relationships.
