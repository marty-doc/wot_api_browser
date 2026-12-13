# gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages runtime API

- Module: gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:06Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "VEHICLE_RENTAL_SOUND_SPACE", 
    "VehicleRentalView", 
    "VehicleTelecomRentalView", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VEHICLE_RENTAL_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleRentalView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_dispose", 
    "_populate"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.web_view.WebView"
  ]
}

### gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleRentalView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleRentalView"
}

### gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleRentalView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleRentalView"
}

### gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleTelecomRentalView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "webHandlers"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.VehicleRentalView"
  ]
}

### gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleTelecomRentalView.webHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleTelecomRentalView"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleRentalView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleRentalView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleRentalView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleRentalView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleRentalView — INHERITS → gui.Scaleform.daapi.view.lobby.shared.web_view.WebView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleTelecomRentalView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleTelecomRentalView.webHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages.VehicleTelecomRentalView — INHERITS → gui.Scaleform.daapi.view.lobby.wot_plus.wot_plus_browser_pages.VehicleRentalView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.telecom_rentals.telecom_rentals_browser_pages — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:06Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
