# gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view runtime API

- Module: gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:11Z
- Symbols: 58
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "GUI_ITEM_TYPE", 
    "HANGAR_ALIASES", 
    "IVehicleComparisonBasket", 
    "VehiclePostProgressionBaseView", 
    "VehiclePostProgressionCmpView", 
    "absolute_import", 
    "cmp_helpers", 
    "dependency", 
    "getDataVO", 
    "getTitleVO"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.HANGAR_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "ALERT_MESSAGE_BLOCK", 
    "AMMUNITION_PANEL", 
    "AMMUNITION_PANEL_INJECT", 
    "AMMUNITION_SETUP_VIEW_INJECT", 
    "AMMUNITION_SETUP_VIEW_VEHICLE_PARAMS", 
    "BATTLEPASS_TANK_CAROUSEL", 
    "BATTLE_MATTERS_ENTRY_POINT", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CAROUSEL_EVENT_ENTRY_HOLDER", 
    "CHALLENGES_EVENT_BANNER", 
    "CREW_PANEL_INJECT", 
    "EPICBATTLE_TANK_CAROUSEL", 
    "EPIC_PRIME_TIME", 
    "EPIC_WIDGET", 
    "EVENT_BAN_INFO_COMPONENT", 
    "EVENT_COINS_COMPONENT", 
    "EVENT_CREW_BOOSTER_COMPONENT", 
    "EVENT_CREW_HEALING_COMPONENT", 
    "EVENT_QUESTS_COMPONENT", 
    "EVENT_TANK_RENT_COMPONENT", 
    "HE20_EVENT_ENTRY_POINT", 
    "HEADER", 
    "LIVE_OPS_WEB_EVENTS_ENTRY_POINT", 
    "MAPBOX_TANK_CAROUSEL", 
    "PERSONAL_RESERVES_WIDGET_INJECT", 
    "PLAYER_SATISFACTION_WIDGET", 
    "POST_PROGRESSION_CMP_INJECT", 
    "POST_PROGRESSION_INJECT", 
    "POST_PROGRESSION_VEHICLE_PARAMS", 
    "POST_PROGRESSION_VIEW", 
    "PRESTIGE_PROGRESS_WIDGET", 
    "PROGRESSIVE_REWARD_WIDGET", 
    "RANKED_PRIME_TIME", 
    "RANKED_TANK_CAROUSEL", 
    "RANKED_WIDGET", 
    "RESEARCH_PANEL", 
    "RESOURCE_WELL_EVENT_BANNER", 
    "SENIORITY_AWARDS_EVENT_BANNER", 
    "STRONGHOLD_EVENT_BANNER", 
    "TANK_CAROUSEL", 
    "TANK_CAROUSEL_UI", 
    "VEHICLE_PARAMETERS", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_MIXED", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_NEGATIVE", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_NONE", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_POSITIVE", 
    "VEH_PARAM_RENDERER_STATE_ADVANCED", 
    "VEH_PARAM_RENDERER_STATE_EXTRA", 
    "VEH_PARAM_RENDERER_STATE_LINE_SEPARATOR", 
    "VEH_PARAM_RENDERER_STATE_SEPARATOR", 
    "VEH_PARAM_RENDERER_STATE_SIMPLE_BOTTOM", 
    "VEH_PARAM_RENDERER_STATE_SIMPLE_TOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "maxVehiclesToCompare", 
    "onChange", 
    "onNationChange", 
    "onParametersChange", 
    "onSwitchChange", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.addVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.addVehicles

- Kind: method
- Signature: (self, vehCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.applyNewParameters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.cloneVehicle

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.getVehicleAt

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.getVehiclesCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.getVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Kind: method
- Signature: (self, getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.isFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.isReadyToAdd

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.maxVehiclesToCompare

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.removeAllVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.removeVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.revertVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.writeCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_PROGRESSION_INJECT_ALIAS", 
    "_VehiclePostProgressionBaseView__createDiffVehicle", 
    "_VehiclePostProgressionBaseView__itemsCache", 
    "_VehiclePostProgressionBaseView__onCustomProgressionState", 
    "_VehiclePostProgressionBaseView__onViewRendered", 
    "_VehiclePostProgressionBaseView__updateCustomVehicle", 
    "_addListeners", 
    "_checkNationChange", 
    "_checkPostProgressionExists", 
    "_dispose", 
    "_getDiffVehicle", 
    "_getModVehicle", 
    "_getVehicle", 
    "_onExit", 
    "_onRegisterFlashComponent", 
    "_onSyncCompleted", 
    "_populate", 
    "_removeListeners", 
    "_updateData", 
    "_updateTitle", 
    "_updateVehicle", 
    "onClose", 
    "registerFlashComponent"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewBaseMeta.VehiclePostProgressionViewBaseMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._VehiclePostProgressionBaseView__createDiffVehicle

- Kind: method
- Signature: (self, prevState, customState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._VehiclePostProgressionBaseView__onCustomProgressionState

- Kind: method
- Signature: (self, state, needDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._VehiclePostProgressionBaseView__onViewRendered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._VehiclePostProgressionBaseView__updateCustomVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._checkNationChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._checkPostProgressionExists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._getDiffVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._getModVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._onExit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._onSyncCompleted

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._updateData

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._updateTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._updateVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView.onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_PROGRESSION_INJECT_ALIAS", 
    "_VehiclePostProgressionCmpView__cmpBasket", 
    "_VehiclePostProgressionCmpView__onBasketParamsChanged", 
    "_VehiclePostProgressionCmpView__onExitAction", 
    "_addListeners", 
    "_checkNationChange", 
    "_getDiffVehicle", 
    "_getModVehicle", 
    "_getVehicle", 
    "_onSyncCompleted", 
    "_removeListeners", 
    "_updateData", 
    "_updateTitle"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView._VehiclePostProgressionCmpView__onBasketParamsChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView._VehiclePostProgressionCmpView__onExitAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView._checkNationChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView._getDiffVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView._getModVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView._onSyncCompleted

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView._updateData

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView._updateTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.getDataVO

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.getTitleVO

- Kind: function
- Signature: (vehicle)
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

- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.HANGAR_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.IVehicleComparisonBasket — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._VehiclePostProgressionBaseView__createDiffVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._VehiclePostProgressionBaseView__onCustomProgressionState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._VehiclePostProgressionBaseView__onViewRendered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._VehiclePostProgressionBaseView__updateCustomVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._addListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._checkNationChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._checkPostProgressionExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._getDiffVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._getModVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._getVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._onExit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._onSyncCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._removeListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._updateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._updateTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView._updateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView.onClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionBaseView — INHERITS → gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewBaseMeta.VehiclePostProgressionViewBaseMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView._VehiclePostProgressionCmpView__onBasketParamsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView._VehiclePostProgressionCmpView__onExitAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView._addListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView._checkNationChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView._getDiffVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView._getModVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView._getVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView._onSyncCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView._removeListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView._updateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView._updateTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view.VehiclePostProgressionCmpView — INHERITS → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view — IMPORTS → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cmp_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:11Z | runtime_introspection | Read-only REPL inventory: 58 symbols and 57 relationships.
