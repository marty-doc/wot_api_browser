# Static script analysis

- Source: scripts/client/battle_royale/gui/hangar_preset/battle_royale_dynamic_gui_provider.pyc
- Source type: loose
- Package: 
- SHA-1: 3939921474230e0a3f680c485a1974176adeedc1
- Status: **BYTECODE_DECOMPILED**
- Module: battle_royale_dynamic_gui_provider

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- BattleRoyaleHangarDynamicGuiProvider — class (line 9)
  - Bases: DefaultHangarDynamicGuiProvider
- BattleRoyaleHangarDynamicGuiProvider.__slots__ — assignment (line 10)
- BattleRoyaleHangarDynamicGuiProvider._QUEUE_TYPE — assignment (line 11)
- BattleRoyaleHangarDynamicGuiProvider._BONUS_TYPES — assignment (line 12)
- BattleRoyaleHangarDynamicGuiProvider._LOBBY_HEADER_HELPER — assignment (line 13)
- BattleRoyaleHangarDynamicGuiProvider._platoonCtrl — assignment (line 14)
- BattleRoyaleHangarDynamicGuiProvider.getSuggestedBonusType — method (line 16)
  - Arguments: self

## Imports and inheritance

- battle_royale_dynamic_gui_provider -> __future__ (IMPORTS, line 2)
- battle_royale_dynamic_gui_provider -> constants (IMPORTS, line 3)
- battle_royale_dynamic_gui_provider -> gui.hangar_presets.providers (IMPORTS, line 4)
- battle_royale_dynamic_gui_provider -> helpers (IMPORTS, line 5)
- battle_royale_dynamic_gui_provider -> skeletons.gui.game_control (IMPORTS, line 6)
- battle_royale_dynamic_gui_provider -> battle_royale.gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers (IMPORTS, line 7)
- battle_royale_dynamic_gui_provider.BattleRoyaleHangarDynamicGuiProvider -> DefaultHangarDynamicGuiProvider (INHERITS, line 9)

## Function and method calls

- BattleRoyaleHangarDynamicGuiProvider -> dependency.descriptor (line 14)
- BattleRoyaleHangarDynamicGuiProvider.getSuggestedBonusType -> self._platoonCtrl.isInPlatoon (line 17)

## Attribute access

- QUEUE_TYPE.BATTLE_ROYALE [LOAD] (line 11)
- ARENA_BONUS_TYPE.BATTLE_ROYALE_SOLO [LOAD] (line 12)
- ARENA_BONUS_TYPE.BATTLE_ROYALE_SQUAD [LOAD] (line 12)
- dependency.descriptor [LOAD] (line 14)
- self._platoonCtrl.isInPlatoon [LOAD] (line 17)
- self._platoonCtrl [LOAD] (line 17)
- ARENA_BONUS_TYPE.BATTLE_ROYALE_SQUAD [LOAD] (line 18)
- ARENA_BONUS_TYPE.BATTLE_ROYALE_SOLO [LOAD] (line 19)

## Control flow and exception handling

- IF in BattleRoyaleHangarDynamicGuiProvider.getSuggestedBonusType (line 17)
- RETURN in BattleRoyaleHangarDynamicGuiProvider.getSuggestedBonusType (line 18)
- RETURN in BattleRoyaleHangarDynamicGuiProvider.getSuggestedBonusType (line 19)

## Name references

- QUEUE_TYPE in BattleRoyaleHangarDynamicGuiProvider (line 11)
- ARENA_BONUS_TYPE in BattleRoyaleHangarDynamicGuiProvider (line 12)
- ARENA_BONUS_TYPE in BattleRoyaleHangarDynamicGuiProvider (line 12)
- BattleRoyaleLobbyHeaderHelper in BattleRoyaleHangarDynamicGuiProvider (line 13)
- dependency in BattleRoyaleHangarDynamicGuiProvider (line 14)
- IPlatoonController in BattleRoyaleHangarDynamicGuiProvider (line 14)
- self in BattleRoyaleHangarDynamicGuiProvider.getSuggestedBonusType (line 17)
- ARENA_BONUS_TYPE in BattleRoyaleHangarDynamicGuiProvider.getSuggestedBonusType (line 18)
- ARENA_BONUS_TYPE in BattleRoyaleHangarDynamicGuiProvider.getSuggestedBonusType (line 19)
