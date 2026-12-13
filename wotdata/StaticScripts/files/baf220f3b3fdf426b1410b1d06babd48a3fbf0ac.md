# Static script analysis

- Source: scripts/client/gui/Scaleform/framework/entities/view_interface.py
- Source type: loose
- Package: 
- SHA-1: 4b2606f437bdaa76e7cc802c6d00c30833d5fade
- Status: **SOURCE_PARSED**
- Module: view_interface

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ViewInterface — class (line 4)
  - Bases: object
- ViewInterface.uiImpl — property (line 6)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ViewInterface.layer — property (line 10)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ViewInterface.viewScope — property (line 14)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ViewInterface.key — property (line 18)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ViewInterface.alias — property (line 22)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ViewInterface.uniqueName — property (line 26)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ViewInterface.settings — property (line 30)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ViewInterface.soundManager — property (line 34)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ViewInterface.isViewModal — method (line 38)
  - Arguments: self
- ViewInterface.getAlias — method (line 41)
  - Arguments: self
- ViewInterface.setAlias — method (line 44)
  - Arguments: self; alias
- ViewInterface.getSubContainersSettings — method (line 47)
  - Arguments: self
- ViewInterface.getUniqueName — method (line 50)
  - Arguments: self
- ViewInterface.setUniqueName — method (line 53)
  - Arguments: self; name
- ViewInterface.getCurrentScope — method (line 56)
  - Arguments: self
- ViewInterface.setCurrentScope — method (line 59)
  - Arguments: self; scope

## Imports and inheritance

- view_interface -> __future__ (IMPORTS, line 2)
- view_interface.ViewInterface -> object (INHERITS, line 4)

## Function and method calls


## Attribute access


## Control flow and exception handling

- RAISE in ViewInterface.uiImpl (line 8)
- RAISE in ViewInterface.layer (line 12)
- RAISE in ViewInterface.viewScope (line 16)
- RAISE in ViewInterface.key (line 20)
- RAISE in ViewInterface.alias (line 24)
- RAISE in ViewInterface.uniqueName (line 28)
- RAISE in ViewInterface.settings (line 32)
- RAISE in ViewInterface.soundManager (line 36)
- RAISE in ViewInterface.isViewModal (line 39)
- RAISE in ViewInterface.getAlias (line 42)
- RAISE in ViewInterface.setAlias (line 45)
- RAISE in ViewInterface.getSubContainersSettings (line 48)
- RAISE in ViewInterface.getUniqueName (line 51)
- RAISE in ViewInterface.setUniqueName (line 54)
- RAISE in ViewInterface.getCurrentScope (line 57)
- RAISE in ViewInterface.setCurrentScope (line 60)

## Name references

- NotImplementedError in ViewInterface.uiImpl (line 8)
- NotImplementedError in ViewInterface.layer (line 12)
- NotImplementedError in ViewInterface.viewScope (line 16)
- NotImplementedError in ViewInterface.key (line 20)
- NotImplementedError in ViewInterface.alias (line 24)
- NotImplementedError in ViewInterface.uniqueName (line 28)
- NotImplementedError in ViewInterface.settings (line 32)
- NotImplementedError in ViewInterface.soundManager (line 36)
- NotImplementedError in ViewInterface.isViewModal (line 39)
- NotImplementedError in ViewInterface.getAlias (line 42)
- NotImplementedError in ViewInterface.setAlias (line 45)
- NotImplementedError in ViewInterface.getSubContainersSettings (line 48)
- NotImplementedError in ViewInterface.getUniqueName (line 51)
- NotImplementedError in ViewInterface.setUniqueName (line 54)
- NotImplementedError in ViewInterface.getCurrentScope (line 57)
- NotImplementedError in ViewInterface.setCurrentScope (line 60)
