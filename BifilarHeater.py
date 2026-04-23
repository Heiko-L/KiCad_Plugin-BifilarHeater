import wx
import pcbnew
from math import *
from .BifilarHeaterDlgFB import BifilarHeaterDlgFB
import os
import decimal
from decimal import Decimal, InvalidOperation


class Calculon:
    """docstring for Calculon."""

    def __init__(self, arg):
        super().__init__()

    @property
    def heatingZoneHeightMM(self):
        """The heatingZoneHeightMM property."""
        return self._heatingZoneHeightMM

    @heatingZoneHeightMM.setter
    def heatingZoneHeightMM(self, value):
        self._heatingZoneHeightMM = value

    @property
    def heatingZoneWidthMM(self):
        """The heatingZoneWidthMM property."""
        return self._heatingZoneWidthMM

    @heatingZoneWidthMM.setter
    def heatingZoneWidthMM(self, value):
        self._heatingZoneWidthMM = value

    @property
    def trackWidthMM(self):
        """The trackWidthMM property."""
        return self._trackWidthMM

    @trackWidthMM.setter
    def trackWidthMM(self, value):
        self._trackWidthMM = value

    @property
    def trackIsolationMM(self):
        """The trackIsolationMM property."""
        return self._trackIsolationMM

    @trackIsolationMM.setter
    def trackIsolationMM(self, value):
        self._trackIsolationMM = value

    @property
    def resistance(self):
        """The resistance property."""
        return self._resistance

    @resistance.setter
    def resistance(self, value):
        self._resistance = value

    @property
    def trackLengthMM(self):
        """The trackLengthMM property."""
        return self._trackLengthMM

    @trackLengthMM.setter
    def trackLengthMM(self, value):
        self._trackLengthMM = value


class BifilarHeaterDlg(BifilarHeaterDlgFB):
    def OnCalcButtonClick(self, event):
        self.m_buttonCalc.Enable(False)
        m_heightInMilimeters = Decimal(self.m_heatingHeightValue.GetValue())
        m_widthInMilimeters = Decimal(self.m_heatingWidthValue.GetValue())
        m_rechentest = m_widthInMilimeters * m_heightInMilimeters
        self.m_outputResistance.SetValue(m_rechentest.to_eng_string())
        self.m_buttonCalc.Enable(True)


class BifilarHeaterPlugin(pcbnew.ActionPlugin):

    def defaults(self):
        self.name = "Bifilar Heater"
        self.category = "Modify PCB"
        self.description = "Generate bifilar tracks in a rectangular spiral to create a heating element"
        self.icon_file_name = os.path.join(
            os.path.dirname(__file__), "./round_keepout_area.png"
        )
        self.show_toolbar_button = True

    def build(self, center_x, center_y, radius, keepout, edge_count):
        sp = pcbnew.SHAPE_POLY_SET()
        sp.NewOutline()
        cnt = int(edge_count)
        for i in range(cnt):
            x = int(center_x + radius * cos(i * 2 * pi / cnt))
            y = int(center_y + radius * sin(i * 2 * pi / cnt))
            sp.Append(x, y)
        # sp.OutlineCount()
        sp.thisown = 0
        zone = pcbnew.ZONE(self.pcb)
        zone.SetOutline(sp)
        zone.SetLayer(pcbnew.F_Cu)
        zone.SetIsRuleArea(keepout)
        zone.SetDoNotAllowCopperPour(keepout)
        zone.SetDoNotAllowFootprints(keepout)
        zone.SetDoNotAllowPads(keepout)
        zone.SetDoNotAllowTracks(keepout)
        zone.SetDoNotAllowVias(keepout)

        zone.thisown = 0
        self.pcb.Add(zone)

    def Warn(self, message, caption="Warning!"):
        dlg = wx.MessageDialog(None, message, caption, wx.OK | wx.ICON_WARNING)
        dlg.ShowModal()
        dlg.Destroy()

    def CheckInput(self, value, data):
        val = None
        try:
            val = float(value)
            if val == 0:
                raise Exception("Invalid")
        except:
            self.Warn("Invalid parameter for %s: Must be a positive number" % data)
            val = None
        return val

    def Run(self):
        self.pcb = pcbnew.GetBoard()
        a = BifilarHeaterDlg(None)
        modal_result = a.ShowModal()
        if modal_result == wx.ID_OK:
            board = pcbnew.GetBoard()
            pcbnew.GetCurrentSelection().Clear()  # Auswahl leeren

            # --- EINSTELLUNGEN ---
            start_x, start_y = 100.0, 100.0
            area_width = 200.0
            area_height = 100.0
            spacing = 1.5
            track_width = 0.5
            layer = pcbnew.F_Cu
            # ---------------------

            # Gruppe erstellen (KiCad 7/8)
            group = pcbnew.PCB_GROUP(board)
            board.Add(group)

            curr_x = pcbnew.FromMM(start_x + spacing + track_width/2)
            curr_y = pcbnew.FromMM(start_y)
            x_max = pcbnew.FromMM(area_width + start_x - spacing - track_width/2)
            y_max = pcbnew.FromMM(area_height + start_y - spacing - track_width/2)
            s_units = pcbnew.FromMM(spacing)
            width = pcbnew.FromMM(track_width)

            total_length_iu = 0

            # left track up
            start_p = pcbnew.VECTOR2I(curr_x, curr_y)
            curr_y = y_max
            end_p = pcbnew.VECTOR2I(curr_x, curr_y)
            y_max = curr_y - s_units - width/2
            x_min = curr_x + s_units + width/2
            track = self.create_track(board, start_p, end_p, width, layer)
            group.AddItem(track) # Zur Gruppe hinzufügen
            total_length_iu += track.GetLength()
            # left track right
            start_p = pcbnew.VECTOR2I(curr_x, curr_y)
            curr_x = x_max
            end_p = pcbnew.VECTOR2I(curr_x, curr_y)
            x_max = curr_x - s_units - width/2
            track = self.create_track(board, start_p, end_p, width, layer)
            group.AddItem(track) # Zur Gruppe hinzufügen
            total_length_iu += track.GetLength()
            # left track down
            start_p = pcbnew.VECTOR2I(curr_x, curr_y)
            curr_y = y_min
            right_start_p = pcbnew.VECTOR2I(x_min, curr_y)
            end_p = pcbnew.VECTOR2I(curr_x, curr_y)
            x_max = curr_x - s_units - width/2
            track = self.create_track(board, start_p, end_p, width, layer)
            group.AddItem(track) # Zur Gruppe hinzufügen
            total_length_iu += track.GetLength()

        else:
            None  # Cancel
        a.Destroy()
