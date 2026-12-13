# Static script analysis

- Source: scripts/client/gui/platform/wgnp/__init__.py
- Source type: loose
- Package: 
- SHA-1: 5d256377270f62dceb26040905342248babdd966
- Status: **SOURCE_PARSED**
- Module: __init__

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- __all__ — assignment (line 9)
- getWGNPRequestControllers — function (line 11)
  - Arguments: manager
- getWGNPRequestControllers.wgnpSteamAccController — assignment (line 12)
- getWGNPRequestControllers.wgnpDemoAccController — assignment (line 15)
- getWGNPRequestControllers.wgnpGeneralController — assignment (line 18)

## Imports and inheritance

- __init__ -> typing (IMPORTS, line 2)
- __init__ -> gui.platform.wgnp.steam_account.controller (IMPORTS, line 3)
- __init__ -> gui.platform.wgnp.demo_account.controller (IMPORTS, line 4)
- __init__ -> gui.platform.wgnp.general.controller (IMPORTS, line 5)
- __init__ -> skeletons.gui.platform.wgnp_controllers (IMPORTS, line 6)
- __init__ -> helpers.dependency (IMPORTS, line 8)

## Function and method calls

- getWGNPRequestControllers -> WGNPSteamAccRequestController (line 12)
- getWGNPRequestControllers -> wgnpSteamAccController.init (line 13)
- getWGNPRequestControllers -> manager.addInstance (line 14)
- getWGNPRequestControllers -> WGNPDemoAccRequestController (line 15)
- getWGNPRequestControllers -> wgnpDemoAccController.init (line 16)
- getWGNPRequestControllers -> manager.addInstance (line 17)
- getWGNPRequestControllers -> WGNPGeneralRequestController (line 18)
- getWGNPRequestControllers -> wgnpGeneralController.init (line 19)
- getWGNPRequestControllers -> manager.addInstance (line 20)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 7)
- wgnpSteamAccController.init [LOAD] (line 13)
- manager.addInstance [LOAD] (line 14)
- wgnpDemoAccController.init [LOAD] (line 16)
- manager.addInstance [LOAD] (line 17)
- wgnpGeneralController.init [LOAD] (line 19)
- manager.addInstance [LOAD] (line 20)

## Control flow and exception handling

- IF in __init__ (line 7)

## Name references

- typing in __init__ (line 7)
- WGNPSteamAccRequestController in getWGNPRequestControllers (line 12)
- wgnpSteamAccController in getWGNPRequestControllers (line 13)
- manager in getWGNPRequestControllers (line 14)
- IWGNPSteamAccRequestController in getWGNPRequestControllers (line 14)
- wgnpSteamAccController in getWGNPRequestControllers (line 14)
- WGNPDemoAccRequestController in getWGNPRequestControllers (line 15)
- wgnpDemoAccController in getWGNPRequestControllers (line 16)
- manager in getWGNPRequestControllers (line 17)
- IWGNPDemoAccRequestController in getWGNPRequestControllers (line 17)
- wgnpDemoAccController in getWGNPRequestControllers (line 17)
- WGNPGeneralRequestController in getWGNPRequestControllers (line 18)
- wgnpGeneralController in getWGNPRequestControllers (line 19)
- manager in getWGNPRequestControllers (line 20)
- IWGNPGeneralRequestController in getWGNPRequestControllers (line 20)
- wgnpGeneralController in getWGNPRequestControllers (line 20)
