# comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers runtime API

- Module: comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:18Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "PrimeTimeStatus", 
    "_SeasonPresenter", 
    "_getCurrentSeason", 
    "_getNextSeason", 
    "_getPreannouncedSeason", 
    "_getPrevSeason", 
    "absolute_import", 
    "comp7_core_shared", 
    "getSeasonNameEnum", 
    "getServerUTCTime", 
    "getValidSeason", 
    "isModeForcedDisabled", 
    "round_py2_style_int", 
    "setScheduleInfo", 
    "setSeasonInfo"
  ]
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers.PrimeTimeStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers._SeasonPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_SeasonPresenter__getSeasonState", 
    "setSeasonInfo"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers._SeasonPresenter._SeasonPresenter__getSeasonState

- Kind: method
- Signature: (modeController, season, seasonStateClazz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers._SeasonPresenter"
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers._SeasonPresenter.setSeasonInfo

- Kind: method
- Signature: (cls, model, modeController, seasonStateClazz, seasonNameClazz, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers._SeasonPresenter"
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers._getCurrentSeason

- Kind: function
- Signature: (modeController)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers._getNextSeason

- Kind: function
- Signature: (modeController)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers._getPreannouncedSeason

- Kind: function
- Signature: (modeController)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers._getPrevSeason

- Kind: function
- Signature: (modeController)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers.getSeasonNameEnum

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers.getServerUTCTime

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers.getValidSeason

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers.isModeForcedDisabled

- Kind: function
- Signature: (status, modeController)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers.round_py2_style_int

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers.setScheduleInfo

- Kind: function
- Signature: (model, modeController, calendarDayTooltipID, seasonStateClazz, yearStateClazz, seasonNameClazz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers.setSeasonInfo

- Kind: function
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

- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers._SeasonPresenter — DECLARES_METHOD → comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers._SeasonPresenter._SeasonPresenter__getSeasonState (Runtime class dictionary)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers._SeasonPresenter — DECLARES_METHOD → comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers._SeasonPresenter.setSeasonInfo (Runtime class dictionary)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers._SeasonPresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers — IMPORTS → comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_shared (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:24Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 5 relationships.
