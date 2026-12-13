# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/dialogs/CyberSportDialog.py
- Source type: loose
- Package: 
- SHA-1: 5de4fac397b2a085a977c39294d3aa984a92b1b9
- Status: **SOURCE_PARSED**
- Module: CyberSportDialog

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- CyberSportDialog — class (line 5)
  - Bases: SimpleDialog
- CyberSportDialog.__init__ — method (line 7)
  - Arguments: self; meta; handler

## Imports and inheritance

- CyberSportDialog -> __future__ (IMPORTS, line 2)
- CyberSportDialog -> gui.Scaleform.daapi.view.dialogs.SimpleDialog (IMPORTS, line 3)
- CyberSportDialog.CyberSportDialog -> SimpleDialog (INHERITS, line 5)

## Function and method calls

- CyberSportDialog.__init__ -> super().__init__ (line 8)
- CyberSportDialog.__init__ -> super (line 8)
- CyberSportDialog.__init__ -> meta.getMessage (line 8)
- CyberSportDialog.__init__ -> meta.getTitle (line 8)
- CyberSportDialog.__init__ -> meta.getButtonLabels (line 8)
- CyberSportDialog.__init__ -> meta.getViewScopeType (line 8)

## Attribute access

- super().__init__ [LOAD] (line 8)
- meta.getMessage [LOAD] (line 8)
- meta.getTitle [LOAD] (line 8)
- meta.getButtonLabels [LOAD] (line 8)
- meta.getViewScopeType [LOAD] (line 8)

## Control flow and exception handling


## Name references

- super in CyberSportDialog.__init__ (line 8)
- CyberSportDialog in CyberSportDialog.__init__ (line 8)
- self in CyberSportDialog.__init__ (line 8)
- meta in CyberSportDialog.__init__ (line 8)
- meta in CyberSportDialog.__init__ (line 8)
- meta in CyberSportDialog.__init__ (line 8)
- handler in CyberSportDialog.__init__ (line 8)
- meta in CyberSportDialog.__init__ (line 8)
