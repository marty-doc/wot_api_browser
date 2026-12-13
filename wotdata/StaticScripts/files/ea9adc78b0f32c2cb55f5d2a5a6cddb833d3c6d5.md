# Static script analysis

- Source: scripts/client/resource_well/gui/game_control/__init__.py
- Source type: loose
- Package: 
- SHA-1: 5a0b036caf237db3745223767d73aa157fa3eac2
- Status: **SOURCE_PARSED**
- Module: __init__

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- registerResourceWellController — function (line 7)

## Imports and inheritance

- __init__ -> __future__ (IMPORTS, line 2)
- __init__ -> gui.shared.system_factory (IMPORTS, line 3)
- __init__ -> resource_well.gui.game_control.resource_well_controller (IMPORTS, line 4)
- __init__ -> skeletons.gui.resource_well (IMPORTS, line 5)

## Function and method calls

- registerResourceWellController -> registerGameControllers (line 8)

## Attribute access


## Control flow and exception handling


## Name references

- registerGameControllers in registerResourceWellController (line 8)
- IResourceWellController in registerResourceWellController (line 8)
- ResourceWellController in registerResourceWellController (line 8)
- True in registerResourceWellController (line 8)
