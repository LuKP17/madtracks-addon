# Copyright (C) 2024  Lucas Pottier
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
#-----------------------------------------------------------------------------
# Mad Tracks Blender Add-on, based on Re-Volt Blender Add-on.
# Original file name: props_scene.py
# Original author: Marvin Thiel
#
# File first modified on 02/27/24
# Author: Lucas Pottier
#-----------------------------------------------------------------------------

"""
Name:    props_scene
Purpose: Provides the scene data class for Mad Tracks meshes.

Description:
The scene properties are misused for storing settings as well as 
level information.

"""

import bpy

from bpy.props import (
    BoolProperty,
    EnumProperty,
    IntProperty,
    StringProperty,
    PointerProperty,
)

from ..trackpart import *

# needed to allow exporting files outside of the extracted game folder
INI_CATEGORIES = (
    ("Level", "Level instances", "", 0),
    ("Descriptor", "Object descriptor", "", 1),
)

LIGHTING_METHODS = (
    ("STATIC", "Static" ,"Affect static objects"),
    ("LIGHTMAP", "Lightmap", "Doesn't affect objects"),
)

def check_ref(self, context):
    scene = context.scene
    obj = scene.madtracks.trackpart_ref
    if obj and not obj.madtracks.is_trackpart:
        scene.madtracks.trackpart_ref = None
        msg_box("Object isn't a trackpart", icon='ERROR')


class MadSceneProperties(bpy.types.PropertyGroup):
    # General
    work_dir = StringProperty(
        name = "Work Directory",
        default = "",
        description = "Extracted Mad Tracks data.zip folder path. Importing/exporting files within this directory is recommended"
    )

    # Import/Export
    ini_io_type = EnumProperty(
        name = "INI Type",
        description = "Select the INI category",
        items = INI_CATEGORIES
    )
    as_instance = BoolProperty(
        name = "As Level Instance",
        default = True,
        description = "Import objects in a lightmappable way, reusable by level importer and convenient for level editing"
    )
    ldo_debug_info = BoolProperty(
        name = "LDO Debug Info",
        default = False,
        description = "Enable all LDO debug info"
    )
    level_import_raceline = BoolProperty(
        name = "Import Raceline",
        default = True,
        description = "Import trackparts and collectibles"
    )
    level_import_lightmap = BoolProperty(
        name = "Cross-import Lightmap",
        default = False,
        description = "For visualization only. Import the associated LDL file at the same time, matching the instances from both files"
    )
    reverse_ai_paths = BoolProperty(
        name = "Reverse Paths",
        default = False,
        description = "AI paths are reversed when exporting"
    )
    lighting_method = EnumProperty(
        name = "Light Method",
        description = "(for lights) What the light affects",
        items = LIGHTING_METHODS
    )

    # Trackpart editor
    trackpart_category = EnumProperty(
        name = "Category",
        description = "Choose a trackpart category",
        items = TRACKPART_CATEGORIES
    )
    trackpart_control = EnumProperty(
        name = "Control",
        description = "Choose a trackpart",
        items = TRACKPARTS_CONTROL
    )
    trackpart_medium = EnumProperty(
        name = "Medium",
        description = "Choose a trackpart",
        items = TRACKPARTS_MEDIUM
    )
    trackpart_small = EnumProperty(
        name = "Small",
        description = "Choose a trackpart",
        items = TRACKPARTS_SMALL
    )
    trackpart_wood = EnumProperty(
        name = "Wood",
        description = "Choose a trackpart",
        items = TRACKPARTS_WOOD
    )
    trackpart_golf = EnumProperty(
        name = "Golf",
        description = "Choose a trackpart",
        items = TRACKPARTS_GOLF
    )
    trackpart_antartica = EnumProperty(
        name = "Antartica",
        description = "Choose a trackpart",
        items = TRACKPARTS_ANTARTICA
    )
    trackpart_bobsleigh = EnumProperty(
        name = "Bobsleigh",
        description = "Choose a trackpart",
        items = TRACKPARTS_BOBSLEIGH
    )
    trackpart_vent = EnumProperty(
        name = "Vent",
        description = "Choose a trackpart",
        items = TRACKPARTS_VENT
    )
    trackpart_croquet = EnumProperty(
        name = "Croquet",
        description = "Choose a trackpart",
        items = TRACKPARTS_CROQUET
    )
    trackpart_ref = PointerProperty(
        type = bpy.types.Object,
        name = "Trackpart Reference",
        description = "Reference an existing trackpart in the scene",
        update = check_ref
    )

    # Lightmap editor
    lightmap_bitdepth = IntProperty(
        name = "Bit depth",
        description = "Most lightmaps use 16-bit depth, with some using 32-bit",
        default = 16,
        min = 16,
        max = 32,
        step = 16 # not supported apparently
    )

    # Object properties
    edit_props = BoolProperty(
        name = "Edit Object Properties",
        default = False,
        description = "Display all object properties and allow editing for object export"
    )
