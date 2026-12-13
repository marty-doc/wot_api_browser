# gui.prb_control.entities.mapbox.scheduler runtime API

- Module: gui.prb_control.entities.mapbox.scheduler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:54Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.mapbox.scheduler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BaseScheduler", 
    "IMapboxController", 
    "MapboxScheduler", 
    "PrimeTimeStatus", 
    "R", 
    "SystemMessages", 
    "backport", 
    "dependency", 
    "g_eventDispatcher"
  ]
}

### gui.prb_control.entities.mapbox.scheduler.BaseScheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

### gui.prb_control.entities.mapbox.scheduler.BaseScheduler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.BaseScheduler"
}

### gui.prb_control.entities.mapbox.scheduler.BaseScheduler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.BaseScheduler"
}

### gui.prb_control.entities.mapbox.scheduler.IMapboxController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.addProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.addVisitedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.forceUpdateProgressData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.getPrevBattlesPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.getProgressionRestartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.getUnseenItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.handleSurveyCompleted

- Kind: method
- Signature: (self, surveyData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.isMapVisited

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.isMapboxMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.isMapboxPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.removeProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.selectMapboxBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.setPrevBattlesPlayed

- Kind: method
- Signature: (self, numBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.showMapboxInfoPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.showSurvey

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

### gui.prb_control.entities.mapbox.scheduler.IMapboxController.surveyManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.IMapboxController"
}

### gui.prb_control.entities.mapbox.scheduler.MapboxScheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_MapboxScheduler__mapboxController", 
    "_MapboxScheduler__update", 
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

### gui.prb_control.entities.mapbox.scheduler.MapboxScheduler._MapboxScheduler__update

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.MapboxScheduler"
}

### gui.prb_control.entities.mapbox.scheduler.MapboxScheduler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.MapboxScheduler"
}

### gui.prb_control.entities.mapbox.scheduler.MapboxScheduler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.scheduler.MapboxScheduler"
}

### gui.prb_control.entities.mapbox.scheduler.PrimeTimeStatus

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

### gui.prb_control.entities.mapbox.scheduler.g_eventDispatcher

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.mapbox.scheduler.BaseScheduler — DECLARES_METHOD → gui.prb_control.entities.mapbox.scheduler.BaseScheduler.fini (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.BaseScheduler — DECLARES_METHOD → gui.prb_control.entities.mapbox.scheduler.BaseScheduler.init (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.BaseScheduler — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.scheduler.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.scheduler.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.scheduler.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.scheduler.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.scheduler.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.scheduler.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.scheduler.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.scheduler.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.scheduler.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.scheduler.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.scheduler.IMapboxController.isActive (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.scheduler.IMapboxController.isEnabled (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.scheduler.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.scheduler.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.scheduler.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.scheduler.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.scheduler.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.scheduler.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.scheduler.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController — DECLARES_METHOD → gui.prb_control.entities.mapbox.scheduler.IMapboxController.showSurvey (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController — DECLARES_PROPERTY → gui.prb_control.entities.mapbox.scheduler.IMapboxController.surveyManager (Runtime property descriptor)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.entities.mapbox.scheduler.IMapboxController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.prb_control.entities.mapbox.scheduler.MapboxScheduler — DECLARES_METHOD → gui.prb_control.entities.mapbox.scheduler.MapboxScheduler._MapboxScheduler__update (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.MapboxScheduler — DECLARES_METHOD → gui.prb_control.entities.mapbox.scheduler.MapboxScheduler.fini (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.MapboxScheduler — DECLARES_METHOD → gui.prb_control.entities.mapbox.scheduler.MapboxScheduler.init (Runtime class dictionary)
- gui.prb_control.entities.mapbox.scheduler.MapboxScheduler — INHERITS → gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- gui.prb_control.entities.mapbox.scheduler.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.prb_control.entities.mapbox.scheduler — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.mapbox.scheduler — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.prb_control.entities.mapbox.scheduler — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.prb_control.entities.mapbox.scheduler — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:54Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 35 relationships.
