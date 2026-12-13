# imp runtime API

- Module: imp
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:21Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### imp

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

This module provides the components needed to build your own
__import__ function.  Undocumented functions are obsolete.

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "C_BUILTIN", 
    "C_EXTENSION", 
    "IMP_HOOK", 
    "NullImporter", 
    "PKG_DIRECTORY", 
    "PY_CODERESOURCE", 
    "PY_COMPILED", 
    "PY_FROZEN", 
    "PY_RESOURCE", 
    "PY_SOURCE", 
    "SEARCH_ERROR", 
    "acquire_lock", 
    "find_module", 
    "get_frozen_object", 
    "get_magic", 
    "get_suffixes", 
    "init_builtin", 
    "init_frozen", 
    "is_builtin", 
    "is_frozen", 
    "load_compiled", 
    "load_dynamic", 
    "load_module", 
    "load_package", 
    "load_source", 
    "lock_held", 
    "new_module", 
    "release_lock", 
    "reload"
  ]
}

### imp.C_BUILTIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### imp.C_EXTENSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### imp.IMP_HOOK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### imp.NullImporter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Null importer object

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "find_module"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### imp.PKG_DIRECTORY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### imp.PY_CODERESOURCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### imp.PY_COMPILED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### imp.PY_FROZEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### imp.PY_RESOURCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### imp.PY_SOURCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### imp.SEARCH_ERROR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### imp.acquire_lock

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

acquire_lock() -> None
Acquires the interpreter's import lock for the current thread.
This lock should be used by import hooks to ensure thread-safety
when importing modules.
On platforms without threads, this function does nothing.

Attributes JSON:
{
  "callable": true
}

### imp.find_module

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

find_module(name, [path]) -> (file, filename, (suffix, mode, type))
Search for a module.  If path is omitted or None, search for a
built-in, frozen or special module and continue search in sys.path.
The module name cannot contain '.'; to search for a submodule of a
package, pass the submodule name and the package's __path__.

Attributes JSON:
{
  "callable": true
}

### imp.get_frozen_object

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### imp.get_magic

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

get_magic() -> string
Return the magic number for .pyc or .pyo files.

Attributes JSON:
{
  "callable": true
}

### imp.get_suffixes

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

get_suffixes() -> [(suffix, mode, type), ...]
Return a list of (suffix, mode, type) tuples describing the files
that find_module() looks for.

Attributes JSON:
{
  "callable": true
}

### imp.init_builtin

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### imp.init_frozen

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### imp.is_builtin

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### imp.is_frozen

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### imp.load_compiled

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### imp.load_dynamic

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### imp.load_module

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

load_module(name, file, filename, (suffix, mode, type)) -> module
Load a module, given information returned by find_module().
The module name must include the full package name, if any.

Attributes JSON:
{
  "callable": true
}

### imp.load_package

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### imp.load_source

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### imp.lock_held

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

lock_held() -> boolean
Return True if the import lock is currently held, else False.
On platforms without threads, return False.

Attributes JSON:
{
  "callable": true
}

### imp.new_module

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

new_module(name) -> module
Create a new module.  Do not enter it in sys.modules.
The module name must include the full package name, if any.

Attributes JSON:
{
  "callable": true
}

### imp.release_lock

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

release_lock() -> None
Release the interpreter's import lock.
On platforms without threads, this function does nothing.

Attributes JSON:
{
  "callable": true
}

### imp.reload

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

reload(module) -> module

Reload the module.  The module must have been successfully imported before.

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- imp.NullImporter — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:36:50Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 1 relationships.
