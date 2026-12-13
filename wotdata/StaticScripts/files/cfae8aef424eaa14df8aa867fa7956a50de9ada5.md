# Static script analysis

- Source: scripts/client/messenger/gui/Scaleform/meta/FAQWindowMeta.py
- Source type: loose
- Package: 
- SHA-1: ff905428b2c1c0c9d84fcd7b206b2ebb2daf18ea
- Status: **SOURCE_PARSED**
- Module: FAQWindowMeta

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- FAQWindowMeta — class (line 4)
  - Bases: AbstractWindowView
- FAQWindowMeta.onLinkClicked — method (line 6)
  - Arguments: self; name
- FAQWindowMeta.as_appendTextS — method (line 9)
  - Arguments: self; text

## Imports and inheritance

- FAQWindowMeta -> gui.Scaleform.framework.entities.abstract.AbstractWindowView (IMPORTS, line 2)
- FAQWindowMeta.FAQWindowMeta -> AbstractWindowView (INHERITS, line 4)

## Function and method calls

- FAQWindowMeta.onLinkClicked -> self._printOverrideError (line 7)
- FAQWindowMeta.as_appendTextS -> self._isDAAPIInited (line 10)
- FAQWindowMeta.as_appendTextS -> self.flashObject.as_appendText (line 11)

## Attribute access

- self._printOverrideError [LOAD] (line 7)
- self._isDAAPIInited [LOAD] (line 10)
- self.flashObject.as_appendText [LOAD] (line 11)
- self.flashObject [LOAD] (line 11)

## Control flow and exception handling

- IF in FAQWindowMeta.as_appendTextS (line 10)
- RETURN in FAQWindowMeta.as_appendTextS (line 11)

## Name references

- self in FAQWindowMeta.onLinkClicked (line 7)
- self in FAQWindowMeta.as_appendTextS (line 10)
- self in FAQWindowMeta.as_appendTextS (line 11)
- text in FAQWindowMeta.as_appendTextS (line 11)
