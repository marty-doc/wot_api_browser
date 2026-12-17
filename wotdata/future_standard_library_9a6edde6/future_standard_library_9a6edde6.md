# future.standard_library runtime API

- Module: future.standard_library
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:36Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### future.standard_library

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "MOVES", 
    "PY2", 
    "PY3", 
    "RENAMES", 
    "REPLACED_MODULES", 
    "RenameImport", 
    "TOP_LEVEL_MODULES", 
    "_formatter", 
    "_handler", 
    "absolute_import", 
    "cache_py2_modules", 
    "contextlib", 
    "copy", 
    "detect_hooks", 
    "disable_hooks", 
    "division", 
    "enable_hooks", 
    "exclude_local_folder_imports", 
    "flog", 
    "from_import", 
    "hooks", 
    "imp", 
    "import_", 
    "import_top_level_modules", 
    "install_aliases", 
    "install_hooks", 
    "is_py2_stdlib_module", 
    "logging", 
    "os", 
    "print_function", 
    "remove_hooks", 
    "restore_sys_modules", 
    "scrub_future_sys_modules", 
    "scrub_py2_sys_modules", 
    "suspend_hooks", 
    "sys"
  ]
}

### future.standard_library.PY2

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### future.standard_library.PY3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### future.standard_library.RenameImport

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "RENAMER", 
    "_find_and_load_module", 
    "find_module", 
    "load_module"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.standard_library.RenameImport._find_and_load_module

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.standard_library.RenameImport", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "path"
    ], 
    "code_flags": 90179, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/standard_library/__init__.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.standard_library.RenameImport.find_module

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.standard_library.RenameImport", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fullname", 
      "path"
    ], 
    "code_flags": 90179, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/standard_library/__init__.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.standard_library.RenameImport.load_module

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.standard_library.RenameImport", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/standard_library/__init__.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.standard_library._formatter

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_fmt", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "datefmt", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "logging.Formatter"
}

### future.standard_library._handler

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "lock", 
      "type": "threading._RLock"
    }, 
    {
      "name": "_name", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "formatter", 
      "type": "logging.Formatter"
    }, 
    {
      "name": "stream", 
      "type": "BigWorld.PyOutputStream"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "logging.StreamHandler"
}

### future.standard_library.cache_py2_modules

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/standard_library/__init__.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.standard_library.detect_hooks

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/standard_library/__init__.py", 
    "first_line": 585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.standard_library.disable_hooks

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/standard_library/__init__.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.standard_library.enable_hooks

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/standard_library/__init__.py", 
    "first_line": 549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.standard_library.exclude_local_folder_imports

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.standard_library.flog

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### future.standard_library.from_import

- Kind: function
- Signature: (module_name, *symbol_names, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "module_name"
    ], 
    "code_flags": 90191, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/standard_library/__init__.py", 
    "first_line": 707, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.standard_library.hooks

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.standard_library.import_

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "module_name", 
      "backport"
    ], 
    "code_flags": 90179, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/standard_library/__init__.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.standard_library.import_top_level_modules

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/standard_library/__init__.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.standard_library.install_aliases

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/standard_library/__init__.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.standard_library.install_hooks

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/standard_library/__init__.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.standard_library.is_py2_stdlib_module

- Kind: function
- Signature: (m)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "m"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/standard_library/__init__.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.standard_library.remove_hooks

- Kind: function
- Signature: (scrub_sys_modules=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "scrub_sys_modules"
    ], 
    "code_flags": 90179, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/standard_library/__init__.py", 
    "first_line": 557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.standard_library.restore_sys_modules

- Kind: function
- Signature: (scrubbed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "scrubbed"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/standard_library/__init__.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.standard_library.scrub_future_sys_modules

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/standard_library/__init__.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.standard_library.scrub_py2_sys_modules

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/standard_library/__init__.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.standard_library.suspend_hooks

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- future.standard_library.RenameImport — DECLARES_METHOD → future.standard_library.RenameImport._find_and_load_module (Runtime class dictionary)
- future.standard_library.RenameImport — DECLARES_METHOD → future.standard_library.RenameImport.find_module (Runtime class dictionary)
- future.standard_library.RenameImport — DECLARES_METHOD → future.standard_library.RenameImport.load_module (Runtime class dictionary)
- future.standard_library.RenameImport — INHERITS → __builtin__.object (Runtime class __bases__)
- future.standard_library.exclude_local_folder_imports — INHERITS → __builtin__.object (Runtime class __bases__)
- future.standard_library.hooks — INHERITS → __builtin__.object (Runtime class __bases__)
- future.standard_library.suspend_hooks — INHERITS → __builtin__.object (Runtime class __bases__)
- future.standard_library — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- future.standard_library — EXPOSES_RUNTIME_INSTANCE → logging.Formatter (Instance found in module global namespace)
- future.standard_library — EXPOSES_RUNTIME_INSTANCE → logging.StreamHandler (Instance found in module global namespace)
- future.standard_library — IMPORTS → contextlib (Runtime module namespace reference)
- future.standard_library — IMPORTS → copy (Runtime module namespace reference)
- future.standard_library — IMPORTS → imp (Runtime module namespace reference)
- future.standard_library — IMPORTS → logging (Runtime module namespace reference)
- future.standard_library — IMPORTS → os (Runtime module namespace reference)
- future.standard_library — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:36Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 16 relationships.
