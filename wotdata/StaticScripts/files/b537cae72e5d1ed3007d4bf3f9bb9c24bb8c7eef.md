# Static script analysis

- Source: scripts/client/battle_royale/gui/prb_control/__init__.py
- Source type: loose
- Package: 
- SHA-1: 253cf9138c83800780d6a4312a1e9cb8079b43e8
- Status: **SOURCE_PARSED**
- Module: __init__

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- battleButtonTournamentReady — function (line 20)
  - Arguments: prbEntity; ctrl
  - Defaults: Name(id='None', ctx=Load())
  - Decorators: Call(func=Attribute(value=Name(id='dependency', ctx=Load()), attr='replace_none_kwargs', ctx=Load()), args=[], keywords=[keyword(arg='ctrl', value=Name(id='IBattleRoyaleTournamentController', ctx=Load()))], starargs=None, kwargs=None)
- registerBRPrebattles — function (line 25)

## Imports and inheritance

- __init__ -> __future__ (IMPORTS, line 2)
- __init__ -> battle_royale.gui.impl.lobby.views.event_banner (IMPORTS, line 3)
- __init__ -> battle_royale.gui.impl.lobby.views.mode_selector.items.battle_royale_mode_selector_item (IMPORTS, line 4)
- __init__ -> battle_royale.gui.impl.lobby.views.st_patrick_banner (IMPORTS, line 5)
- __init__ -> battle_royale.gui.prb_control.entities.regular.pre_queue (IMPORTS, line 6)
- __init__ -> battle_royale.gui.prb_control.entities.regular.squad.entity (IMPORTS, line 7)
- __init__ -> battle_royale.gui.prb_control.entities.tournament.legacy.entity (IMPORTS, line 8)
- __init__ -> battle_royale.gui.prb_control.entities.tournament.pre_queue (IMPORTS, line 9)
- __init__ -> battle_royale.gui.prb_control.storages.battle_royale_storage (IMPORTS, line 10)
- __init__ -> constants (IMPORTS, line 11)
- __init__ -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers (IMPORTS, line 12)
- __init__ -> gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container (IMPORTS, line 13)
- __init__ -> gui.prb_control.settings (IMPORTS, line 14)
- __init__ -> gui.prb_control.storages (IMPORTS, line 15)
- __init__ -> gui.shared.system_factory (IMPORTS, line 16)
- __init__ -> helpers (IMPORTS, line 17)
- __init__ -> skeletons.gui.game_control (IMPORTS, line 18)

## Function and method calls

- battleButtonTournamentReady -> ctrl.isSelected (line 22)
- battleButtonTournamentReady -> prbEntity.isInQueue (line 22)
- registerBRPrebattles -> registerQueueEntity (line 26)
- registerBRPrebattles -> registerQueueEntity (line 27)
- registerBRPrebattles -> registerBattleButtonManualControl (line 28)
- registerBRPrebattles -> registerEntryPoint (line 29)
- registerBRPrebattles -> registerEntryPoint (line 30)
- registerBRPrebattles -> registerUnitEntryPoint (line 31)
- registerBRPrebattles -> registerUnitEntryPointByType (line 32)
- registerBRPrebattles -> registerUnitEntity (line 33)
- registerBRPrebattles -> registerLegacyEntryPointByType (line 34)
- registerBRPrebattles -> registerPrbStorage (line 35)
- registerBRPrebattles -> makeQueueName (line 35)
- registerBRPrebattles -> BattleRoyaleStorage (line 35)
- registerBRPrebattles -> registerCustomizationHangarDecorator (line 36)
- registerBRPrebattles -> registerModeSelectorItem (line 37)
- registerBRPrebattles -> registerBannerEntryPointValidator (line 38)
- registerBRPrebattles -> EventBannersContainer().registerEventBanner (line 39)
- registerBRPrebattles -> EventBannersContainer (line 39)
- registerBRPrebattles -> registerBannerEntryPointValidator (line 40)
- registerBRPrebattles -> EventBannersContainer().registerEventBanner (line 41)
- registerBRPrebattles -> EventBannersContainer (line 41)

## Attribute access

- ctrl.isSelected [LOAD] (line 22)
- prbEntity.isInQueue [LOAD] (line 22)
- QUEUE_TYPE.BATTLE_ROYALE [LOAD] (line 26)
- br_entity.BattleRoyaleEntity [LOAD] (line 26)
- QUEUE_TYPE.BATTLE_ROYALE_TOURNAMENT [LOAD] (line 27)
- br_tournament.BattleRoyaleTournamentEntity [LOAD] (line 27)
- QUEUE_TYPE.BATTLE_ROYALE_TOURNAMENT [LOAD] (line 28)
- PREBATTLE_ACTION_NAME.BATTLE_ROYALE [LOAD] (line 29)
- br_entity.BattleRoyaleEntryPoint [LOAD] (line 29)
- PREBATTLE_ACTION_NAME.BATTLE_ROYALE_TOURNAMENT [LOAD] (line 30)
- br_tournament.BattleRoyaleTournamentEntryPoint [LOAD] (line 30)
- PREBATTLE_ACTION_NAME.BATTLE_ROYALE_SQUAD [LOAD] (line 31)
- PREBATTLE_TYPE.BATTLE_ROYALE [LOAD] (line 32)
- PREBATTLE_TYPE.BATTLE_ROYALE [LOAD] (line 33)
- PREBATTLE_TYPE.BATTLE_ROYALE_TOURNAMENT [LOAD] (line 34)
- QUEUE_TYPE.BATTLE_ROYALE [LOAD] (line 35)
- PREBATTLE_ACTION_NAME.BATTLE_ROYALE [LOAD] (line 37)
- BattleRoyaleEventBanner.NAME [LOAD] (line 38)
- EventBannersContainer().registerEventBanner [LOAD] (line 39)
- StPatrickEventBanner.NAME [LOAD] (line 40)
- EventBannersContainer().registerEventBanner [LOAD] (line 41)

## Control flow and exception handling

- RETURN in battleButtonTournamentReady (line 22)

## Name references

- ctrl in battleButtonTournamentReady (line 22)
- prbEntity in battleButtonTournamentReady (line 22)
- registerQueueEntity in registerBRPrebattles (line 26)
- QUEUE_TYPE in registerBRPrebattles (line 26)
- br_entity in registerBRPrebattles (line 26)
- registerQueueEntity in registerBRPrebattles (line 27)
- QUEUE_TYPE in registerBRPrebattles (line 27)
- br_tournament in registerBRPrebattles (line 27)
- registerBattleButtonManualControl in registerBRPrebattles (line 28)
- QUEUE_TYPE in registerBRPrebattles (line 28)
- battleButtonTournamentReady in registerBRPrebattles (line 28)
- registerEntryPoint in registerBRPrebattles (line 29)
- PREBATTLE_ACTION_NAME in registerBRPrebattles (line 29)
- br_entity in registerBRPrebattles (line 29)
- registerEntryPoint in registerBRPrebattles (line 30)
- PREBATTLE_ACTION_NAME in registerBRPrebattles (line 30)
- br_tournament in registerBRPrebattles (line 30)
- registerUnitEntryPoint in registerBRPrebattles (line 31)
- PREBATTLE_ACTION_NAME in registerBRPrebattles (line 31)
- BattleRoyaleSquadEntryPoint in registerBRPrebattles (line 31)
- registerUnitEntryPointByType in registerBRPrebattles (line 32)
- PREBATTLE_TYPE in registerBRPrebattles (line 32)
- BattleRoyaleSquadEntryPoint in registerBRPrebattles (line 32)
- registerUnitEntity in registerBRPrebattles (line 33)
- PREBATTLE_TYPE in registerBRPrebattles (line 33)
- BattleRoyaleSquadEntity in registerBRPrebattles (line 33)
- registerLegacyEntryPointByType in registerBRPrebattles (line 34)
- PREBATTLE_TYPE in registerBRPrebattles (line 34)
- BattleRoyaleTournamentEntryPoint in registerBRPrebattles (line 34)
- registerPrbStorage in registerBRPrebattles (line 35)
- makeQueueName in registerBRPrebattles (line 35)
- QUEUE_TYPE in registerBRPrebattles (line 35)
- BattleRoyaleStorage in registerBRPrebattles (line 35)
- registerCustomizationHangarDecorator in registerBRPrebattles (line 36)
- currentHangarIsBattleRoyale in registerBRPrebattles (line 36)
- registerModeSelectorItem in registerBRPrebattles (line 37)
- PREBATTLE_ACTION_NAME in registerBRPrebattles (line 37)
- BattleRoyaleModeSelectorItem in registerBRPrebattles (line 37)
- registerBannerEntryPointValidator in registerBRPrebattles (line 38)
- BattleRoyaleEventBanner in registerBRPrebattles (line 38)
- isBattleRoyaleEntryPointAvailable in registerBRPrebattles (line 38)
- EventBannersContainer in registerBRPrebattles (line 39)
- BattleRoyaleEventBanner in registerBRPrebattles (line 39)
- registerBannerEntryPointValidator in registerBRPrebattles (line 40)
- StPatrickEventBanner in registerBRPrebattles (line 40)
- isStPatrickEntryPointAvailable in registerBRPrebattles (line 40)
- EventBannersContainer in registerBRPrebattles (line 41)
- StPatrickEventBanner in registerBRPrebattles (line 41)
