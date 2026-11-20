# Copyright (C) 2024-2026  Lucas Pottier
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
#-----------------------------------------------------------------------------
# Mad Tracks Blender Add-on, based on Re-Volt Blender Add-on.
#-----------------------------------------------------------------------------

"""
Name:    madini
Purpose: Reading and writing Mad Tracks .ini files

Description:
.ini files are used for Mad Tracks levels and object descriptors.
The game uses its own .ini dialect. For instance, level .ini files
are made up of duplicate sections and their order matters for trackpart placement.
This dedicated .ini parser was written to support this dialect.

"""

from .common import *

class INI:
    """
    Reads and writes a Mad Tracks .ini file
    If an opened file is supplied, it immediately starts reading from it.
    """
    def __init__(self, file=None):
        self.sections = []  # sequence of Section objects

        if file:
            self.read(file)

    def read(self, file):
        commented = False
        for line in file:
            # check for block comment markers
            if "*/" in line:
                commented = False
                # all stock files have block comment markers in their own line
                continue
            if commented == True:
                # line is part of a block comment
                continue
            if "/*" in line:
                commented = True
                # all stock files have block comment markers in their own line
                continue
            # remove comments, but keep the newline
            if "//" in line:
                line = line.rsplit("//", 1)[0]
                line = line + "\n"
            # remove whitespaces and tabs
            line = line.strip()
            line = line.strip("\t")
            # handle last line
            if "\n" not in line:
                if len(line) > 1:
                    # last line needs to be read
                    line = line + "\n"
                else:
                    # last line is blank as it should be
                    continue
            # check line type
            if line[0] == '[' and line[-2] == ']':
                # add new section with name contained between the brackets
                section = Section()
                section.name = line[1:-2]
                self.sections.append(section)
            elif line[0] == '\n':
                # blank line, ignore it
                continue
            else:
                # read parameter
                parameter = Parameter()
                parameter.name, value = line[:-1].split("=", 1)
                # remove whitespaces and tabs
                parameter.name = parameter.name.strip()
                parameter.name = parameter.name.strip('\t')
                value = value.strip()
                value = value.strip('\t')
                if value[0] == '"' or value[-4:] == ".ldo":  # thanks Load Inc
                    # string value
                    parameter.value = value.replace("\"", "")
                elif "," in value:
                    # multiple numbers
                    value = value.split(",")
                    parameter.value = []
                    for v in value:
                        parameter.value.append(float(v))
                else:
                    # one number
                    if "." in value:
                        value = value.replace('f', '0')
                        parameter.value = float(value)
                    else:
                        parameter.value = int(value)
                # add parameter to the last section added
                self.sections[-1].params.append(parameter)
    
    def write(self, file):
        file.write('\n')
        for section in self.sections:
            file.write("[{}]\n".format(section.name))
            for param in section.params:
                file.write("{} = {}\n".format(param.name, param.format_value()))
            file.write('\n')
                
    def as_dict(self):
        dic = {}
        for s in self.sections:
            dic[s.name.lower()] = {}
            for p in s.params:
                if type(p.value) is str:
                    dic[s.name.lower()][p.name.lower()] = p.value.lower()
                else:
                    dic[s.name.lower()][p.name.lower()] = p.value
        return dic


class Section:
    def __init__(self):
        self.name = ""      # section name without brackets
        self.params = []    # sequence of Parameters objects
    
    def as_dict(self):
        dic = {}
        for p in self.params:
            if type(p.value) is str:
                dic[p.name.lower()] = p.value.lower()
            else:
                dic[p.name.lower()] = p.value
        return dic


class Parameter:
    def __init__(self):
        self.name = ""
        self.value = None
    
    def format_value(self):
        val_type = type(self.value)
        if val_type == str:
            return '"' + self.value + '"'
        elif val_type == float:
            return float_format(self.value)
        elif val_type == list:
            return vector_format(self.value, as_floats=bool(type(self.value[0]) == float))
        else:
            return self.value
