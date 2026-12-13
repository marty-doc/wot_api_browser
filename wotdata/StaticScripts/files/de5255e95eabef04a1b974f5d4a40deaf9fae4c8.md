# Static script analysis

- Source: scripts/client/last_stand/last_stand_module.py
- Source type: loose
- Package: 
- SHA-1: a1686dff12ac6e9173f4c18a5488da1210c85f4b
- Status: **SOURCE_PARSED**
- Module: last_stand_module

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- LastStandModeModule — class (line 7)
  - Bases: object
  - Decorators: Name(id='registerModule', ctx=Load())
- LastStandModeModule.name — assignment (line 10)
- LastStandModeModule.desc — assignment (line 11)
- LastStandModeModule.group — assignment (line 12)
- LastStandModeModule.systems — assignment (line 13)
- LastStandModeModule.components — assignment (line 14)

## Imports and inheritance

- last_stand_module -> __future__ (IMPORTS, line 2)
- last_stand_module -> CGF (IMPORTS, line 3)
- last_stand_module -> cgf_script.registration (IMPORTS, line 4)
- last_stand_module -> last_stand.cgf_components.show_event_component (IMPORTS, line 5)
- last_stand_module.LastStandModeModule -> object (INHERITS, line 7)

## Function and method calls

- LastStandModeModule -> CGF.RegisterSystem (line 13)

## Attribute access

- CGF.RegisterSystem [LOAD] (line 13)
- CGF.Domain.Client [LOAD] (line 13)
- CGF.Domain [LOAD] (line 13)

## Control flow and exception handling


## Name references

- CGF in LastStandModeModule (line 13)
- LSShowEventSystem in LastStandModeModule (line 13)
- CGF in LastStandModeModule (line 13)
- LSShowEventComponent in LastStandModeModule (line 14)
