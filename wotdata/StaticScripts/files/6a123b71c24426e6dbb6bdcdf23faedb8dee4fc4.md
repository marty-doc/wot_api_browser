# Static script analysis

- Source: scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/tooltips/battle_royale_calendar_extended_tooltip.pyc
- Source type: loose
- Package: 
- SHA-1: c78e36aefa21dbcfc48aea429334addc27af5e3c
- Status: **BYTECODE_DECOMPILED**
- Module: battle_royale_calendar_extended_tooltip

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- BattleRoyaleCalendarExtendedTooltip — class (line 14)
  - Bases: BlocksTooltipData
- BattleRoyaleCalendarExtendedTooltip.__TOOLTIP_MIN_WIDTH — assignment (line 15)
- BattleRoyaleCalendarExtendedTooltip.__connectionMgr — assignment (line 16)
- BattleRoyaleCalendarExtendedTooltip._battleController — assignment (line 17)
- BattleRoyaleCalendarExtendedTooltip.__init__ — method (line 19)
  - Arguments: self; context
- BattleRoyaleCalendarExtendedTooltip._packBlocks — method (line 25)
  - Arguments: self
- BattleRoyaleCalendarExtendedTooltip._packBlocks.items — assignment (line 26)
- BattleRoyaleCalendarExtendedTooltip._packBlocks.blocks — assignment (line 27)
- BattleRoyaleCalendarExtendedTooltip.__packTimeLeftBlock — method (line 34)
  - Arguments: self
- BattleRoyaleCalendarExtendedTooltip.__packTimeLeftBlock.endDate — assignment (line 35)
- BattleRoyaleCalendarExtendedTooltip.__packTimeTableBlock — method (line 38)
  - Arguments: self
- BattleRoyaleCalendarExtendedTooltip.__packTimeTableBlock.primeTime — assignment (line 39)
- BattleRoyaleCalendarExtendedTooltip.__packTimeTableBlock.currentCycleEnd — assignment (line 40)
- BattleRoyaleCalendarExtendedTooltip.__getTillEndBlock — method (line 43)
  - Arguments: self; timeLeft
- BattleRoyaleCalendarExtendedTooltip.__getTillEndBlock.res — assignment (line 44)

## Imports and inheritance

- battle_royale_calendar_extended_tooltip -> __future__ (IMPORTS, line 2)
- battle_royale_calendar_extended_tooltip -> gui.impl (IMPORTS, line 3)
- battle_royale_calendar_extended_tooltip -> gui.impl.gen (IMPORTS, line 4)
- battle_royale_calendar_extended_tooltip -> gui.shared.formatters (IMPORTS, line 5)
- battle_royale_calendar_extended_tooltip -> gui.shared.tooltips (IMPORTS, line 6)
- battle_royale_calendar_extended_tooltip -> helpers (IMPORTS, line 7)
- battle_royale_calendar_extended_tooltip -> skeletons.connection_mgr (IMPORTS, line 8)
- battle_royale_calendar_extended_tooltip -> gui.shared.tooltips.common (IMPORTS, line 9)
- battle_royale_calendar_extended_tooltip -> gui.shared.tooltips.periodic.prime_helpers (IMPORTS, line 10)
- battle_royale_calendar_extended_tooltip -> skeletons.gui.game_control (IMPORTS, line 11)
- battle_royale_calendar_extended_tooltip -> gui.shared.tooltips (IMPORTS, line 12)
- battle_royale_calendar_extended_tooltip.BattleRoyaleCalendarExtendedTooltip -> BlocksTooltipData (INHERITS, line 14)

## Function and method calls

- BattleRoyaleCalendarExtendedTooltip -> dependency.descriptor (line 16)
- BattleRoyaleCalendarExtendedTooltip -> dependency.descriptor (line 17)
- BattleRoyaleCalendarExtendedTooltip.__init__ -> super().__init__ (line 20)
- BattleRoyaleCalendarExtendedTooltip.__init__ -> super (line 20)
- BattleRoyaleCalendarExtendedTooltip.__init__ -> self._setWidth (line 21)
- BattleRoyaleCalendarExtendedTooltip.__init__ -> self._setContentMargin (line 22)
- BattleRoyaleCalendarExtendedTooltip.__init__ -> self._setMargins (line 23)
- BattleRoyaleCalendarExtendedTooltip._packBlocks -> self._battleController.getCurrentCycleInfo (line 28)
- BattleRoyaleCalendarExtendedTooltip._packBlocks -> blocks.append (line 29)
- BattleRoyaleCalendarExtendedTooltip._packBlocks -> self.__packTimeLeftBlock (line 29)
- BattleRoyaleCalendarExtendedTooltip._packBlocks -> blocks.append (line 30)
- BattleRoyaleCalendarExtendedTooltip._packBlocks -> self.__packTimeTableBlock (line 30)
- BattleRoyaleCalendarExtendedTooltip._packBlocks -> items.append (line 31)
- BattleRoyaleCalendarExtendedTooltip._packBlocks -> formatters.packBuildUpBlockData (line 31)
- BattleRoyaleCalendarExtendedTooltip.__packTimeLeftBlock -> self._battleController.getCurrentSeason().getCycleEndDate (line 35)
- BattleRoyaleCalendarExtendedTooltip.__packTimeLeftBlock -> self._battleController.getCurrentSeason (line 35)
- BattleRoyaleCalendarExtendedTooltip.__packTimeLeftBlock -> self.__getTillEndBlock (line 36)
- BattleRoyaleCalendarExtendedTooltip.__packTimeLeftBlock -> time_utils.getTimeDeltaFromNow (line 36)
- BattleRoyaleCalendarExtendedTooltip.__packTimeLeftBlock -> time_utils.makeLocalServerTime (line 36)
- BattleRoyaleCalendarExtendedTooltip.__packTimeTableBlock -> self._battleController.getPrimeTimes().get (line 39)
- BattleRoyaleCalendarExtendedTooltip.__packTimeTableBlock -> self._battleController.getPrimeTimes (line 39)
- BattleRoyaleCalendarExtendedTooltip.__packTimeTableBlock -> self._battleController.getCurrentSeason().getCycleEndDate (line 40)
- BattleRoyaleCalendarExtendedTooltip.__packTimeTableBlock -> self._battleController.getCurrentSeason (line 40)
- BattleRoyaleCalendarExtendedTooltip.__packTimeTableBlock -> formatters.packBuildUpBlockData (line 41)
- BattleRoyaleCalendarExtendedTooltip.__packTimeTableBlock -> getPrimeTableBlocks (line 41)
- BattleRoyaleCalendarExtendedTooltip.__getTillEndBlock -> join (line 44)
- BattleRoyaleCalendarExtendedTooltip.__getTillEndBlock -> text_styles.main (line 44)
- BattleRoyaleCalendarExtendedTooltip.__getTillEndBlock -> backport.text (line 44)
- BattleRoyaleCalendarExtendedTooltip.__getTillEndBlock -> R.strings.ranked_battles.selectorTooltip.tillEnd (line 44)
- BattleRoyaleCalendarExtendedTooltip.__getTillEndBlock -> text_styles.stats (line 44)
- BattleRoyaleCalendarExtendedTooltip.__getTillEndBlock -> backport.getTillTimeStringByRClass (line 44)
- BattleRoyaleCalendarExtendedTooltip.__getTillEndBlock -> formatters.packTextBlockData (line 45)

## Attribute access

- dependency.descriptor [LOAD] (line 16)
- dependency.descriptor [LOAD] (line 17)
- super().__init__ [LOAD] (line 20)
- TOOLTIP_TYPE.BATTLE_ROYALE_SELECTOR_CALENDAR_INFO [LOAD] (line 20)
- self._setWidth [LOAD] (line 21)
- self.__TOOLTIP_MIN_WIDTH [LOAD] (line 21)
- self._setContentMargin [LOAD] (line 22)
- self._setMargins [LOAD] (line 23)
- self._battleController.getCurrentCycleInfo [LOAD] (line 28)
- self._battleController [LOAD] (line 28)
- blocks.append [LOAD] (line 29)
- self.__packTimeLeftBlock [LOAD] (line 29)
- blocks.append [LOAD] (line 30)
- self.__packTimeTableBlock [LOAD] (line 30)
- items.append [LOAD] (line 31)
- formatters.packBuildUpBlockData [LOAD] (line 31)
- self._battleController.getCurrentSeason().getCycleEndDate [LOAD] (line 35)
- self._battleController.getCurrentSeason [LOAD] (line 35)
- self._battleController [LOAD] (line 35)
- self.__getTillEndBlock [LOAD] (line 36)
- time_utils.getTimeDeltaFromNow [LOAD] (line 36)
- time_utils.makeLocalServerTime [LOAD] (line 36)
- self._battleController.getPrimeTimes().get [LOAD] (line 39)
- self._battleController.getPrimeTimes [LOAD] (line 39)
- self._battleController [LOAD] (line 39)
- self.__connectionMgr.peripheryID [LOAD] (line 39)
- self.__connectionMgr [LOAD] (line 39)
- self._battleController.getCurrentSeason().getCycleEndDate [LOAD] (line 40)
- self._battleController.getCurrentSeason [LOAD] (line 40)
- self._battleController [LOAD] (line 40)
- formatters.packBuildUpBlockData [LOAD] (line 41)
- R.strings.ranked_battles.selectorTooltip [LOAD] (line 41)
- R.strings.ranked_battles [LOAD] (line 41)
- R.strings [LOAD] (line 41)
- self.__TOOLTIP_MIN_WIDTH [LOAD] (line 41)
- join [LOAD] (line 44)
- text_styles.main [LOAD] (line 44)
- backport.text [LOAD] (line 44)
- R.strings.ranked_battles.selectorTooltip.tillEnd [LOAD] (line 44)
- R.strings.ranked_battles.selectorTooltip [LOAD] (line 44)
- R.strings.ranked_battles [LOAD] (line 44)
- R.strings [LOAD] (line 44)
- text_styles.stats [LOAD] (line 44)
- backport.getTillTimeStringByRClass [LOAD] (line 44)
- R.strings.menu.headerButtons.battle.types.ranked.availability [LOAD] (line 44)
- R.strings.menu.headerButtons.battle.types.ranked [LOAD] (line 44)
- R.strings.menu.headerButtons.battle.types [LOAD] (line 44)
- R.strings.menu.headerButtons.battle [LOAD] (line 44)
- R.strings.menu.headerButtons [LOAD] (line 44)
- R.strings.menu [LOAD] (line 44)
- R.strings [LOAD] (line 44)
- formatters.packTextBlockData [LOAD] (line 45)
- self.__TOOLTIP_MIN_WIDTH [LOAD] (line 45)

## Control flow and exception handling

- IF in BattleRoyaleCalendarExtendedTooltip._packBlocks (line 28)
- RETURN in BattleRoyaleCalendarExtendedTooltip._packBlocks (line 32)
- RETURN in BattleRoyaleCalendarExtendedTooltip.__packTimeLeftBlock (line 36)
- RETURN in BattleRoyaleCalendarExtendedTooltip.__packTimeTableBlock (line 41)
- RETURN in BattleRoyaleCalendarExtendedTooltip.__getTillEndBlock (line 45)

## Name references

- dependency in BattleRoyaleCalendarExtendedTooltip (line 16)
- IConnectionManager in BattleRoyaleCalendarExtendedTooltip (line 16)
- dependency in BattleRoyaleCalendarExtendedTooltip (line 17)
- IBattleRoyaleController in BattleRoyaleCalendarExtendedTooltip (line 17)
- super in BattleRoyaleCalendarExtendedTooltip.__init__ (line 20)
- BattleRoyaleCalendarExtendedTooltip in BattleRoyaleCalendarExtendedTooltip.__init__ (line 20)
- self in BattleRoyaleCalendarExtendedTooltip.__init__ (line 20)
- context in BattleRoyaleCalendarExtendedTooltip.__init__ (line 20)
- TOOLTIP_TYPE in BattleRoyaleCalendarExtendedTooltip.__init__ (line 20)
- self in BattleRoyaleCalendarExtendedTooltip.__init__ (line 21)
- self in BattleRoyaleCalendarExtendedTooltip.__init__ (line 21)
- self in BattleRoyaleCalendarExtendedTooltip.__init__ (line 22)
- self in BattleRoyaleCalendarExtendedTooltip.__init__ (line 23)
- self in BattleRoyaleCalendarExtendedTooltip._packBlocks (line 28)
- blocks in BattleRoyaleCalendarExtendedTooltip._packBlocks (line 29)
- self in BattleRoyaleCalendarExtendedTooltip._packBlocks (line 29)
- blocks in BattleRoyaleCalendarExtendedTooltip._packBlocks (line 30)
- self in BattleRoyaleCalendarExtendedTooltip._packBlocks (line 30)
- items in BattleRoyaleCalendarExtendedTooltip._packBlocks (line 31)
- formatters in BattleRoyaleCalendarExtendedTooltip._packBlocks (line 31)
- blocks in BattleRoyaleCalendarExtendedTooltip._packBlocks (line 31)
- items in BattleRoyaleCalendarExtendedTooltip._packBlocks (line 32)
- self in BattleRoyaleCalendarExtendedTooltip.__packTimeLeftBlock (line 35)
- self in BattleRoyaleCalendarExtendedTooltip.__packTimeLeftBlock (line 36)
- time_utils in BattleRoyaleCalendarExtendedTooltip.__packTimeLeftBlock (line 36)
- time_utils in BattleRoyaleCalendarExtendedTooltip.__packTimeLeftBlock (line 36)
- endDate in BattleRoyaleCalendarExtendedTooltip.__packTimeLeftBlock (line 36)
- self in BattleRoyaleCalendarExtendedTooltip.__packTimeTableBlock (line 39)
- self in BattleRoyaleCalendarExtendedTooltip.__packTimeTableBlock (line 39)
- self in BattleRoyaleCalendarExtendedTooltip.__packTimeTableBlock (line 40)
- formatters in BattleRoyaleCalendarExtendedTooltip.__packTimeTableBlock (line 41)
- getPrimeTableBlocks in BattleRoyaleCalendarExtendedTooltip.__packTimeTableBlock (line 41)
- primeTime in BattleRoyaleCalendarExtendedTooltip.__packTimeTableBlock (line 41)
- currentCycleEnd in BattleRoyaleCalendarExtendedTooltip.__packTimeTableBlock (line 41)
- R in BattleRoyaleCalendarExtendedTooltip.__packTimeTableBlock (line 41)
- self in BattleRoyaleCalendarExtendedTooltip.__packTimeTableBlock (line 41)
- text_styles in BattleRoyaleCalendarExtendedTooltip.__getTillEndBlock (line 44)
- backport in BattleRoyaleCalendarExtendedTooltip.__getTillEndBlock (line 44)
- R in BattleRoyaleCalendarExtendedTooltip.__getTillEndBlock (line 44)
- text_styles in BattleRoyaleCalendarExtendedTooltip.__getTillEndBlock (line 44)
- backport in BattleRoyaleCalendarExtendedTooltip.__getTillEndBlock (line 44)
- timeLeft in BattleRoyaleCalendarExtendedTooltip.__getTillEndBlock (line 44)
- R in BattleRoyaleCalendarExtendedTooltip.__getTillEndBlock (line 44)
- formatters in BattleRoyaleCalendarExtendedTooltip.__getTillEndBlock (line 45)
- res in BattleRoyaleCalendarExtendedTooltip.__getTillEndBlock (line 45)
- self in BattleRoyaleCalendarExtendedTooltip.__getTillEndBlock (line 45)
