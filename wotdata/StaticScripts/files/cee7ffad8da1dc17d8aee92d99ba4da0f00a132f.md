# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/meta/IconPriceDialogMeta.pyc
- Source type: loose
- Package: 
- SHA-1: 0d044841186b22c5a962191ab39218e9145a4925
- Status: **BYTECODE_DECOMPILED**
- Module: IconPriceDialogMeta

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- IconPriceDialogMeta — class (line 4)
  - Bases: IconDialog
- IconPriceDialogMeta.as_setMessagePriceS — method (line 6)
  - Arguments: self; dialogData
- IconPriceDialogMeta.as_setPriceLabelS — method (line 10)
  - Arguments: self; label
- IconPriceDialogMeta.as_setOperationAllowedS — method (line 14)
  - Arguments: self; isAllowed

## Imports and inheritance

- IconPriceDialogMeta -> gui.Scaleform.daapi.view.dialogs.IconDialog (IMPORTS, line 2)
- IconPriceDialogMeta.IconPriceDialogMeta -> IconDialog (INHERITS, line 4)

## Function and method calls

- IconPriceDialogMeta.as_setMessagePriceS -> self._isDAAPIInited (line 7)
- IconPriceDialogMeta.as_setMessagePriceS -> self.flashObject.as_setMessagePrice (line 8)
- IconPriceDialogMeta.as_setPriceLabelS -> self._isDAAPIInited (line 11)
- IconPriceDialogMeta.as_setPriceLabelS -> self.flashObject.as_setPriceLabel (line 12)
- IconPriceDialogMeta.as_setOperationAllowedS -> self._isDAAPIInited (line 15)
- IconPriceDialogMeta.as_setOperationAllowedS -> self.flashObject.as_setOperationAllowed (line 16)

## Attribute access

- self._isDAAPIInited [LOAD] (line 7)
- self.flashObject.as_setMessagePrice [LOAD] (line 8)
- self.flashObject [LOAD] (line 8)
- self._isDAAPIInited [LOAD] (line 11)
- self.flashObject.as_setPriceLabel [LOAD] (line 12)
- self.flashObject [LOAD] (line 12)
- self._isDAAPIInited [LOAD] (line 15)
- self.flashObject.as_setOperationAllowed [LOAD] (line 16)
- self.flashObject [LOAD] (line 16)

## Control flow and exception handling

- IF in IconPriceDialogMeta.as_setMessagePriceS (line 7)
- RETURN in IconPriceDialogMeta.as_setMessagePriceS (line 8)
- IF in IconPriceDialogMeta.as_setPriceLabelS (line 11)
- RETURN in IconPriceDialogMeta.as_setPriceLabelS (line 12)
- IF in IconPriceDialogMeta.as_setOperationAllowedS (line 15)
- RETURN in IconPriceDialogMeta.as_setOperationAllowedS (line 16)

## Name references

- self in IconPriceDialogMeta.as_setMessagePriceS (line 7)
- self in IconPriceDialogMeta.as_setMessagePriceS (line 8)
- dialogData in IconPriceDialogMeta.as_setMessagePriceS (line 8)
- self in IconPriceDialogMeta.as_setPriceLabelS (line 11)
- self in IconPriceDialogMeta.as_setPriceLabelS (line 12)
- label in IconPriceDialogMeta.as_setPriceLabelS (line 12)
- self in IconPriceDialogMeta.as_setOperationAllowedS (line 15)
- self in IconPriceDialogMeta.as_setOperationAllowedS (line 16)
- isAllowed in IconPriceDialogMeta.as_setOperationAllowedS (line 16)
