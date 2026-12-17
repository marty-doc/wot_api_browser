# frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover runtime API

- Module: frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:46Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FILTER_KEYS", 
    "FILTER_POPOVER_SECTION", 
    "FrontlineBattleTankCarouselFilterPopover", 
    "FrontlineCarouselFilterPopoverMeta", 
    "IVehiclePlaylistsController", 
    "absolute_import", 
    "dependency"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FILTER_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BONUS", 
    "CAN_INSTALL_ATTACHMENTS", 
    "CLAN_RENTED", 
    "CRYSTALS", 
    "ELITE", 
    "EVENT", 
    "FAVORITE", 
    "FREE_XP_RESERVE", 
    "IGR", 
    "OWN_3D_STYLE", 
    "PREMIUM", 
    "RANKED", 
    "RENTED", 
    "SEARCH_NAME_VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FILTER_POPOVER_SECTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CUSTOMIZATION", 
    "HIDDEN", 
    "LEVELS", 
    "NATIONS", 
    "PROGRESSIONS", 
    "ROLES", 
    "ROLES_WITH_EXTRA", 
    "SPECIALS", 
    "TEXT_SEARCH", 
    "VEHICLE_TYPES"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BASE_SPECIALS_LIST", 
    "_FrontlineBattleTankCarouselFilterPopover__vehiclePlaylistsCtrl", 
    "_generateMapping", 
    "_getInitialVO", 
    "onPlayListsChange", 
    "setTankCarousel"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.FrontlineCarouselFilterPopoverMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover._generateMapping

- Kind: method
- Signature: (self, hasRented, hasEvent, hasRoles, hasCustomization, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "hasRented", 
      "hasEvent", 
      "hasRoles", 
      "hasCustomization"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_filter_popover.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover._getInitialVO

- Kind: method
- Signature: (self, filters, xpRateMultiplier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filters", 
      "xpRateMultiplier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_filter_popover.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover.onPlayListsChange

- Kind: method
- Signature: (self, playListId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playListId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_filter_popover.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover.setTankCarousel

- Kind: method
- Signature: (self, carousel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "carousel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_filter_popover.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineCarouselFilterPopoverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "as_updatePlayListsS", 
    "onPlayListsChange"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineCarouselFilterPopoverMeta.as_updatePlayListsS

- Kind: method
- Signature: (self, dataProvider)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineCarouselFilterPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataProvider"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineCarouselFilterPopoverMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineCarouselFilterPopoverMeta.onPlayListsChange

- Kind: method
- Signature: (self, playListId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineCarouselFilterPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playListId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineCarouselFilterPopoverMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "clearModifiedPlaylist", 
    "createPlaylist", 
    "deletePlaylist", 
    "discardModifiedPlaylist", 
    "generateId", 
    "getPlaylistDataByID", 
    "getSelectedID", 
    "initPlayLists", 
    "isEnabled", 
    "isModifiedPlaylistChanged", 
    "iterPlaylists", 
    "onDirtyClean", 
    "onEnabledStatusChanged", 
    "onModifiedPlaylistDiscarded", 
    "onPlaylistSaved", 
    "saveModifiedPlaylist", 
    "setInitialModifiedPlaylist", 
    "setModifiedPlaylistChanged", 
    "setSelectedID", 
    "simplePlayListParser", 
    "updateModifiedPlaylist"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.clearModifiedPlaylist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.createPlaylist

- Kind: method
- Signature: (self, plStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "plStrID", 
      "playlistData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.deletePlaylist

- Kind: method
- Signature: (self, plStrID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plStrID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.discardModifiedPlaylist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.generateId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.getPlaylistDataByID

- Kind: method
- Signature: (self, plStrID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plStrID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.getSelectedID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5592, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.initPlayLists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.isModifiedPlaylistChanged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.iterPlaylists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.saveModifiedPlaylist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.setInitialModifiedPlaylist

- Kind: method
- Signature: (self, plStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "plStrID", 
      "playlistData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.setModifiedPlaylistChanged

- Kind: method
- Signature: (self, isChanged)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isChanged"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.setSelectedID

- Kind: method
- Signature: (self, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "val"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.simplePlayListParser

- Kind: method
- Signature: (self, pStrData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pStrData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.updateModifiedPlaylist

- Kind: method
- Signature: (self, plStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "plStrID", 
      "playlistData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FILTER_KEYS — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FILTER_POPOVER_SECTION — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover._generateMapping (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover._getInitialVO (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover.onPlayListsChange (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover.setTankCarousel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineBattleTankCarouselFilterPopover — INHERITS → frontline.gui.Scaleform.daapi.view.meta.FrontlineCarouselFilterPopoverMeta.FrontlineCarouselFilterPopoverMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineCarouselFilterPopoverMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineCarouselFilterPopoverMeta.as_updatePlayListsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineCarouselFilterPopoverMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineCarouselFilterPopoverMeta.onPlayListsChange (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.FrontlineCarouselFilterPopoverMeta — INHERITS → gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.clearModifiedPlaylist (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.createPlaylist (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.deletePlaylist (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.discardModifiedPlaylist (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.generateId (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.getPlaylistDataByID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.getSelectedID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.initPlayLists (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.iterPlaylists (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.saveModifiedPlaylist (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.setInitialModifiedPlaylist (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.setModifiedPlaylistChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.setSelectedID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.simplePlayListParser (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.updateModifiedPlaylist (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.isEnabled (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController.isModifiedPlaylistChanged (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover.IVehiclePlaylistsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_filter_popover — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:46Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 29 relationships.
