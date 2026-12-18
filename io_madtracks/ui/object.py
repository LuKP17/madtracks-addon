# Mad Tracks Blender add-on, based on Re-Volt Addon for Blender by Marvin Thiel.
# Copyright (C) 2026  Lucas Pottier
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
#-------------------------------------------------------------------------------

import bpy
from ..common import *

class MadTracksObjectPanel(bpy.types.Panel):
    """
    Panel in the Object Properties tab to view object properties.
    """
    bl_label = "Mad Tracks Properties"
    bl_space_type = "PROPERTIES"
    bl_region_type = "WINDOW"
    bl_context = "object"

    def draw(self, context):
        layout = self.layout
        obj = context.object
        objprops = obj.madtracks
        sceneprops = context.scene.madtracks

        # level instance properties, naturally shows if there was an impact after editing object props
        layout.label("Level Instance Properties:")
        box = layout.box()
        # read-only properties
        box.label("Descriptor: {}".format(objprops.descriptor))
        box.label("LDO: {}".format(objprops.ldo))
        # special instance properties
        if objprops.is_trackpart:
            box.label("Trackpart Properties", icon="PARTICLE_PATH")
            box.prop(objprops, "nextt")
        if objprops.is_ainode:
            box.label("AI Node Properties", icon="PARTICLE_POINT")
            box.prop(objprops, "roadwidth")
            box.prop(objprops, "speedexpected")
            box.prop(objprops, "motivboost")
            box.prop(objprops, "randommotiv")
            box.prop(objprops, "nextt")
            box.prop(objprops, "prev")
        # all properties for object editing
        col = layout.column()
        col.prop(sceneprops, "edit_props")
        if sceneprops.edit_props:
            box = layout.box()
            box.prop(objprops, "object_type")
            box.prop(objprops, "descriptor")
            box.prop(objprops, "ldo")
            if objprops.descriptor and obj.madtracks.object_type == 'light':
                box.label("Light Properties", icon="LAMP_SPOT")
                box.prop(objprops, "cast_shadows")
                if obj.data.type == 'SPOT':
                    box.prop(objprops, "soft_spot")
