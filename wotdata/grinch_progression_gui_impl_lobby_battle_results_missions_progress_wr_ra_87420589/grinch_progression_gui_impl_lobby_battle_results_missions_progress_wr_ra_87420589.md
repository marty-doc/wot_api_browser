# grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress runtime API

- Module: grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:54Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BATTLE_PROGRESS_CATEGORY", 
    "CommonBattleQuestsProgressPresenter", 
    "GP_BATTLE_PROGRESS_CATEGORY", 
    "ProgressPresenterEntry", 
    "R", 
    "WrRandomQuestsProgressPresenter", 
    "_PLUGIN_PATH", 
    "absolute_import", 
    "commonBattleQuestsProgressFilter", 
    "commonQuestsWithoutWrProgressFilter", 
    "isSpecialQuestQuest", 
    "registerProgressionPresenter", 
    "registerWrRandomQuestsProgressPresenter", 
    "typing", 
    "wrRandomQuestsProgressFilter"
  ]
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.BATTLE_PROGRESS_CATEGORY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BATTLE_MATTERS", 
    "BATTLE_PASS", 
    "CHALLENGES_MISSIONS", 
    "COMMON_QUESTS", 
    "COMP7_CUSTOMISATION_QUESTS", 
    "COMP7_WEEKLY_QUESTS", 
    "DAILY_QUESTS", 
    "HO_CHALLENGE", 
    "PERSONAL_MISSONS_3", 
    "PRESTIGE", 
    "RESEARCH_NEW_MODULES_AND_VEHICLES", 
    "WEEKLY_QUESTS", 
    "WR_RANDOM_QUESTS"
  ], 
  "bases": []
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_CommonBattleQuestsProgressPresenter__createModel", 
    "_CommonBattleQuestsProgressPresenter__eventsCache", 
    "_CommonBattleQuestsProgressPresenter__getTooltipData", 
    "_CommonBattleQuestsProgressPresenter__onEventsUpdate", 
    "_CommonBattleQuestsProgressPresenter__onNavigate", 
    "_CommonBattleQuestsProgressPresenter__setQuestNavigationStatus", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_updateModel", 
    "_updateProgress", 
    "createToolTip", 
    "createToolTipContent", 
    "getPathToResource", 
    "getViewAlias", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter"
  ]
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__createModel

- Kind: method
- Signature: (self, event, pCur, pPrev, isCompleted, questTokensConvertion, questTokensCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter"
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter"
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__onEventsUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter"
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__onNavigate

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter"
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__setQuestNavigationStatus

- Kind: method
- Signature: (self, quest, questModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter"
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter"
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter"
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter"
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter._updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter"
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter._updateProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter"
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter"
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter"
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter"
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter"
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter"
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.GP_BATTLE_PROGRESS_CATEGORY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "WR_RANDOM_QUESTS", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.BATTLE_PROGRESS_CATEGORY", 
    "constants_utils.ConstInjector"
  ]
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.ProgressPresenterEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ProgressPresenterEntry(progressFilter, presenter)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "presenter", 
    "progressFilter"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.ProgressPresenterEntry._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.ProgressPresenterEntry"
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.ProgressPresenterEntry._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ProgressPresenterEntry object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.ProgressPresenterEntry"
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.ProgressPresenterEntry._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ProgressPresenterEntry object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.ProgressPresenterEntry"
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.ProgressPresenterEntry.presenter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.ProgressPresenterEntry"
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.ProgressPresenterEntry.progressFilter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.ProgressPresenterEntry"
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.WrRandomQuestsProgressPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getPathToResource", 
    "getViewAlias"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter"
  ]
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.WrRandomQuestsProgressPresenter.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.WrRandomQuestsProgressPresenter"
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.WrRandomQuestsProgressPresenter.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.WrRandomQuestsProgressPresenter"
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress._PLUGIN_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.commonBattleQuestsProgressFilter

- Kind: function
- Signature: (reusable, allCommonQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.commonQuestsWithoutWrProgressFilter

- Kind: function
- Signature: (reusable, allCommonQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.isSpecialQuestQuest

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.registerProgressionPresenter

- Kind: function
- Signature: (questCategory, itemClsTuplesList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.registerWrRandomQuestsProgressPresenter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.wrRandomQuestsProgressFilter

- Kind: function
- Signature: (reusable, allCommonQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__createModel (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__getTooltipData (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__onEventsUpdate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__onNavigate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__setQuestNavigationStatus (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter._finalize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter._getEvents (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter._onLoading (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter._updateModel (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter._updateProgress (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter.createToolTip (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter.createToolTipContent (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter.getPathToResource (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter — DECLARES_METHOD → grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter.getViewAlias (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter.viewModel (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter — INHERITS → gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.CommonBattleQuestsProgressPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.GP_BATTLE_PROGRESS_CATEGORY — INHERITS → constants.BATTLE_PROGRESS_CATEGORY (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.GP_BATTLE_PROGRESS_CATEGORY — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.ProgressPresenterEntry — DECLARES_METHOD → grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.ProgressPresenterEntry._asdict (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.ProgressPresenterEntry — DECLARES_METHOD → grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.ProgressPresenterEntry._make (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.ProgressPresenterEntry — DECLARES_METHOD → grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.ProgressPresenterEntry._replace (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.ProgressPresenterEntry — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.ProgressPresenterEntry.presenter (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.ProgressPresenterEntry — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.ProgressPresenterEntry.progressFilter (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.ProgressPresenterEntry — INHERITS → __builtin__.tuple (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.WrRandomQuestsProgressPresenter — DECLARES_METHOD → grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.WrRandomQuestsProgressPresenter.getPathToResource (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.WrRandomQuestsProgressPresenter — DECLARES_METHOD → grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.WrRandomQuestsProgressPresenter.getViewAlias (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress.WrRandomQuestsProgressPresenter — INHERITS → gui.impl.lobby.battle_results.missions_progress.common_battle_quests_progress.CommonBattleQuestsProgressPresenter (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.battle_results.missions_progress.wr_random_quests_progress — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:24Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 29 relationships.
