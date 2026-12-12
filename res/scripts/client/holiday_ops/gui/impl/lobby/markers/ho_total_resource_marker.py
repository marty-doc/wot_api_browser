# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_total_resource_marker.py
from __future__ import absolute_import
from frameworks.wulf import ViewSettings
from gui.impl.gen import R
from helpers import dependency, time_utils
from holiday_ops.gui.ho_constants import RESOURCES_ORDER, HOObjects
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.markers.ho_total_resource_marker_model import HoTotalResourceMarkerModel, MarkerType
from holiday_ops.gui.impl.lobby.markers.ho_hangar_marker_view import HOHangarMarkerView
from holiday_ops.helpers.ho_resource_collecting_helper import getAvgResourcesByCollecting, isCollectingAvailable, getCollectingCooldownTime
from holiday_ops.helpers.holiday_ops_helper import getHOGeneralConfig
from holiday_ops.helpers.navigation import HolidayOpsNavigation
from holiday_ops.skeletons.game_control import IFriendServiceController, IHolidayOpsController
from skeletons.gui.shared import IItemsCache

class HOTotalResourceMarkerView(HOHangarMarkerView):
    __friendService = dependency.descriptor(IFriendServiceController)
    __hoController = dependency.descriptor(IHolidayOpsController)
    __itemsCache = dependency.descriptor(IItemsCache)

    def __init__(self, *args, **kwargs):
        settings = ViewSettings(R.views.holiday_ops.mono.holiday_ops_marker.ho_total_resource_marker())
        settings.model = HoTotalResourceMarkerModel()
        settings.args = args
        settings.kwargs = kwargs
        super(HOTotalResourceMarkerView, self).__init__(settings)

    @property
    def viewModel(self):
        return super(HOTotalResourceMarkerView, self).getViewModel()

    def _onLoading(self, *args, **kwargs):
        super(HOTotalResourceMarkerView, self)._onLoading(*args, **kwargs)
        self.__updateMarker()

    def _getEvents(self):
        events = super(HOTotalResourceMarkerView, self)._getEvents()
        return events + ((self._objectObserver.onObjectStateChanged, self.__onObjectStateChanged),
         (self.__hoController.resourceCollecting.onSwitchCollectingState, self.__onSwitchCollectingState),
         (self.__friendService.onSwitchFriendCollectingState, self.__onSwitchCollectingState),
         (self.__friendService.onFriendHangarEnter, self.__onFriendHangar),
         (self.__friendService.onFriendHangarExit, self.__onFriendHangar),
         (self.__friendService.onBestFriendsUpdated, self.__onFriendHangar),
         (self.__itemsCache.onSyncCompleted, self.__onSyncCompleted))

    def __onObjectStateChanged(self, _):
        self.__updateMarker()

    def __updateMarker(self):
        with self.viewModel.transaction() as model:
            model.setAmount(getAvgResourcesByCollecting() * len(RESOURCES_ORDER))
            model.setMarkerType(MarkerType.FRIEND if self.__friendService.isInFriendHangar else MarkerType.DEFAULT)
            model.setIsDisabled(not isCollectingAvailable())

    def _canShowMarkers--- This code section failed: ---

0	LOAD_GLOBAL       'getCollectingCooldownTime'
3	CALL_FUNCTION_0   None
6	STORE_FAST        'cooldownTime'

9	LOAD_GLOBAL       'getHOGeneralConfig'
12	CALL_FUNCTION_0   None
15	LOAD_ATTR         'getEventEndTime'
18	CALL_FUNCTION_0   None
21	LOAD_GLOBAL       'time_utils'
24	LOAD_ATTR         'getServerUTCTime'
27	CALL_FUNCTION_0   None
30	BINARY_SUBTRACT   None
31	STORE_FAST        'eventEndTimeTill'

34	LOAD_FAST         'self'
37	LOAD_ATTR         '__friendService'
40	LOAD_ATTR         'isInFriendHangar'
43	STORE_FAST        'isInFriendHangar'

46	LOAD_FAST         'self'
49	LOAD_ATTR         '__friendService'
52	LOAD_ATTR         'friendHangarSpaId'
55	LOAD_FAST         'self'
58	LOAD_ATTR         '__friendService'
61	LOAD_ATTR         'bestFriendList'
64	COMPARE_OP        'in'
67	STORE_FAST        'isBestFriend'

70	LOAD_FAST         'self'
73	LOAD_ATTR         '__friendService'
76	LOAD_ATTR         'getFriendCollectingCooldownTime'
79	CALL_FUNCTION_0   None
82	STORE_FAST        'friendCooldown'

85	LOAD_GLOBAL       'super'
88	LOAD_GLOBAL       'HOTotalResourceMarkerView'
91	LOAD_FAST         'self'
94	CALL_FUNCTION_2   None
97	LOAD_ATTR         '_canShowMarkers'
100	CALL_FUNCTION_0   None
103	JUMP_IF_FALSE_OR_POP '137'

106	LOAD_FAST         'isInFriendHangar'
109	POP_JUMP_IF_FALSE '128'
112	LOAD_FAST         'isBestFriend'
115	JUMP_IF_FALSE_OR_POP '137'
118	LOAD_FAST         'friendCooldown'
121	LOAD_FAST         'eventEndTimeTill'
124	COMPARE_OP        '<'
127	RETURN_END_IF     None
128_0	COME_FROM         '115'
128	LOAD_FAST         'cooldownTime'
131	LOAD_FAST         'eventEndTimeTill'
134	COMPARE_OP        '<'
137_0	COME_FROM         '103'
137	RETURN_VALUE      None
-1	RETURN_LAST       None

Syntax error at or near `RETURN_END_IF' token at offset 127

    def _setMarkerVisible(self, isVisible):
        with self.viewModel.transaction() as model:
            model.setIsVisible(isVisible and HolidayOpsNavigation.getCurrentObject() != HOObjects.RESOURCES)

    def __onSwitchCollectingState(self, _):
        self.__updateMarker()

    def __onFriendHangar(self, *_):
        self.__updateMarker()

    def __onSyncCompleted(self, *_):
        self.__updateMarker()