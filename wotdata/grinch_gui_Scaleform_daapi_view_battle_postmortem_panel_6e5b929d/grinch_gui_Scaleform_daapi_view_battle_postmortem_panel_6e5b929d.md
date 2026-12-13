# grinch.gui.Scaleform.daapi.view.battle.postmortem_panel runtime API

- Module: grinch.gui.Scaleform.daapi.view.battle.postmortem_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:43Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "GrinchPostmortemPanel", 
    "PostmortemPanel", 
    "R", 
    "absolute_import", 
    "backport", 
    "typing"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.GrinchPostmortemPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_prepareMessage", 
    "_setDeadReasonInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.GrinchPostmortemPanel._prepareMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.GrinchPostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.GrinchPostmortemPanel._setDeadReasonInfo

- Kind: method
- Signature: (self, vInfoVO, reason, showVehicle, vehLvl, vehImg, vehClass, vehName, killerUserVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.GrinchPostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "_PostmortemPanel__healthPercent", 
    "_PostmortemPanel__isColorBlind", 
    "_PostmortemPanel__isSimpleDeathCam", 
    "_PostmortemPanel__onKillCamStateChanged", 
    "_PostmortemPanel__onKillerDogCheat", 
    "_PostmortemPanel__onKillerDogTagSet", 
    "_PostmortemPanel__onMarkerDisplayChanged", 
    "_PostmortemPanel__onPostMortemSwitched", 
    "_PostmortemPanel__onRespawnBaseMoving", 
    "_PostmortemPanel__onSettingsChanged", 
    "_PostmortemPanel__onUsedComponentsUpdated", 
    "_PostmortemPanel__onVehicleStateUpdated", 
    "_PostmortemPanel__onVictimDogTagSet", 
    "_PostmortemPanel__playerInfo", 
    "_PostmortemPanel__setPlayerInfo", 
    "_PostmortemPanel__wasPostmortemInfoHidden", 
    "_addGameListeners", 
    "_buildDogTag", 
    "_deathAlreadySet", 
    "_deathInfoReceived", 
    "_dispose", 
    "_hasBonusCap", 
    "_isInPostmortem", 
    "_isPlayerVehicle", 
    "_makeKillerVO", 
    "_makeReasonInfo", 
    "_maxHealth", 
    "_onVehicleControlling", 
    "_populate", 
    "_preloadDTImages", 
    "_removeGameListeners", 
    "_setDeadReasonInfo", 
    "_setHealthPercent", 
    "_showOwnDeathInfo", 
    "_showPlayerInfo", 
    "_updateVehicleInfo", 
    "changeCtrlMode", 
    "onDogTagKillerInPlaySound", 
    "onDogTagKillerOutPlaySound", 
    "onVictimDogTagInPlaySound"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__isSimpleDeathCam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onKillCamStateChanged

- Kind: method
- Signature: (self, killCamState, totalSceneDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onKillerDogCheat

- Kind: method
- Signature: (self, deadReasonInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onKillerDogTagSet

- Kind: method
- Signature: (self, dogTagInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onMarkerDisplayChanged

- Kind: method
- Signature: (self, markerState, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onRespawnBaseMoving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onUsedComponentsUpdated

- Kind: method
- Signature: (self, usedComponents)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onVictimDogTagSet

- Kind: method
- Signature: (self, dogTagInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__setPlayerInfo

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._addGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._buildDogTag

- Kind: method
- Signature: (dogTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._deathInfoReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._hasBonusCap

- Kind: method
- Signature: (cap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._makeKillerVO

- Kind: method
- Signature: (self, vInfoVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._makeReasonInfo

- Kind: method
- Signature: (self, deathInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._preloadDTImages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._removeGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._setDeadReasonInfo

- Kind: method
- Signature: (self, vInfoVO, reason, showVehicle, vehLvl, vehImg, vehClass, vehName, killerUserVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._setHealthPercent

- Kind: method
- Signature: (self, health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._showOwnDeathInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._showPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._updateVehicleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel.changeCtrlMode

- Kind: method
- Signature: (self, ctrlMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel.onDogTagKillerInPlaySound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel.onDogTagKillerOutPlaySound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel.onVictimDogTagInPlaySound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.GrinchPostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.GrinchPostmortemPanel._prepareMessage (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.GrinchPostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.GrinchPostmortemPanel._setDeadReasonInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.GrinchPostmortemPanel — INHERITS → gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__isSimpleDeathCam (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onKillCamStateChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onKillerDogCheat (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onKillerDogTagSet (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onMarkerDisplayChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onPostMortemSwitched (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onRespawnBaseMoving (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onSettingsChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onUsedComponentsUpdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onVehicleStateUpdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onVictimDogTagSet (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__setPlayerInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._addGameListeners (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._buildDogTag (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._deathInfoReceived (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._dispose (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._hasBonusCap (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._makeKillerVO (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._makeReasonInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._onVehicleControlling (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._populate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._preloadDTImages (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._removeGameListeners (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._setDeadReasonInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._setHealthPercent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._showOwnDeathInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._showPlayerInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._updateVehicleInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel.changeCtrlMode (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel.onDogTagKillerInPlaySound (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel.onDogTagKillerOutPlaySound (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel.onVictimDogTagInPlaySound (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel — INHERITS → gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:11Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 38 relationships.
