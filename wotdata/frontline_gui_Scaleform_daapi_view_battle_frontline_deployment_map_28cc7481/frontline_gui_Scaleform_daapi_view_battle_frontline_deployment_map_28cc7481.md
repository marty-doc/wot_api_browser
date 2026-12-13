# frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map runtime API

- Module: frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:39Z
- Symbols: 100
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "DeploymentHeadquartersStatusEntriesPlugin", 
    "DeploymentSectorBaseEntriesPlugin", 
    "DevelopmentRespawnEntriesPlugin", 
    "EpicGlobalSettingsPlugin", 
    "EpicMinimapPingPlugin", 
    "FrontlineDeploymentMapComponent", 
    "FrontlineDeploymentMapMeta", 
    "GUI", 
    "HeadquartersStatusEntriesPlugin", 
    "LAYER_NAMES", 
    "MINIMAP_SCALE_TYPES", 
    "ProtectionZoneEntriesPlugin", 
    "RecoveringVehiclesPlugin", 
    "RespawningPersonalEntriesPlugin", 
    "SectorBaseEntriesPlugin", 
    "SectorOverlayEntriesPlugin", 
    "SectorStatusEntriesPlugin", 
    "StepRepairPointEntriesPlugin", 
    "_C_NAME", 
    "_DEPLOY_MAP_PATH", 
    "_FRONT_LINE_DEV_VISUALIZATION_SUPPORTED", 
    "_IMAGE_PATH_FORMATTER", 
    "_S_NAME", 
    "absolute_import", 
    "minimap_utils", 
    "settings"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DeploymentHeadquartersStatusEntriesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.frontline_minimap.HeadquartersStatusEntriesPlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DeploymentSectorBaseEntriesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.frontline_minimap.SectorBaseEntriesPlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_DevelopmentRespawnEntriesPlugin__addRPEntry", 
    "_DevelopmentRespawnEntriesPlugin__markers", 
    "_DevelopmentRespawnEntriesPlugin__onFrontLineInfoUpdated", 
    "fini", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin._DevelopmentRespawnEntriesPlugin__addRPEntry

- Kind: method
- Signature: (self, symbol, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin._DevelopmentRespawnEntriesPlugin__onFrontLineInfoUpdated

- Kind: method
- Signature: (self, frontlinePoints, attackerIntruder, defenderIntruder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicGlobalSettingsPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_toogleVisible"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicGlobalSettingsPlugin._toogleVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicGlobalSettingsPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_EpicMinimapPingPlugin__getNearestBaseForPosition", 
    "_EpicMinimapPingPlugin__getNearestHQForPosition", 
    "_EpicMinimapPingPlugin__make3DPingHQ", 
    "_EpicMinimapPingPlugin__onSectorBaseAdded", 
    "_getClickPosition", 
    "_getIdByBaseNumber", 
    "_onPlayerMissionUpdated", 
    "_processCommandByPosition", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.plugins.MinimapPingPlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._EpicMinimapPingPlugin__getNearestBaseForPosition

- Kind: method
- Signature: (self, clickPos, range_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._EpicMinimapPingPlugin__getNearestHQForPosition

- Kind: method
- Signature: (self, clickPos, range_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._EpicMinimapPingPlugin__make3DPingHQ

- Kind: method
- Signature: (self, commands, bases)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._EpicMinimapPingPlugin__onSectorBaseAdded

- Kind: method
- Signature: (self, sectorBase)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._getClickPosition

- Kind: method
- Signature: (self, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._getIdByBaseNumber

- Kind: method
- Signature: (self, team, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._onPlayerMissionUpdated

- Kind: method
- Signature: (self, mission, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._processCommandByPosition

- Kind: method
- Signature: (self, commands, locationCommand, position, minimapScaleIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_createFlashComponent", 
    "_getFlashName", 
    "_getMinimapSize", 
    "_getMinimapTexture", 
    "_processMinimapSize", 
    "_setupPlugins", 
    "canChangeAlpha", 
    "changeMinimapZoom", 
    "getRangeScale", 
    "getVisualBounds", 
    "onZoomModeChanged", 
    "setEntryParameters", 
    "setMinimapCenterEntry", 
    "updateSectorStates"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineDeploymentMapMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent._createFlashComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent._getFlashName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent._getMinimapSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent._getMinimapTexture

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent._processMinimapSize

- Kind: method
- Signature: (self, minSize, maxSize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent._setupPlugins

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.canChangeAlpha

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.changeMinimapZoom

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.getRangeScale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.getVisualBounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.onZoomModeChanged

- Kind: method
- Signature: (self, change)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.setEntryParameters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.setMinimapCenterEntry

- Kind: method
- Signature: (self, entryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.updateSectorStates

- Kind: method
- Signature: (self, states)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setMapDimensionsS"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapMeta.as_setMapDimensionsS

- Kind: method
- Signature: (self, widthPx, heightPx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_HeadquartersStatusEntriesPlugin__addHQEntry", 
    "_HeadquartersStatusEntriesPlugin__hasActiveCommit", 
    "_HeadquartersStatusEntriesPlugin__hqsDict", 
    "_HeadquartersStatusEntriesPlugin__onActionAddedToMarkerReceived", 
    "_HeadquartersStatusEntriesPlugin__onDestructibleEntityAdded", 
    "_HeadquartersStatusEntriesPlugin__onDestructibleEntityHealthChanged", 
    "_HeadquartersStatusEntriesPlugin__onMinimapFeedbackReceived", 
    "_HeadquartersStatusEntriesPlugin__onRemoveCommandReceived", 
    "_HeadquartersStatusEntriesPlugin__onReplyFeedbackReceived", 
    "_HeadquartersStatusEntriesPlugin__symbolAlly", 
    "_HeadquartersStatusEntriesPlugin__symbolEnemy", 
    "fini", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__addHQEntry

- Kind: method
- Signature: (self, symbol, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onActionAddedToMarkerReceived

- Kind: method
- Signature: (self, senderID, hqId, duration, cmdName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onDestructibleEntityAdded

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onDestructibleEntityHealthChanged

- Kind: method
- Signature: (self, destructibleEntityID, newHealth, maxHealth, atkID, atkReason, hitFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onMinimapFeedbackReceived

- Kind: method
- Signature: (self, eventID, entityID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onRemoveCommandReceived

- Kind: method
- Signature: (self, removeID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onReplyFeedbackReceived

- Kind: method
- Signature: (self, ucmdID, replierID, markerType, oldReplyCount, newReplyCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.LAYER_NAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "CURSOR", 
    "DIALOGS", 
    "FOCUS_ORDER", 
    "FULLSCREEN_WINDOWS", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "LAYER_ORDER", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUBVIEW", 
    "SYSTEM_MESSAGES", 
    "TOOL_TIPS", 
    "TOP_SUB_VIEW", 
    "UNDEFINED", 
    "VIEWS", 
    "WAITING", 
    "WINDOWS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.MINIMAP_SCALE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ADAPTED_SCALE", 
    "NATIVE", 
    "NO_SCALE", 
    "PROPORTIONAL", 
    "REAL_SCALE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ProtectionZoneEntriesPlugin__addProtectionZoneEntry", 
    "_ProtectionZoneEntriesPlugin__onProtZoneAdded", 
    "_ProtectionZoneEntriesPlugin__personalTeam", 
    "_symbol", 
    "_zonesDict", 
    "fini", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin._ProtectionZoneEntriesPlugin__addProtectionZoneEntry

- Kind: method
- Signature: (self, symbol, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin._ProtectionZoneEntriesPlugin__onProtZoneAdded

- Kind: method
- Signature: (self, protZone, center, bounds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RecoveringVehiclesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_RecoveringVehiclesPlugin__arena_onVehicleRecovered", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.plugins.ArenaVehiclesPlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RecoveringVehiclesPlugin._RecoveringVehiclesPlugin__arena_onVehicleRecovered

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RecoveringVehiclesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RecoveringVehiclesPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RecoveringVehiclesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RecoveringVehiclesPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RecoveringVehiclesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "RESPAWN_MODES", 
    "_RespawningPersonalEntriesPlugin__lastCtrlMode", 
    "_enableCameraEntryInCtrlMode", 
    "_invalidateMarkup", 
    "_updateCirlcesState", 
    "initControlMode", 
    "updateControlMode", 
    "updateSettings"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.plugins.PersonalEntriesPlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin._enableCameraEntryInCtrlMode

- Kind: method
- Signature: (self, ctrlMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin._invalidateMarkup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin._updateCirlcesState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin.initControlMode

- Kind: method
- Signature: (self, mode, available)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin.updateControlMode

- Kind: method
- Signature: (self, mode, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin.updateSettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_SectorBaseEntriesPlugin__addPointEntry", 
    "_SectorBaseEntriesPlugin__hasActiveCommit", 
    "_SectorBaseEntriesPlugin__markerIDs", 
    "_SectorBaseEntriesPlugin__onActionAddedToObjectiveMarkerReceived", 
    "_SectorBaseEntriesPlugin__onRemoveCommandReceived", 
    "_SectorBaseEntriesPlugin__onReplyFeedbackReceived", 
    "_SectorBaseEntriesPlugin__onSectorBaseAdded", 
    "_SectorBaseEntriesPlugin__onSectorBaseCaptured", 
    "_SectorBaseEntriesPlugin__onSectorBasePointsUpdate", 
    "_SectorBaseEntriesPlugin__personalTeam", 
    "_SectorBaseEntriesPlugin__symbolAlly", 
    "_SectorBaseEntriesPlugin__symbolEnemy", 
    "fini", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__addPointEntry

- Kind: method
- Signature: (self, symbol, sectorBase)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onActionAddedToObjectiveMarkerReceived

- Kind: method
- Signature: (self, senderID, commandID, markerType, objectID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onRemoveCommandReceived

- Kind: method
- Signature: (self, removeID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onReplyFeedbackReceived

- Kind: method
- Signature: (self, ucmdID, replierID, markerType, oldReplyCount, newReplyCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onSectorBaseAdded

- Kind: method
- Signature: (self, sectorBase)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onSectorBaseCaptured

- Kind: method
- Signature: (self, baseId, isPlayerTeam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onSectorBasePointsUpdate

- Kind: method
- Signature: (self, baseId, isPlayerTeam, points, capturingStopped, invadersCount, expectedCaptureTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_SectorOverlayEntriesPlugin__onOverlayTriggered", 
    "_SectorOverlayEntriesPlugin__onRespawnVisibility", 
    "_onPlayerSectorGroupChanged", 
    "fini", 
    "start"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.frontline_minimap.SectorStatusEntriesPlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin._SectorOverlayEntriesPlugin__onOverlayTriggered

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin._SectorOverlayEntriesPlugin__onRespawnVisibility

- Kind: method
- Signature: (self, visible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin._onPlayerSectorGroupChanged

- Kind: method
- Signature: (self, newSectorGroupID, isAllowed, oldSectorGroupID, wasAllowed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_SectorStatusEntriesPlugin__addZoneEntry", 
    "_SectorStatusEntriesPlugin__onSectorGroupUpdated", 
    "_SectorStatusEntriesPlugin__personalTeam", 
    "_onPlayerSectorGroupChanged", 
    "_posDict", 
    "_symbol", 
    "_zonesDict", 
    "fini", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin._SectorStatusEntriesPlugin__addZoneEntry

- Kind: method
- Signature: (self, symbol, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin._SectorStatusEntriesPlugin__onSectorGroupUpdated

- Kind: method
- Signature: (self, sectorGroupId, state, center, bounds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin._onPlayerSectorGroupChanged

- Kind: method
- Signature: (self, newSectorGroupID, isAllowed, oldSectorGroupID, wasAllowed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_StepRepairPointEntriesPlugin__addRPEntry", 
    "_StepRepairPointEntriesPlugin__onCircleStatusChanged", 
    "_StepRepairPointEntriesPlugin__onStepRepairPointActiveStateChanged", 
    "_StepRepairPointEntriesPlugin__onStepRepairPointAdded", 
    "_StepRepairPointEntriesPlugin__ptDict", 
    "fini", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__addRPEntry

- Kind: method
- Signature: (self, symbol, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__onCircleStatusChanged

- Kind: method
- Signature: (self, type_, pointId, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__onStepRepairPointActiveStateChanged

- Kind: method
- Signature: (self, pointId, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__onStepRepairPointAdded

- Kind: method
- Signature: (self, stepRepairPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map._C_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ALIVE_VEHICLES", 
    "DEAD_VEHICLES", 
    "EQUIPMENTS", 
    "FLAGS", 
    "HQS", 
    "ICONS", 
    "PERSONAL", 
    "PROTECTION_ZONE", 
    "TEAM_POINTS", 
    "ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map._DEPLOY_MAP_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map._FRONT_LINE_DEV_VISUALIZATION_SUPPORTED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map._IMAGE_PATH_FORMATTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map._S_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 54, 
  "attribute_names": [
    "ALLY_TEAM_BASE", 
    "ALLY_TEAM_SPAWN", 
    "ANIMATION", 
    "AOE_ARTILLERY_ENTRY", 
    "ARCADE_CAMERA", 
    "ARTILLERY_ENTRY", 
    "ARTILLERY_YELLOW_ENTRY", 
    "ARTY_HIT_DOT_MARKER", 
    "ARTY_MARKER", 
    "ATTENTION_MARKER", 
    "BOMBER_ENTRY", 
    "COMP7_RECON", 
    "CONTROL_POINT", 
    "DEAD_POINT", 
    "DISCOVERED_ITEM_MARKER", 
    "ENEMY_TEAM_BASE", 
    "ENEMY_TEAM_SPAWN", 
    "EPIC_DEPLOY_HQ_ALLY", 
    "EPIC_DEPLOY_HQ_ENEMY", 
    "EPIC_DEPLOY_SECTOR_BASE_ALLY", 
    "EPIC_DEPLOY_SECTOR_BASE_ENEMY", 
    "EPIC_FLP", 
    "EPIC_HQ", 
    "EPIC_HQ_ALLY", 
    "EPIC_HQ_ENEMY", 
    "EPIC_PROTECTION_ZONE", 
    "EPIC_REPAIR", 
    "EPIC_SECTOR", 
    "EPIC_SECTOR_ALLY_BASE", 
    "EPIC_SECTOR_ENEMY_BASE", 
    "EPIC_SECTOR_OVERLAY", 
    "FLAG_POINT_MARKER", 
    "LOCATION_MARKER", 
    "MARK_OBJECTIVE_ATK", 
    "MARK_OBJECTIVE_DEF", 
    "MARK_OBJECTIVE_REPLY_ATK", 
    "MARK_OBJECTIVE_REPLY_DEF", 
    "MARK_POSITION", 
    "NAVIGATION_POINT_MARKER", 
    "RADAR_ANIM", 
    "RECON_ENTRY", 
    "SHOOTING_POINT_MARKER", 
    "SIGHT_POINTER", 
    "SMOKE_ENTRY", 
    "STRATEGIC_CAMERA", 
    "UNSPOTTED_MARKER", 
    "VEHICLE", 
    "VIDEO_CAMERA", 
    "VIEW_POINT", 
    "VIEW_RANGE_CIRCLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DeploymentHeadquartersStatusEntriesPlugin — INHERITS → frontline.gui.Scaleform.daapi.view.battle.frontline_minimap.HeadquartersStatusEntriesPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DeploymentSectorBaseEntriesPlugin — INHERITS → frontline.gui.Scaleform.daapi.view.battle.frontline_minimap.SectorBaseEntriesPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin._DevelopmentRespawnEntriesPlugin__addRPEntry (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin._DevelopmentRespawnEntriesPlugin__onFrontLineInfoUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin.fini (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicGlobalSettingsPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicGlobalSettingsPlugin._toogleVisible (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicGlobalSettingsPlugin — INHERITS → gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._EpicMinimapPingPlugin__getNearestBaseForPosition (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._EpicMinimapPingPlugin__getNearestHQForPosition (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._EpicMinimapPingPlugin__make3DPingHQ (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._EpicMinimapPingPlugin__onSectorBaseAdded (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._getClickPosition (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._getIdByBaseNumber (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._onPlayerMissionUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._processCommandByPosition (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.plugins.MinimapPingPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent._createFlashComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent._getFlashName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent._getMinimapSize (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent._getMinimapTexture (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent._processMinimapSize (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent._setupPlugins (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.canChangeAlpha (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.changeMinimapZoom (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.getRangeScale (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.getVisualBounds (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.onZoomModeChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.setEntryParameters (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.setMinimapCenterEntry (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.updateSectorStates (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent — INHERITS → frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineDeploymentMapMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapMeta.as_setMapDimensionsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapMeta — INHERITS → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__addHQEntry (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onActionAddedToMarkerReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onDestructibleEntityAdded (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onDestructibleEntityHealthChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onMinimapFeedbackReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onRemoveCommandReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onReplyFeedbackReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin.fini (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.LAYER_NAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.MINIMAP_SCALE_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin._ProtectionZoneEntriesPlugin__addProtectionZoneEntry (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin._ProtectionZoneEntriesPlugin__onProtZoneAdded (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin.fini (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RecoveringVehiclesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RecoveringVehiclesPlugin._RecoveringVehiclesPlugin__arena_onVehicleRecovered (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RecoveringVehiclesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RecoveringVehiclesPlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RecoveringVehiclesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RecoveringVehiclesPlugin.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RecoveringVehiclesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.plugins.ArenaVehiclesPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin._enableCameraEntryInCtrlMode (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin._invalidateMarkup (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin._updateCirlcesState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin.initControlMode (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin.updateControlMode (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin.updateSettings (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.plugins.PersonalEntriesPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__addPointEntry (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onActionAddedToObjectiveMarkerReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onRemoveCommandReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onReplyFeedbackReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onSectorBaseAdded (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onSectorBaseCaptured (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onSectorBasePointsUpdate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin.fini (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin._SectorOverlayEntriesPlugin__onOverlayTriggered (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin._SectorOverlayEntriesPlugin__onRespawnVisibility (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin._onPlayerSectorGroupChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin.fini (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin — INHERITS → frontline.gui.Scaleform.daapi.view.battle.frontline_minimap.SectorStatusEntriesPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin._SectorStatusEntriesPlugin__addZoneEntry (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin._SectorStatusEntriesPlugin__onSectorGroupUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin._onPlayerSectorGroupChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin.fini (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__addRPEntry (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__onCircleStatusChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__onStepRepairPointActiveStateChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__onStepRepairPointAdded (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin.fini (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map._C_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map._S_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map — IMPORTS → GUI (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map — IMPORTS → gui.Scaleform.daapi.view.battle.shared.minimap.settings (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map — IMPORTS → gui.battle_control.minimap_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:54Z | runtime_introspection | Read-only REPL inventory: 100 symbols and 99 relationships.
