# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyViewMeta.pyc
- Source type: loose
- Package: 
- SHA-1: 7c4a4e8ef651f42a501a6edce3321b619fb53cdf
- Status: **BYTECODE_DECOMPILED**
- Module: BaseRallyViewMeta

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- BaseRallyViewMeta — class (line 4)
  - Bases: AbstractRallyView
- BaseRallyViewMeta.as_setCoolDownS — method (line 6)
  - Arguments: self; value; requestId

## Imports and inheritance

- BaseRallyViewMeta -> gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView (IMPORTS, line 2)
- BaseRallyViewMeta.BaseRallyViewMeta -> AbstractRallyView (INHERITS, line 4)

## Function and method calls

- BaseRallyViewMeta.as_setCoolDownS -> self._isDAAPIInited (line 7)
- BaseRallyViewMeta.as_setCoolDownS -> self.flashObject.as_setCoolDown (line 8)

## Attribute access

- self._isDAAPIInited [LOAD] (line 7)
- self.flashObject.as_setCoolDown [LOAD] (line 8)
- self.flashObject [LOAD] (line 8)

## Control flow and exception handling

- IF in BaseRallyViewMeta.as_setCoolDownS (line 7)
- RETURN in BaseRallyViewMeta.as_setCoolDownS (line 8)

## Name references

- self in BaseRallyViewMeta.as_setCoolDownS (line 7)
- self in BaseRallyViewMeta.as_setCoolDownS (line 8)
- value in BaseRallyViewMeta.as_setCoolDownS (line 8)
- requestId in BaseRallyViewMeta.as_setCoolDownS (line 8)
