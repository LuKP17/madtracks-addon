# Mad Tracks Blender add-on, based on Re-Volt Addon for Blender by Marvin Thiel.
# Copyright (C) 2026  Lucas Pottier
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
#-------------------------------------------------------------------------------

import bpy

class MadTracksLightmapPanel(bpy.types.Panel):
    """
    Tool panel in the left sidebar of the viewport for generating a lightmap.
    """
    bl_label = "Lightmap"
    bl_space_type = "VIEW_3D"
    bl_region_type = "TOOLS"
    bl_context = "objectmode"
    bl_category = "Mad Tracks"

    def draw_header(self, context):
        self.layout.label("", icon="FILE_IMAGE")

    def draw(self, context):
        props = context.scene.madtracks
        layout = self.layout
        row = layout.row()
        row.operator("lightmap.bake_preview", text="Bake Lightmap", icon="RENDER_STILL")
