# Static script analysis

- Source: scripts/client/battle_royale/gui/Scaleform/daapi/view/battle/shared/br_ingame_menu.pyc
- Source type: loose
- Package: 
- SHA-1: b29be1daf9326972a95845d98c2a22a7225f975e
- Status: **BYTECODE_DECOMPILED**
- Module: br_ingame_menu

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- showBattleRoyaleLeaverAliveWindow — function (line 10)
  - Decorators: Name(id='wg_async', ctx=Load())
- showBattleRoyaleLeaverAliveWindow.wrapper — assignment (line 15)
- showBattleRoyaleLeaverAliveWindow.result — assignment (line 16)
- BRIngameMenu — class (line 20)
  - Bases: IngameMenu
- BRIngameMenu._showLeaverAliveWindow — staticmethod (line 22)
  - Arguments: isPlayerIGR
  - Decorators: Name(id='staticmethod', ctx=Load())
- BRIngameMenu._getExitResult — method (line 26)
  - Arguments: self
- BRIngameMenu._getExitResult.arenaDP — assignment (line 27)
- BRIngameMenu._getExitResult.vInfo — assignment (line 28)
- BRIngameMenu._getExitResult.vehicle — assignment (line 29)
- BRIngameMenu._getExitResult.vehicleBRRespawnComponent — assignment (line 30)
- BRIngameMenu._getExitResult.isRespawning — assignment (line 31)
- BRIngameMenu._getExitResult.isAlive — assignment (line 32)

## Imports and inheritance

- br_ingame_menu -> __future__ (IMPORTS, line 2)
- br_ingame_menu -> BigWorld (IMPORTS, line 3)
- br_ingame_menu -> BWUtil (IMPORTS, line 4)
- br_ingame_menu -> gui.battle_control (IMPORTS, line 5)
- br_ingame_menu -> gui.battle_control.battle_session (IMPORTS, line 6)
- br_ingame_menu -> wg_async (IMPORTS, line 7)
- br_ingame_menu -> gui.Scaleform.daapi.view.battle.shared.ingame_menu (IMPORTS, line 8)
- br_ingame_menu -> gui.impl.dialogs (IMPORTS, line 12)
- br_ingame_menu -> gui.impl.lobby.dialogs.full_screen_dialog_view (IMPORTS, line 13)
- br_ingame_menu -> battle_royale.gui.impl.battle.views.leave_battle_view (IMPORTS, line 14)
- br_ingame_menu.BRIngameMenu -> IngameMenu (INHERITS, line 20)

## Function and method calls

- showBattleRoyaleLeaverAliveWindow -> FullScreenDialogWindowWrapper (line 15)
- showBattleRoyaleLeaverAliveWindow -> LeaveBattleView (line 15)
- showBattleRoyaleLeaverAliveWindow -> dialogs.showSimple (line 16)
- showBattleRoyaleLeaverAliveWindow -> AsyncReturn (line 17)
- BRIngameMenu._showLeaverAliveWindow -> showBattleRoyaleLeaverAliveWindow (line 24)
- BRIngameMenu._getExitResult -> self.sessionProvider.getArenaDP (line 27)
- BRIngameMenu._getExitResult -> arenaDP.getVehicleInfo (line 28)
- BRIngameMenu._getExitResult -> BigWorld.entities.get (line 29)
- BRIngameMenu._getExitResult -> avatar_getter.getPlayerVehicleID (line 29)
- BRIngameMenu._getExitResult -> vehicle.dynamicComponents.get (line 30)
- BRIngameMenu._getExitResult -> avatar_getter.isVehicleAlive (line 32)
- BRIngameMenu._getExitResult -> BattleExitResult (line 33)

## Attribute access

- dialogs.showSimple [LOAD] (line 16)
- self.sessionProvider.getArenaDP [LOAD] (line 27)
- self.sessionProvider [LOAD] (line 27)
- arenaDP.getVehicleInfo [LOAD] (line 28)
- BigWorld.entities.get [LOAD] (line 29)
- BigWorld.entities [LOAD] (line 29)
- avatar_getter.getPlayerVehicleID [LOAD] (line 29)
- vehicle.dynamicComponents.get [LOAD] (line 30)
- vehicle.dynamicComponents [LOAD] (line 30)
- avatar_getter.isVehicleAlive [LOAD] (line 32)
- vInfo.player [LOAD] (line 33)

## Control flow and exception handling

- YIELD in showBattleRoyaleLeaverAliveWindow (line 16)
- RAISE in showBattleRoyaleLeaverAliveWindow (line 17)
- RETURN in BRIngameMenu._showLeaverAliveWindow (line 24)
- RETURN in BRIngameMenu._getExitResult (line 33)

## Name references

- FullScreenDialogWindowWrapper in showBattleRoyaleLeaverAliveWindow (line 15)
- LeaveBattleView in showBattleRoyaleLeaverAliveWindow (line 15)
- False in showBattleRoyaleLeaverAliveWindow (line 15)
- dialogs in showBattleRoyaleLeaverAliveWindow (line 16)
- wrapper in showBattleRoyaleLeaverAliveWindow (line 16)
- AsyncReturn in showBattleRoyaleLeaverAliveWindow (line 17)
- result in showBattleRoyaleLeaverAliveWindow (line 17)
- showBattleRoyaleLeaverAliveWindow in BRIngameMenu._showLeaverAliveWindow (line 24)
- self in BRIngameMenu._getExitResult (line 27)
- arenaDP in BRIngameMenu._getExitResult (line 28)
- BigWorld in BRIngameMenu._getExitResult (line 29)
- avatar_getter in BRIngameMenu._getExitResult (line 29)
- vehicle in BRIngameMenu._getExitResult (line 30)
- vehicleBRRespawnComponent in BRIngameMenu._getExitResult (line 31)
- None in BRIngameMenu._getExitResult (line 31)
- avatar_getter in BRIngameMenu._getExitResult (line 32)
- BattleExitResult in BRIngameMenu._getExitResult (line 33)
- isAlive in BRIngameMenu._getExitResult (line 33)
- isRespawning in BRIngameMenu._getExitResult (line 33)
- vInfo in BRIngameMenu._getExitResult (line 33)
