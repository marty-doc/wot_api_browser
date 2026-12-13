# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/meta/IngameDetailsHelpWindowMeta.py
- Source type: loose
- Package: 
- SHA-1: 10ab5bcb42102f7e9b406e93bda6a89b28e29f1b
- Status: **SOURCE_PARSED**
- Module: IngameDetailsHelpWindowMeta

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- IngameDetailsHelpWindowMeta — class (line 4)
  - Bases: AbstractWindowView
- IngameDetailsHelpWindowMeta.requestPageData — method (line 6)
  - Arguments: self; index
- IngameDetailsHelpWindowMeta.as_setPaginatorDataS — method (line 9)
  - Arguments: self; pages
- IngameDetailsHelpWindowMeta.as_setPageDataS — method (line 13)
  - Arguments: self; data

## Imports and inheritance

- IngameDetailsHelpWindowMeta -> gui.Scaleform.framework.entities.abstract.AbstractWindowView (IMPORTS, line 2)
- IngameDetailsHelpWindowMeta.IngameDetailsHelpWindowMeta -> AbstractWindowView (INHERITS, line 4)

## Function and method calls

- IngameDetailsHelpWindowMeta.requestPageData -> self._printOverrideError (line 7)
- IngameDetailsHelpWindowMeta.as_setPaginatorDataS -> self._isDAAPIInited (line 10)
- IngameDetailsHelpWindowMeta.as_setPaginatorDataS -> self.flashObject.as_setPaginatorData (line 11)
- IngameDetailsHelpWindowMeta.as_setPageDataS -> self._isDAAPIInited (line 14)
- IngameDetailsHelpWindowMeta.as_setPageDataS -> self.flashObject.as_setPageData (line 15)

## Attribute access

- self._printOverrideError [LOAD] (line 7)
- self._isDAAPIInited [LOAD] (line 10)
- self.flashObject.as_setPaginatorData [LOAD] (line 11)
- self.flashObject [LOAD] (line 11)
- self._isDAAPIInited [LOAD] (line 14)
- self.flashObject.as_setPageData [LOAD] (line 15)
- self.flashObject [LOAD] (line 15)

## Control flow and exception handling

- IF in IngameDetailsHelpWindowMeta.as_setPaginatorDataS (line 10)
- RETURN in IngameDetailsHelpWindowMeta.as_setPaginatorDataS (line 11)
- IF in IngameDetailsHelpWindowMeta.as_setPageDataS (line 14)
- RETURN in IngameDetailsHelpWindowMeta.as_setPageDataS (line 15)

## Name references

- self in IngameDetailsHelpWindowMeta.requestPageData (line 7)
- self in IngameDetailsHelpWindowMeta.as_setPaginatorDataS (line 10)
- self in IngameDetailsHelpWindowMeta.as_setPaginatorDataS (line 11)
- pages in IngameDetailsHelpWindowMeta.as_setPaginatorDataS (line 11)
- self in IngameDetailsHelpWindowMeta.as_setPageDataS (line 14)
- self in IngameDetailsHelpWindowMeta.as_setPageDataS (line 15)
- data in IngameDetailsHelpWindowMeta.as_setPageDataS (line 15)
