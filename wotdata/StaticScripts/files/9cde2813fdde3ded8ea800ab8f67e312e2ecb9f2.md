# Static script analysis

- Source: scripts/client/GrinchBotOwnershipController.py
- Source type: loose
- Package: 
- SHA-1: e5291cdfc493a5e54be4fb938c19ccc187b1e5ae
- Status: **SOURCE_PARSED**
- Module: GrinchBotOwnershipController

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- GrinchBotOwnershipController — class (line 5)
  - Bases: DynamicScriptComponent
- GrinchBotOwnershipController._onAvatarReady — method (line 7)
  - Arguments: self
- GrinchBotOwnershipController.set_slavesLimit — method (line 11)
  - Arguments: self; _
- GrinchBotOwnershipController.set_slaves — method (line 14)
  - Arguments: self; _
- GrinchBotOwnershipController.slavesCount — property (line 17)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- GrinchBotOwnershipController._sendOwnershipStateChangedEvent — method (line 23)
  - Arguments: self

## Imports and inheritance

- GrinchBotOwnershipController -> __future__ (IMPORTS, line 2)
- GrinchBotOwnershipController -> script_component.DynamicScriptComponent (IMPORTS, line 3)
- GrinchBotOwnershipController.GrinchBotOwnershipController -> DynamicScriptComponent (INHERITS, line 5)
- GrinchBotOwnershipController -> grinch.gui.shared.events (IMPORTS, line 24)
- GrinchBotOwnershipController -> gui.shared (IMPORTS, line 25)

## Function and method calls

- GrinchBotOwnershipController._onAvatarReady -> super()._onAvatarReady (line 8)
- GrinchBotOwnershipController._onAvatarReady -> super (line 8)
- GrinchBotOwnershipController._onAvatarReady -> self._sendOwnershipStateChangedEvent (line 9)
- GrinchBotOwnershipController.set_slavesLimit -> self._sendOwnershipStateChangedEvent (line 12)
- GrinchBotOwnershipController.set_slaves -> self._sendOwnershipStateChangedEvent (line 15)
- GrinchBotOwnershipController.slavesCount -> len (line 20)
- GrinchBotOwnershipController._sendOwnershipStateChangedEvent -> g_eventBus.handleEvent (line 27)
- GrinchBotOwnershipController._sendOwnershipStateChangedEvent -> BotOwnershipEvent (line 27)

## Attribute access

- super()._onAvatarReady [LOAD] (line 8)
- self._sendOwnershipStateChangedEvent [LOAD] (line 9)
- self._sendOwnershipStateChangedEvent [LOAD] (line 12)
- self._sendOwnershipStateChangedEvent [LOAD] (line 15)
- self.slaves [LOAD] (line 19)
- self.slaves [LOAD] (line 20)
- self.entity.isPlayerVehicle [LOAD] (line 26)
- self.entity [LOAD] (line 26)
- g_eventBus.handleEvent [LOAD] (line 27)
- BotOwnershipEvent.OWNERSHIP_STATE_CHANGED [LOAD] (line 27)
- self.slavesLimit [LOAD] (line 27)
- self.slavesCount [LOAD] (line 27)
- EVENT_BUS_SCOPE.BATTLE [LOAD] (line 27)

## Control flow and exception handling

- IF in GrinchBotOwnershipController.slavesCount (line 19)
- RETURN in GrinchBotOwnershipController.slavesCount (line 20)
- RETURN in GrinchBotOwnershipController.slavesCount (line 21)
- IF in GrinchBotOwnershipController._sendOwnershipStateChangedEvent (line 26)

## Name references

- super in GrinchBotOwnershipController._onAvatarReady (line 8)
- GrinchBotOwnershipController in GrinchBotOwnershipController._onAvatarReady (line 8)
- self in GrinchBotOwnershipController._onAvatarReady (line 8)
- self in GrinchBotOwnershipController._onAvatarReady (line 9)
- self in GrinchBotOwnershipController.set_slavesLimit (line 12)
- self in GrinchBotOwnershipController.set_slaves (line 15)
- self in GrinchBotOwnershipController.slavesCount (line 19)
- len in GrinchBotOwnershipController.slavesCount (line 20)
- self in GrinchBotOwnershipController.slavesCount (line 20)
- self in GrinchBotOwnershipController._sendOwnershipStateChangedEvent (line 26)
- g_eventBus in GrinchBotOwnershipController._sendOwnershipStateChangedEvent (line 27)
- BotOwnershipEvent in GrinchBotOwnershipController._sendOwnershipStateChangedEvent (line 27)
- BotOwnershipEvent in GrinchBotOwnershipController._sendOwnershipStateChangedEvent (line 27)
- self in GrinchBotOwnershipController._sendOwnershipStateChangedEvent (line 27)
- self in GrinchBotOwnershipController._sendOwnershipStateChangedEvent (line 27)
- EVENT_BUS_SCOPE in GrinchBotOwnershipController._sendOwnershipStateChangedEvent (line 27)
