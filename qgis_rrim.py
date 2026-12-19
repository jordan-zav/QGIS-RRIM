# Copyright (c) 2026 Jordan Zavaleta
# This file is part of QGIS-RRIM.
# QGIS-RRIM is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

from qgis.core import Qgis, QgsApplication, QgsMessageLog
from .rrim_provider import RRIMProvider

MORPHODEM_URL = "https://github.com/jordan-zav/MorphoDEM"
DEPRECATION_MSG = (
    f"QGIS-RRIM is deprecated and has moved to MorphoDEM ({MORPHODEM_URL}). "
    "Classic RRIM is now included inside MorphoDEM."
)


class QGISRRIM:
    """
    QGIS-RRIM Plugin Entry Point
    """

    def __init__(self, iface):
        self.iface = iface
        self.provider = None

    def initProcessing(self):
        if self.provider is None:
            provider = RRIMProvider()
            if not QgsApplication.processingRegistry().addProvider(provider):
                raise RuntimeError("Could not register the QGIS-RRIM Processing provider.")
            self.provider = provider

    def initGui(self):
        self.initProcessing()
        QgsMessageLog.logMessage(DEPRECATION_MSG, "QGIS-RRIM", Qgis.Warning)
        if self.iface is not None and hasattr(self.iface, "messageBar"):
            bar = self.iface.messageBar()
            if bar is not None:
                bar.pushMessage("QGIS-RRIM deprecated", DEPRECATION_MSG, level=Qgis.Warning, duration=8)

    def unload(self):
        if self.provider is not None:
            registry = QgsApplication.processingRegistry()
            if registry.providerById("qgis_rrim") is self.provider:
                registry.removeProvider(self.provider)
            self.provider = None
