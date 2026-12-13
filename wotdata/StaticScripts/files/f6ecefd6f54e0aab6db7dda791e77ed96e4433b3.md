# Static script analysis

- Source: scripts/client/gui/prb_control/storages/tournament_storage.py
- Source type: loose
- Package: 
- SHA-1: 3c6b44e192d9078f696f16210c9e806cb26ffb6b
- Status: **SOURCE_PARSED**
- Module: tournament_storage

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- TournamentStorage — class (line 4)
  - Bases: LocalStorage
- TournamentStorage.__slots__ — assignment (line 5)
- TournamentStorage.__init__ — method (line 7)
  - Arguments: self
- TournamentStorage.fini — method (line 11)
  - Arguments: self
- TournamentStorage.clear — method (line 15)
  - Arguments: self
- TournamentStorage.suspend — method (line 19)
  - Arguments: self
- TournamentStorage.setActiveAnimationIdx — method (line 23)
  - Arguments: self; animIdx
- TournamentStorage.getActiveAnimationIdx — method (line 26)
  - Arguments: self

## Imports and inheritance

- tournament_storage -> gui.prb_control.storages.local_storage (IMPORTS, line 2)
- tournament_storage.TournamentStorage -> LocalStorage (INHERITS, line 4)

## Function and method calls

- TournamentStorage.__init__ -> super().__init__ (line 8)
- TournamentStorage.__init__ -> super (line 8)
- TournamentStorage.fini -> super().fini (line 12)
- TournamentStorage.fini -> super (line 12)
- TournamentStorage.fini -> self.clear (line 13)
- TournamentStorage.clear -> super().clear (line 16)
- TournamentStorage.clear -> super (line 16)
- TournamentStorage.suspend -> super().suspend (line 20)
- TournamentStorage.suspend -> super (line 20)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._animationIdx [STORE] (line 9)
- super().fini [LOAD] (line 12)
- self.clear [LOAD] (line 13)
- super().clear [LOAD] (line 16)
- self._animationIdx [STORE] (line 17)
- super().suspend [LOAD] (line 20)
- self._animationIdx [STORE] (line 21)
- self._animationIdx [STORE] (line 24)
- self._animationIdx [LOAD] (line 27)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in TournamentStorage.__init__ (line 9)
- ATTRIBUTE_ASSIGNMENT in TournamentStorage.clear (line 17)
- ATTRIBUTE_ASSIGNMENT in TournamentStorage.suspend (line 21)
- ATTRIBUTE_ASSIGNMENT in TournamentStorage.setActiveAnimationIdx (line 24)
- RETURN in TournamentStorage.getActiveAnimationIdx (line 27)

## Name references

- super in TournamentStorage.__init__ (line 8)
- TournamentStorage in TournamentStorage.__init__ (line 8)
- self in TournamentStorage.__init__ (line 8)
- self in TournamentStorage.__init__ (line 9)
- super in TournamentStorage.fini (line 12)
- TournamentStorage in TournamentStorage.fini (line 12)
- self in TournamentStorage.fini (line 12)
- self in TournamentStorage.fini (line 13)
- super in TournamentStorage.clear (line 16)
- TournamentStorage in TournamentStorage.clear (line 16)
- self in TournamentStorage.clear (line 16)
- self in TournamentStorage.clear (line 17)
- super in TournamentStorage.suspend (line 20)
- TournamentStorage in TournamentStorage.suspend (line 20)
- self in TournamentStorage.suspend (line 20)
- self in TournamentStorage.suspend (line 21)
- self in TournamentStorage.setActiveAnimationIdx (line 24)
- animIdx in TournamentStorage.setActiveAnimationIdx (line 24)
- self in TournamentStorage.getActiveAnimationIdx (line 27)
