from typing import TYPE_CHECKING

from BaseClasses import LocationProgressType
from rule_builder.rules import Has
from ..CheckIds import container_check_id, brush_check_id
from ..Enums.BrushTechniques import BrushTechniques
from ..Enums.LocationType import LocationType
from ..Enums.WarpType import WarpType
from ..Types import LocData, ExitData, WarpData, EventData
from ..Enums.RegionNames import RegionNames, MapIds

if TYPE_CHECKING:
    from .. import OkamiWorld

exits = {
    RegionNames.CATCALL_TOWER_BOTTOM: [
        ExitData(RegionNames.CATCALL_TOWER, loading_screen=False),
    ],
    RegionNames.CATCALL_TOWER: [
        ExitData(RegionNames.CATCALL_TOWER_TOP, loading_screen=False)
    ]
}
events = {
    RegionNames.CATCALL_TOWER_TOP: {
        "Catcall Tower - Unlock warp": EventData()
    }
}
locations = {
    RegionNames.CATCALL_TOWER_BOTTOM: {
        "Catcall Tower - Freestanding Chest in front of tower": LocData(container_check_id(MapIds.CATCALL_TOWER, 11),location_groups=["locations_arc2","locations_catcall"]),
        "Catcall Tower - Freestanding Chest on west pillar": LocData(container_check_id(MapIds.CATCALL_TOWER, 10),
                                                                     required_brush_techniques=[
                                                                         BrushTechniques.CATWALK],location_groups=["locations_arc2","locations_catcall"]),
        "Catcall Tower - Freestanding Chest on east pillar": LocData(container_check_id(MapIds.CATCALL_TOWER, 9),
                                                                     required_brush_techniques=[
                                                                         BrushTechniques.CATWALK],location_groups=["locations_arc2","locations_catcall"])
    },
    RegionNames.CATCALL_TOWER: {
        "Catcall Tower - Chest on 3rd cloud platform": LocData(container_check_id(MapIds.CATCALL_TOWER, 8),location_groups=["locations_arc2","locations_catcall"]),
        "Catcall Tower - Chest on stone platform above 3rd cloud platform": LocData(
            container_check_id(MapIds.CATCALL_TOWER, 7),location_groups=["locations_arc2","locations_catcall"]),
        "Catcall Tower - Chest on 4th cloud platform": LocData(container_check_id(MapIds.CATCALL_TOWER, 6),location_groups=["locations_arc2","locations_catcall"]),
        "Catcall Tower - Chest on stone platform above 4th cloud platform": LocData(
            container_check_id(MapIds.CATCALL_TOWER, 5),location_groups=["locations_arc2","locations_catcall"]),
        "Catcall Tower - Chest on 5th cloud platform": LocData(container_check_id(MapIds.CATCALL_TOWER, 4),location_groups=["locations_arc2","locations_catcall"]),
    },
    RegionNames.CATCALL_TOWER_TOP: {
        "Catcall Tower - Freestanding chest near mermaid spring": LocData(container_check_id(MapIds.CATCALL_TOWER, 3),location_groups=["locations_arc2","locations_catcall"]),
        "Catcall Tower - Freestanding chest on top of tower 2F": LocData(container_check_id(MapIds.CATCALL_TOWER, 0),location_groups=["locations_arc2","locations_catcall"]),
        # Requires Feedbag fish - Maybe place one guaranteed in the tower ?
        "Catcall Tower - Kabegami": LocData(brush_check_id(30),type=LocationType.CONSTELLATION,progress_type=LocationProgressType.EXCLUDED,location_groups=["locations_arc2","locations_catcall"]),
        "Catcall Tower - Freestanding chest on top of tower behind cat statue": LocData(container_check_id(MapIds.CATCALL_TOWER, 2),location_groups=["locations_arc2","locations_catcall"]),
        "Catcall Tower - Secret chest after climbing the tower twice": LocData(container_check_id(MapIds.CATCALL_TOWER, 1),location_groups=["locations_arc2","locations_catcall"]),
    }

}
warps = {
    RegionNames.CATCALL_TOWER_TOP: [
        WarpData(WarpType.MERMAID_SPRING, Has("Catcall Tower - Unlock warp"), Has("Catcall Tower - Unlock warp"))
    ]
}
