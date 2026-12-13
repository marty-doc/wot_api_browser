# Static script analysis

- Source: scripts/client/gui/impl/utils/path.pyc
- Source type: loose
- Package: 
- SHA-1: 22a90a58a41fffe54045f02734c910380d84143d
- Status: **BYTECODE_DECOMPILED**
- Module: path

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- _logger — assignment (line 10)
- normalizeGfImagePath — function (line 12)
  - Arguments: imgPath
- normalizeGfImagePath.newPath — assignment (line 17)
- normalizeGfImagePath.newPath — assignment (line 18)
- normalizeGfImagePath.newPath — assignment (line 20)

## Imports and inheritance

- path -> __future__ (IMPORTS, line 2)
- path -> logging (IMPORTS, line 3)
- path -> typing (IMPORTS, line 4)
- path -> past.builtins (IMPORTS, line 5)
- path -> constants (IMPORTS, line 6)
- path -> gui.shared.utils.functions (IMPORTS, line 7)
- path -> typing (IMPORTS, line 9)

## Function and method calls

- path -> logging.getLogger (line 10)
- normalizeGfImagePath -> isinstance (line 13)
- normalizeGfImagePath -> _logger.warning (line 14)
- normalizeGfImagePath -> getAbsoluteUrl (line 17)
- normalizeGfImagePath -> str (line 17)
- normalizeGfImagePath -> newPath.replace (line 18)
- normalizeGfImagePath -> newPath.startswith (line 19)
- normalizeGfImagePath -> join (line 20)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 8)
- logging.getLogger [LOAD] (line 10)
- _logger.warning [LOAD] (line 14)
- newPath.replace [LOAD] (line 18)
- newPath.startswith [LOAD] (line 19)
- GF_RES_PROTOCOL.IMG [LOAD] (line 19)
- join [LOAD] (line 20)
- GF_RES_PROTOCOL.IMG [LOAD] (line 20)

## Control flow and exception handling

- IF in path (line 8)
- IF in normalizeGfImagePath (line 13)
- RETURN in normalizeGfImagePath (line 15)
- IF in normalizeGfImagePath (line 19)
- RETURN in normalizeGfImagePath (line 21)

## Name references

- typing in path (line 8)
- logging in path (line 10)
- __name__ in path (line 10)
- isinstance in normalizeGfImagePath (line 13)
- imgPath in normalizeGfImagePath (line 13)
- basestring in normalizeGfImagePath (line 13)
- imgPath in normalizeGfImagePath (line 13)
- _logger in normalizeGfImagePath (line 14)
- imgPath in normalizeGfImagePath (line 14)
- None in normalizeGfImagePath (line 15)
- getAbsoluteUrl in normalizeGfImagePath (line 17)
- str in normalizeGfImagePath (line 17)
- imgPath in normalizeGfImagePath (line 17)
- newPath in normalizeGfImagePath (line 18)
- newPath in normalizeGfImagePath (line 19)
- GF_RES_PROTOCOL in normalizeGfImagePath (line 19)
- GF_RES_PROTOCOL in normalizeGfImagePath (line 20)
- newPath in normalizeGfImagePath (line 20)
- newPath in normalizeGfImagePath (line 21)
