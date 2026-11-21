# Copyright (C) 2026  Lucas Pottier
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
#-----------------------------------------------------------------------------
#  Mad Tracks Blender Add-on, based on Re-Volt Blender Add-on.
#-----------------------------------------------------------------------------

"""
Name:    descriptor_out
Purpose: Exports Descriptor INI files

Description:
Descriptors include a LDO with a separate collision mesh, lights, cameras, pickups, game zones...

"""

if "bpy" in locals():
    import imp
    imp.reload(common)

import os
import bpy

from math import degrees

from . import common

from .common import *


def export_file(filepath, context):
    """
    Exports the active Blender object as a descriptor .ini file.
    """
    scene = context.scene
    props = scene.madtracks

    # export INI file
    obj = scene.objects.active
    object_type = obj.madtracks.object_type
    filename = os.path.basename(filepath)
    if object_type == 'light':
        export_light(scene, filepath, obj)
    elif object_type == 'gamearea':
        export_game_area(filepath, obj)
    elif object_type == 'aidetect':
        export_ai_detect(filepath, obj)
    else:
        set_error('exporting INI descriptor', "Object type '{}' not supported for export".format(object_type))
        return
    dprint("Exported {}".format(filename))


def export_light(scene, filepath, obj):
    props = scene.madtracks
    if not obj.type == 'LAMP':
        set_error('exporting light descriptor', "Object isn't a Blender lamp")
        return
    filename = os.path.basename(filepath)
    with open(os.path.dirname(filepath) + os.path.sep + filename, 'w') as fini:
        fini.write("[object]\n")
        fini.write("ObjectType = \"light\"\n")
        if props.lighting_method == "STATIC":
            fini.write("LightingMethod = 0\n")
        if props.lighting_method == "LIGHTMAP":
            fini.write("LightingMethod = 3\n")
        fini.write("LightShape = ")
        if obj.data.type == 'SUN':
            fini.write(str(LIGHT_SHAPE_DIRECTIONAL) + '\n')
            fini.write("RGBColor = {}\n".format(vector_format(to_madtracks_color(obj.data.color))))
        elif obj.data.type == 'AREA':
            fini.write(str(LIGHT_SHAPE_AMBIENT) + '\n')
            fini.write("RGBColor = {}\n".format(vector_format(to_madtracks_color(scene.world.horizon_color))))
        elif obj.data.type == 'POINT':
            fini.write(str(LIGHT_SHAPE_POINT) + '\n')
            fini.write("Radius = {}\n".format(int(obj.data.distance)))
            fini.write("RGBColor = {}\n".format(vector_format(to_madtracks_color(obj.data.color))))
        elif obj.data.type == 'SPOT':
            if obj.madtracks.soft_spot:
                fini.write(str(LIGHT_SHAPE_SPOTSOFT) + '\n')
            else:
                fini.write(str(LIGHT_SHAPE_SPOT) + '\n')
            fini.write("ConeAngle = {}\n".format(int(degrees(obj.data.spot_size) // 2)))
            fini.write("Radius = {}\n".format(int(obj.data.distance)))
            fini.write("RGBColor = {}\n".format(vector_format(to_madtracks_color(obj.data.color))))
        if obj.madtracks.cast_shadows == False:
            fini.write("DontCastShadow = 1\n")


def export_game_area(filepath, obj):
    filename = os.path.basename(filepath)
    with open(os.path.dirname(filepath) + os.path.sep + filename, 'w') as fini:
        fini.write("[object]\n")
        fini.write("ObjectType = \"gamearea\"\n")
        fini.write("Lengths = {}\n".format(vector_format(to_madtracks_lengths(obj.scale))))


def export_ai_detect(filepath, obj):
    filename = os.path.basename(filepath)
    with open(os.path.dirname(filepath) + os.path.sep + filename, 'w') as fini:
        fini.write("[object]\n")
        fini.write("ObjectType = \"AIDetect\"\n")
        # NOTE doesn't take capsule primitive into account
        primitive_type = obj.empty_draw_type
        if primitive_type == 'CUBE':
            primitive_type = 'BOX'
        fini.write("PrimitiveType = \"{}\"\n".format(primitive_type.lower()))
        fini.write("Lengths = {}\n".format(vector_format(to_madtracks_lengths(obj.scale))))
