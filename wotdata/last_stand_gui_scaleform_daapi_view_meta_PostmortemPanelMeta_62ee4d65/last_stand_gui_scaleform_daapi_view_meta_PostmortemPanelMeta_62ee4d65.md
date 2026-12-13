# last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta runtime API

- Module: last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:36Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "PostmortemPanel", 
    "PostmortemPanelMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel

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

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__isSimpleDeathCam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onKillCamStateChanged

- Kind: method
- Signature: (self, killCamState, totalSceneDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onKillerDogCheat

- Kind: method
- Signature: (self, deadReasonInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onKillerDogTagSet

- Kind: method
- Signature: (self, dogTagInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onMarkerDisplayChanged

- Kind: method
- Signature: (self, markerState, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onRespawnBaseMoving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onUsedComponentsUpdated

- Kind: method
- Signature: (self, usedComponents)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onVictimDogTagSet

- Kind: method
- Signature: (self, dogTagInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__setPlayerInfo

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._addGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._buildDogTag

- Kind: method
- Signature: (dogTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._deathInfoReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._hasBonusCap

- Kind: method
- Signature: (cap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._makeKillerVO

- Kind: method
- Signature: (self, vInfoVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._makeReasonInfo

- Kind: method
- Signature: (self, deathInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._preloadDTImages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._removeGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._setDeadReasonInfo

- Kind: method
- Signature: (self, vInfoVO, reason, showVehicle, vehLvl, vehImg, vehClass, vehName, killerUserVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._setHealthPercent

- Kind: method
- Signature: (self, health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._showOwnDeathInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._showPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._updateVehicleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel.changeCtrlMode

- Kind: method
- Signature: (self, ctrlMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel.onDogTagKillerInPlaySound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel.onDogTagKillerOutPlaySound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel.onVictimDogTagInPlaySound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "as_setCanExitS", 
    "as_setHintDescrS", 
    "as_setHintTitleS", 
    "as_showRespawnIconS", 
    "as_showSpectatorPanelS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
  ]
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta.as_setCanExitS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta.as_setHintDescrS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta.as_setHintTitleS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta.as_showRespawnIconS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta.as_showSpectatorPanelS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta.as_setCanExitS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta.as_setHintDescrS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta.as_setHintTitleS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta.as_showRespawnIconS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta.as_showSpectatorPanelS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta — INHERITS → gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__isSimpleDeathCam (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onKillCamStateChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onKillerDogCheat (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onKillerDogTagSet (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onMarkerDisplayChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onPostMortemSwitched (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onRespawnBaseMoving (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onSettingsChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onUsedComponentsUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onVehicleStateUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onVictimDogTagSet (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__setPlayerInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._addGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._buildDogTag (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._deathInfoReceived (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._hasBonusCap (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._makeKillerVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._makeReasonInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._onVehicleControlling (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._preloadDTImages (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._removeGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._setDeadReasonInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._setHealthPercent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._showOwnDeathInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._showPlayerInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._updateVehicleInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel.changeCtrlMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel.onDogTagKillerInPlaySound (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel.onDogTagKillerOutPlaySound (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel.onVictimDogTagInPlaySound (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel — INHERITS → gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:36Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 39 relationships.
