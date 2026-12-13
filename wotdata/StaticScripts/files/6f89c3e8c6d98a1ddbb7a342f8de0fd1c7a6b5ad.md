# Static script analysis

- Source: scripts/client/fun_random/gui/battle_results/sub_presenters/fun_personal_efficiency.py
- Source type: loose
- Package: 
- SHA-1: 60237528bf6d90c5efec63ab820550bb2da011a3
- Status: **SOURCE_PARSED**
- Module: fun_personal_efficiency

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- FunPersonalEfficiencySubPresenter — class (line 15)
  - Bases: BattleResultsSubPresenter
- FunPersonalEfficiencySubPresenter._PACKER_CLS — assignment (line 16)
- FunPersonalEfficiencySubPresenter.getViewModelType — classmethod (line 18)
  - Arguments: cls
  - Decorators: Name(id='classmethod', ctx=Load())
- FunPersonalEfficiencySubPresenter.packBattleResults — method (line 22)
  - Arguments: self; battleResults
- FunPersonalEfficiencySubPresenter.createToolTipContent — method (line 26)
  - Arguments: self; event; contentID
- FunPersonalEfficiencySubPresenter.createToolTipContent.paramType — assignment (line 28)

## Imports and inheritance

- fun_personal_efficiency -> __future__ (IMPORTS, line 2)
- fun_personal_efficiency -> typing (IMPORTS, line 3)
- fun_personal_efficiency -> frameworks.wulf (IMPORTS, line 4)
- fun_personal_efficiency -> fun_random.gui.battle_results.packers.fun_packers (IMPORTS, line 5)
- fun_personal_efficiency -> fun_random.gui.battle_results.tooltips.total_efficiency_tooltips (IMPORTS, line 6)
- fun_personal_efficiency -> fun_random.gui.impl.lobby.tooltips.fun_random_battle_results_efficiency_tooltip_view (IMPORTS, line 7)
- fun_personal_efficiency -> gui.battle_results.presenters.battle_results_sub_presenter (IMPORTS, line 8)
- fun_personal_efficiency -> gui.impl.gen (IMPORTS, line 9)
- fun_personal_efficiency -> gui.impl.gen.view_models.views.lobby.battle_results.personal_efficiency_model (IMPORTS, line 10)
- fun_personal_efficiency -> frameworks.wulf (IMPORTS, line 12)
- fun_personal_efficiency -> gui.battle_results.stats_ctrl (IMPORTS, line 13)
- fun_personal_efficiency.FunPersonalEfficiencySubPresenter -> BattleResultsSubPresenter (INHERITS, line 15)

## Function and method calls

- FunPersonalEfficiencySubPresenter.packBattleResults -> self.getViewModel().transaction (line 23)
- FunPersonalEfficiencySubPresenter.packBattleResults -> self.getViewModel (line 23)
- FunPersonalEfficiencySubPresenter.packBattleResults -> self._PACKER_CLS.packModel (line 24)
- FunPersonalEfficiencySubPresenter.createToolTipContent -> R.views.lobby.tooltips.BattleResultsStatsTooltipView (line 27)
- FunPersonalEfficiencySubPresenter.createToolTipContent -> event.getArgument (line 28)
- FunPersonalEfficiencySubPresenter.createToolTipContent -> PersonalEfficiencyParamTooltip (line 29)
- FunPersonalEfficiencySubPresenter.createToolTipContent -> super().createToolTipContent (line 30)
- FunPersonalEfficiencySubPresenter.createToolTipContent -> super (line 30)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 11)
- self.getViewModel().transaction [LOAD] (line 23)
- self.getViewModel [LOAD] (line 23)
- self._PACKER_CLS.packModel [LOAD] (line 24)
- self._PACKER_CLS [LOAD] (line 24)
- R.views.lobby.tooltips.BattleResultsStatsTooltipView [LOAD] (line 27)
- R.views.lobby.tooltips [LOAD] (line 27)
- R.views.lobby [LOAD] (line 27)
- R.views [LOAD] (line 27)
- event.getArgument [LOAD] (line 28)
- self.parentView.arenaUniqueID [LOAD] (line 29)
- self.parentView [LOAD] (line 29)
- super().createToolTipContent [LOAD] (line 30)

## Control flow and exception handling

- IF in fun_personal_efficiency (line 11)
- RETURN in FunPersonalEfficiencySubPresenter.getViewModelType (line 20)
- WITH in FunPersonalEfficiencySubPresenter.packBattleResults (line 23)
- IF in FunPersonalEfficiencySubPresenter.createToolTipContent (line 27)
- RETURN in FunPersonalEfficiencySubPresenter.createToolTipContent (line 29)
- RETURN in FunPersonalEfficiencySubPresenter.createToolTipContent (line 30)

## Name references

- typing in fun_personal_efficiency (line 11)
- FunRandomPersonalEfficiency in FunPersonalEfficiencySubPresenter (line 16)
- Array in FunPersonalEfficiencySubPresenter.getViewModelType (line 20)
- PersonalEfficiencyModel in FunPersonalEfficiencySubPresenter.getViewModelType (line 20)
- self in FunPersonalEfficiencySubPresenter.packBattleResults (line 23)
- self in FunPersonalEfficiencySubPresenter.packBattleResults (line 24)
- model in FunPersonalEfficiencySubPresenter.packBattleResults (line 24)
- battleResults in FunPersonalEfficiencySubPresenter.packBattleResults (line 24)
- contentID in FunPersonalEfficiencySubPresenter.createToolTipContent (line 27)
- R in FunPersonalEfficiencySubPresenter.createToolTipContent (line 27)
- event in FunPersonalEfficiencySubPresenter.createToolTipContent (line 28)
- PersonalEfficiencyParamTooltip in FunPersonalEfficiencySubPresenter.createToolTipContent (line 29)
- self in FunPersonalEfficiencySubPresenter.createToolTipContent (line 29)
- paramType in FunPersonalEfficiencySubPresenter.createToolTipContent (line 29)
- FunEfficiencyTooltipsPacker in FunPersonalEfficiencySubPresenter.createToolTipContent (line 29)
- super in FunPersonalEfficiencySubPresenter.createToolTipContent (line 30)
- FunPersonalEfficiencySubPresenter in FunPersonalEfficiencySubPresenter.createToolTipContent (line 30)
- self in FunPersonalEfficiencySubPresenter.createToolTipContent (line 30)
- event in FunPersonalEfficiencySubPresenter.createToolTipContent (line 30)
- contentID in FunPersonalEfficiencySubPresenter.createToolTipContent (line 30)
