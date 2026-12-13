# Static script analysis

- Source: scripts/client/fun_random/gui/prb_control/storages/fun_random_storage.py
- Source type: loose
- Package: 
- SHA-1: 6ae35a620c488670bf0939b7d6c6ac46c06bc53e
- Status: **SOURCE_PARSED**
- Module: fun_random_storage

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- FunRandomStorage — class (line 8)
  - Bases: SessionStorage
- FunRandomStorage.__funRandomController — assignment (line 9)
- FunRandomStorage.isModeSelected — method (line 11)
  - Arguments: self
- FunRandomStorage.isModeSelected.desiredSubMode — assignment (line 12)
- FunRandomStorage.isModeSelected.isSelected — assignment (line 13)
- FunRandomStorage.isModeSelected.desiredSubModeID — assignment (line 14)

## Imports and inheritance

- fun_random_storage -> __future__ (IMPORTS, line 2)
- fun_random_storage -> fun_random_common.fun_constants (IMPORTS, line 3)
- fun_random_storage -> gui.prb_control.storages.local_storage (IMPORTS, line 4)
- fun_random_storage -> helpers (IMPORTS, line 5)
- fun_random_storage -> skeletons.gui.game_control (IMPORTS, line 6)
- fun_random_storage.FunRandomStorage -> SessionStorage (INHERITS, line 8)

## Function and method calls

- FunRandomStorage -> dependency.descriptor (line 9)
- FunRandomStorage.isModeSelected -> self.__funRandomController.subModesHolder.getDesiredSubMode (line 12)
- FunRandomStorage.isModeSelected -> desiredSubMode.isAvailable (line 13)
- FunRandomStorage.isModeSelected -> desiredSubMode.getSubModeID (line 14)
- FunRandomStorage.isModeSelected -> self.__funRandomController.setDesiredSubModeID (line 15)

## Attribute access

- dependency.descriptor [LOAD] (line 9)
- self.__funRandomController.subModesHolder.getDesiredSubMode [LOAD] (line 12)
- self.__funRandomController.subModesHolder [LOAD] (line 12)
- self.__funRandomController [LOAD] (line 12)
- desiredSubMode.isAvailable [LOAD] (line 13)
- desiredSubMode.getSubModeID [LOAD] (line 14)
- self.__funRandomController.setDesiredSubModeID [LOAD] (line 15)
- self.__funRandomController [LOAD] (line 15)

## Control flow and exception handling

- RETURN in FunRandomStorage.isModeSelected (line 16)

## Name references

- dependency in FunRandomStorage (line 9)
- IFunRandomController in FunRandomStorage (line 9)
- self in FunRandomStorage.isModeSelected (line 12)
- desiredSubMode in FunRandomStorage.isModeSelected (line 13)
- None in FunRandomStorage.isModeSelected (line 13)
- desiredSubMode in FunRandomStorage.isModeSelected (line 13)
- isSelected in FunRandomStorage.isModeSelected (line 14)
- desiredSubMode in FunRandomStorage.isModeSelected (line 14)
- UNKNOWN_EVENT_ID in FunRandomStorage.isModeSelected (line 14)
- self in FunRandomStorage.isModeSelected (line 15)
- desiredSubModeID in FunRandomStorage.isModeSelected (line 15)
- isSelected in FunRandomStorage.isModeSelected (line 16)
