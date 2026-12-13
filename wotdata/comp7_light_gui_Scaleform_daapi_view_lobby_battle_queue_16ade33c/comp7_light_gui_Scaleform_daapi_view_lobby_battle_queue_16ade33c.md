# comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue runtime API

- Module: comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:41Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "Comp7LightQueueProvider", 
    "R", 
    "RandomQueueProvider", 
    "absolute_import", 
    "backport"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "additionalInfo", 
    "getIconPath", 
    "getLayoutStr", 
    "getTankIcon", 
    "getTankInfoLabel", 
    "getTankName", 
    "needAdditionalInfo", 
    "processQueueInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.battle_queue.battle_queue.RandomQueueProvider"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.additionalInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.getIconPath

- Kind: method
- Signature: (self, iconlabel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.getLayoutStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.getTankIcon

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.getTankInfoLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.getTankName

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.needAdditionalInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.processQueueInfo

- Kind: method
- Signature: (self, qInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_createCommonPlayerString", 
    "_isStartButtonDisplayed", 
    "additionalInfo", 
    "needAdditionalInfo", 
    "processQueueInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.battle_queue.battle_queue.QueueProvider"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider._createCommonPlayerString

- Kind: method
- Signature: (self, playerCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider._isStartButtonDisplayed

- Kind: method
- Signature: (vClasses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider.additionalInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider.needAdditionalInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider.processQueueInfo

- Kind: method
- Signature: (self, qInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.additionalInfo (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.getIconPath (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.getLayoutStr (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.getTankIcon (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.getTankInfoLabel (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.getTankName (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.needAdditionalInfo (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider.processQueueInfo (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.Comp7LightQueueProvider — INHERITS → gui.Scaleform.daapi.view.lobby.battle_queue.battle_queue.RandomQueueProvider (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider._createCommonPlayerString (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider._isStartButtonDisplayed (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider.additionalInfo (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider.needAdditionalInfo (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider.processQueueInfo (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue.RandomQueueProvider — INHERITS → gui.Scaleform.daapi.view.lobby.battle_queue.battle_queue.QueueProvider (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.battle_queue — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:50Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 16 relationships.
