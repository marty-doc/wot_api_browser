# bw_site runtime API

- Module: bw_site
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:07Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### bw_site

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BWAutoImport", 
    "BWLogging", 
    "BWUtil", 
    "BigWorld", 
    "DEFAULT_ENCODING", 
    "NOARCH_SUFFIX", 
    "NOTICE_MSG", 
    "PLATFORM_SUFFIX", 
    "ResMgr", 
    "_Helper", 
    "_init_pathinfo", 
    "absolute_import", 
    "addpackage", 
    "addsitedir", 
    "addsitepackages", 
    "builtins", 
    "bwdeprecations", 
    "fnmatch", 
    "getsitepackages", 
    "logging", 
    "main", 
    "os", 
    "patch_future_builtins_open", 
    "print_function", 
    "pydoc", 
    "resMgrDirExists", 
    "resMgrListDir", 
    "revert_builtin_open_patch", 
    "set_builtin_open_patch", 
    "set_default_encoding", 
    "set_helper", 
    "set_threading_bootstrap", 
    "set_twisted_reactor", 
    "setup_paths", 
    "sys", 
    "traceback"
  ]
}

### bw_site.DEFAULT_ENCODING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### bw_site.NOARCH_SUFFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### bw_site.NOTICE_MSG

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bw_site.PLATFORM_SUFFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### bw_site._Helper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### bw_site._init_pathinfo

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bw_site.addpackage

- Kind: function
- Signature: (sitedir, name, known_paths)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bw_site.addsitedir

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bw_site.addsitepackages

- Kind: function
- Signature: (known_paths)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bw_site.getsitepackages

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bw_site.main

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bw_site.patch_future_builtins_open

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bw_site.resMgrDirExists

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bw_site.resMgrListDir

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bw_site.revert_builtin_open_patch

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bw_site.set_builtin_open_patch

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bw_site.set_default_encoding

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bw_site.set_helper

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bw_site.set_threading_bootstrap

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bw_site.set_twisted_reactor

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bw_site.setup_paths

- Kind: function
- Signature: ()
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

- bw_site._Helper — INHERITS → __builtin__.object (Runtime class __bases__)
- bw_site — IMPORTS → BWAutoImport (Runtime module namespace reference)
- bw_site — IMPORTS → BWLogging (Runtime module namespace reference)
- bw_site — IMPORTS → BWUtil (Runtime module namespace reference)
- bw_site — IMPORTS → BigWorld (Runtime module namespace reference)
- bw_site — IMPORTS → ResMgr (Runtime module namespace reference)
- bw_site — IMPORTS → __builtin__ (Runtime module namespace reference)
- bw_site — IMPORTS → bwdeprecations (Runtime module namespace reference)
- bw_site — IMPORTS → fnmatch (Runtime module namespace reference)
- bw_site — IMPORTS → logging (Runtime module namespace reference)
- bw_site — IMPORTS → os (Runtime module namespace reference)
- bw_site — IMPORTS → pydoc (Runtime module namespace reference)
- bw_site — IMPORTS → sys (Runtime module namespace reference)
- bw_site — IMPORTS → traceback (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:20Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 14 relationships.
